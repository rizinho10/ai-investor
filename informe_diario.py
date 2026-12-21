"""Simulacion en vivo e informe diario (fase 4: multi-mercado).

Uso:  python informe_diario.py

Cada ejecucion reconstruye la cartera desde FECHA_INICIO_VIVO con los datos
que existen hoy. Como las senales solo miran hacia atras, el resultado es el
mismo que si se hubiera operado dia a dia. Guarda el informe en /informes y el
registro de operaciones en /informes/operaciones_vivo.csv.
"""

import os
from datetime import datetime, timezone

from ai_investor import (analista, config, datos, estrategias_fase4 as e4, indicadores,
                         informe, metricas, simulador)


def main():
    hoy = datetime.now().strftime("%Y-%m-%d")
    precios_usd, usdcop, calidad = datos.preparar_universo()
    macro = datos.descargar_macro()
    # Si la bolsa de Nueva York aun no ha cerrado hoy (21:00 UTC), el ultimo dato
    # es un precio a mitad de sesion y no un cierre: se descarta.
    ahora_utc = datetime.now(timezone.utc)
    if ahora_utc.hour < 21 and precios_usd.index[-1].date() == ahora_utc.date():
        precios_usd, usdcop = precios_usd.iloc[:-1], usdcop.iloc[:-1]
    precios_cop = precios_usd.mul(usdcop, axis=0)

    vivo = precios_cop.loc[config.FECHA_INICIO_VIVO:]
    os.makedirs(config.CARPETA_INFORMES, exist_ok=True)
    if len(vivo) == 0:
        print(f"Todavia no hay cierres desde {config.FECHA_INICIO_VIVO}. No se genera informe.")
        return

    modelos = {"referencia": None, **{n: e4.CANDIDATOS[n] for n in config.MODELOS_SOMBRA}}
    sims, mets = {}, {}
    for nombre, funcion in modelos.items():
        if nombre == "referencia":
            pesos, reb = e4.referencia(precios_usd.loc[vivo.index])
        else:
            pesos, reb = funcion(precios_usd)  # senales con todo el historico (solo miran atras)
            pesos = pesos.loc[vivo.index]
        curva, ops = simulador.simular(vivo, pesos.fillna(0.0), reb, nombre)
        curva["tasa"] = usdcop.reindex(curva.index)
        m = metricas.calcular(curva, ops)
        usd_serie = curva["valor_cop"] / curva["tasa"]
        m["rentabilidad_usd"] = round(usd_serie.iloc[-1] / (config.CAPITAL_INICIAL_COP / curva["tasa"].iloc[0]) - 1, 4)
        sims[nombre], mets[nombre] = (curva, ops), m

    curva_vivo = sims[config.MODELO_VIVO][0]
    valor = curva_vivo["valor_cop"].iloc[-1]
    pesos_hoy = curva_vivo[[f"pos_{a}" for a in precios_usd.columns]].iloc[-1] / valor
    pesos_hoy.index = list(precios_usd.columns)

    analisis = analista.generar(precios_usd, macro, usdcop, pesos_hoy, valor,
                                reactivo=config.MODELO_VIVO != "referencia")
    tecnico = indicadores.resumen_tecnico(precios_usd.ffill(), config.MEDIA_CORTA, config.MEDIA_LARGA)
    ultima = vivo.index[-1].date().isoformat()
    texto = informe.generar(hoy, curva_vivo["tasa"].iloc[-1], ultima, sims, tecnico, calidad, mets,
                            principal=config.MODELO_VIVO, referencia="referencia", analisis=analisis)

    ruta = os.path.join(config.CARPETA_INFORMES, f"{ultima}.md")
    for r in (ruta, os.path.join(config.CARPETA_INFORMES, "ULTIMO.md")):
        with open(r, "w", encoding="utf-8") as f:
            f.write(texto)
    sims[config.MODELO_VIVO][1].to_csv(os.path.join(config.CARPETA_INFORMES, "operaciones_vivo.csv"), index=False)
    print(texto)


if __name__ == "__main__":
    main()
