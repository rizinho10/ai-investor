"""Fase 3: comparar candidatos con la referencia.

Uso:  python investigacion_fase3.py

Protocolo (fijado ANTES de ver los resultados):
  1. Los parametros de cada candidato se dejan en sus valores habituales en la
     literatura; no se optimizan.
  2. Un candidato solo es aceptable si en ENTRENAMIENTO supera a comprar y
     mantener en Sharpe.
  3. Los aceptables se miran UNA vez en PRUEBA. Solo sustituye al modelo en
     vivo si en prueba tambien tiene mayor Sharpe que comprar y mantener y
     una maxima caida no peor.
  4. Si ninguno cumple, el modelo en vivo no cambia.
"""

import json
import os

from ai_investor import candidatos, config, datos, estrategias, metricas, simulador


def evaluar(nombre, pesos, reb, precios_cop, tramos):
    salida = {}
    for tramo, (ini, fin) in tramos.items():
        p = precios_cop.loc[ini:fin]
        w = pesos.loc[p.index]
        if nombre == "comprar_y_mantener":
            w, reb = estrategias.comprar_y_mantener(p)
        curva, ops = simulador.simular(p, w, reb, nombre)
        salida[tramo] = metricas.calcular(curva, ops)
    return salida


def main():
    precios_cop, usdcop, _ = datos.preparar_datos(guardar=False)
    precios_usd = precios_cop.div(usdcop.reindex(precios_cop.index), axis=0)
    tramos = {"entrenamiento": (None, config.FECHA_CORTE), "prueba": (config.FECHA_CORTE, None)}

    pesos_ml, reb_ml, diag = candidatos.aprendizaje_automatico(precios_usd)
    modelos = {
        "comprar_y_mantener": estrategias.comprar_y_mantener(precios_cop),
        "cruce_medias": estrategias.cruce_medias(precios_usd),
        "momentum": candidatos.momentum(precios_usd),
        "volatilidad_inversa": candidatos.volatilidad_inversa(precios_usd),
        "aprendizaje_automatico": (pesos_ml, reb_ml),
    }

    res = {n: evaluar(n, w, r, precios_cop, tramos) for n, (w, r) in modelos.items()}
    ref = res["comprar_y_mantener"]

    print(f"{'modelo':24s} {'tramo':14s} {'rent':>8s} {'anual':>7s} {'vol':>6s} {'sharpe':>6s} {'caida':>7s} {'ops':>4s}")
    for n, t in res.items():
        for tramo, m in t.items():
            print(f"{n:24s} {tramo:14s} {m['rentabilidad_total']:+8.1%} {m['rentabilidad_anual']:+7.1%} "
                  f"{m['volatilidad_anual']:6.1%} {m['sharpe']:6.2f} {m['max_drawdown']:+7.1%} {m['num_operaciones']:4d}")

    print("\nVeredicto segun el protocolo:")
    veredicto = {}
    for n, t in res.items():
        if n == "comprar_y_mantener":
            continue
        paso_entreno = t["entrenamiento"]["sharpe"] > ref["entrenamiento"]["sharpe"]
        paso_prueba = (t["prueba"]["sharpe"] > ref["prueba"]["sharpe"]
                       and t["prueba"]["max_drawdown"] >= ref["prueba"]["max_drawdown"])
        veredicto[n] = "ACEPTADO" if paso_entreno and paso_prueba else (
            "falla en prueba" if paso_entreno else "falla en entrenamiento")
        print(f"  {n:24s} {veredicto[n]}")

    if len(diag):
        d = diag.merge(candidatos.caracteristicas(precios_usd).reset_index()
                       .rename(columns={"Date": "fecha", "index": "fecha"})[["fecha", "activo", "futuro21"]],
                       on=["fecha", "activo"], how="left").dropna()
        d_prueba = d[d["fecha"] >= config.FECHA_CORTE]
        acierto = ((d_prueba["prob"] > 0.5) == (d_prueba["futuro21"] > 0)).mean()
        base = (d_prueba["futuro21"] > 0).mean()
        print(f"\nModelo ML en prueba: acierto direccional {acierto:.1%} "
              f"(decir siempre 'sube' acertaria {base:.1%}), {len(d_prueba)} predicciones.")

    os.makedirs(config.CARPETA_RESULTADOS, exist_ok=True)
    with open(os.path.join(config.CARPETA_RESULTADOS, "fase3.json"), "w", encoding="utf-8") as f:
        json.dump({"resultados": res, "veredicto": veredicto}, f, indent=2, default=str)


if __name__ == "__main__":
    main()
