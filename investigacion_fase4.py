"""Fase 4: universo multi-mercado (acciones de varias regiones, Colombia,
inmobiliario, bonos, oro, materias primas y cripto) con control de riesgo.

Uso:  python investigacion_fase4.py

PROTOCOLO (fijado y subido al repositorio ANTES de ejecutar por primera vez):
  Objetivo del usuario: "perder poco y ganar mucho". Se traduce en la medida
  Calmar = rentabilidad anual / maxima caida. Premia ganar y castiga caer.

  1. Referencia: comprar y mantener a partes iguales todo el universo, con los
     mismos limites de riesgo (cripto como maximo 10 %).
  2. Candidatos: `tendencia`, `paridad_riesgo` y `analista`, con parametros
     de la literatura. No se optimiza nada.
  3. Un candidato se ACEPTA solo si, tanto en entrenamiento (2015-2021) como en
     prueba (2022-hoy), tiene mayor Calmar que la referencia Y una maxima caida
     no peor que la de la referencia.
  4. Si hay varios aceptados, se elige el de mayor Calmar en ENTRENAMIENTO
     (nunca se elige mirando la prueba).
  5. Este protocolo se ejecuta UNA vez. Si ninguno se acepta, el modelo en vivo
     pasa a ser la referencia multi-mercado y no se prueban mas variantes
     sobre estos mismos datos.
"""

import json
import os
from datetime import datetime

from ai_investor import config, datos, estrategias_fase4 as e4, metricas, simulador


def calmar(m):
    return m["rentabilidad_anual"] / abs(m["max_drawdown"]) if m["max_drawdown"] < 0 else float("nan")


def simular_tramo(nombre, pesos, reb, precios_usd, usdcop, ini, fin):
    p_usd = precios_usd.loc[ini:fin]
    if nombre == "referencia":
        pesos, reb = e4.referencia(p_usd)
    w = pesos.loc[p_usd.index].where(p_usd.notna(), 0.0)
    p_cop = p_usd.mul(usdcop.loc[p_usd.index], axis=0).bfill()  # huecos iniciales: peso 0
    curva, ops = simulador.simular(p_cop, w, reb, nombre)
    m = metricas.calcular(curva, ops)
    tasa = usdcop.loc[curva.index]
    usd = curva["valor_cop"] / tasa
    m["rentabilidad_usd"] = round(usd.iloc[-1] / (config.CAPITAL_INICIAL_COP / tasa.iloc[0]) - 1, 4)
    m["max_drawdown_usd"] = round(float((usd / usd.cummax() - 1).min()), 4)
    m["calmar"] = round(calmar(m), 2)
    m["efectivo_medio"] = round(float((curva["efectivo_cop"] / curva["valor_cop"]).mean()), 3)
    return m


def main():
    precios_usd, usdcop, calidad = datos.preparar_universo()
    print("Activos:", list(precios_usd.columns), "| descartados:", calidad["descartados"])
    for a in precios_usd.columns:
        print(f"  {a:8s} desde {calidad[a]['primer_dato']}")

    tramos = {"entrenamiento": (None, config.FECHA_CORTE), "prueba": (config.FECHA_CORTE, None)}
    modelos = {"referencia": (None, False)}
    modelos.update({n: f(precios_usd) for n, f in e4.CANDIDATOS.items()})

    res = {}
    for n, (w, reb) in modelos.items():
        res[n] = {t: simular_tramo(n, w, reb, precios_usd, usdcop, i, f) for t, (i, f) in tramos.items()}

    # Informativo (no cuenta para el protocolo): todo en el S&P 500, sin limites
    spy = precios_usd[["SPY"]]
    import pandas as pd
    for t, (i, f) in tramos.items():
        p = spy.loc[i:f]
        w = pd.DataFrame(0.0, index=p.index, columns=["SPY"]); w.iloc[0] = 1.0
        curva, ops = simulador.simular(p.mul(usdcop.loc[p.index], axis=0), w, False, "solo_spy")
        m = metricas.calcular(curva, ops); m["calmar"] = round(calmar(m), 2)
        res.setdefault("solo_SPY (informativo)", {})[t] = m

    cab = f"{'modelo':24s} {'tramo':14s} {'rent':>8s} {'anual':>7s} {'vol':>6s} {'sharpe':>6s} {'caida':>7s} {'calmar':>6s} {'ops':>4s}"
    print("\n" + cab)
    for n, t in res.items():
        for tramo, m in t.items():
            print(f"{n:24s} {tramo:14s} {m['rentabilidad_total']:+8.1%} {m['rentabilidad_anual']:+7.1%} "
                  f"{m['volatilidad_anual']:6.1%} {m['sharpe']:6.2f} {m['max_drawdown']:+7.1%} "
                  f"{m['calmar']:6.2f} {m['num_operaciones']:4d}")

    ref = res["referencia"]
    veredicto, aceptados = {}, []
    for n in e4.CANDIDATOS:
        ok = all(res[n][t]["calmar"] > ref[t]["calmar"] and res[n][t]["max_drawdown"] >= ref[t]["max_drawdown"]
                 for t in tramos)
        veredicto[n] = "ACEPTADO" if ok else "rechazado"
        if ok:
            aceptados.append(n)
    elegido = max(aceptados, key=lambda n: res[n]["entrenamiento"]["calmar"]) if aceptados else "referencia"
    print("\nVeredicto:", veredicto, "-> modelo en vivo:", elegido)

    os.makedirs(config.CARPETA_RESULTADOS, exist_ok=True)
    with open(os.path.join(config.CARPETA_RESULTADOS, "fase4.json"), "w", encoding="utf-8") as f:
        json.dump({"fecha": datetime.now().isoformat(timespec="minutes"), "activos": list(precios_usd.columns),
                   "descartados": calidad["descartados"], "resultados": res, "veredicto": veredicto,
                   "modelo_elegido": elegido}, f, indent=2, ensure_ascii=False, default=str)


if __name__ == "__main__":
    main()
