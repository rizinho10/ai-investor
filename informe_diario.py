"""Fase 2: simulacion en vivo e informe diario.

Uso:  python informe_diario.py

Cada ejecucion reconstruye la cartera desde FECHA_INICIO_VIVO con los datos
que existen hoy. Como las senales solo miran hacia atras, el resultado es el
mismo que si se hubiera operado dia a dia. Guarda el informe en /informes y el
registro de operaciones en /informes/operaciones_vivo.csv.
"""

import os
from datetime import datetime

from ai_investor import config, datos, estrategias, indicadores, informe, metricas, simulador


def main():
    hoy = datetime.now().strftime("%Y-%m-%d")
    precios_cop, usdcop, calidad = datos.preparar_datos(guardar=False)
    precios_usd = precios_cop.div(usdcop.reindex(precios_cop.index), axis=0)
    # Si la bolsa de Nueva York aun no ha cerrado hoy (21:00 UTC), el ultimo dato
    # es un precio a mitad de sesion y no un cierre: se descarta.
    ahora_utc = datetime.utcnow()
    if ahora_utc.hour < 21 and precios_cop.index[-1].date() == ahora_utc.date():
        precios_cop, precios_usd = precios_cop.iloc[:-1], precios_usd.iloc[:-1]

    vivo = precios_cop.loc[config.FECHA_INICIO_VIVO:]
    os.makedirs(config.CARPETA_INFORMES, exist_ok=True)
    if len(vivo) == 0:
        print(f"Todavia no hay cierres desde {config.FECHA_INICIO_VIVO}. No se genera informe.")
        return

    sims, mets = {}, {}
    for nombre, funcion in {"comprar_y_mantener": estrategias.comprar_y_mantener,
                            "cruce_medias": estrategias.cruce_medias}.items():
        if nombre == "comprar_y_mantener":
            pesos, reb = funcion(vivo)
        else:
            # senal con el precio del activo en USD, para no mezclar la tendencia con la moneda
            pesos, reb = funcion(precios_usd)
            pesos = pesos.loc[vivo.index]
        curva, ops = simulador.simular(vivo, pesos, reb, nombre)
        curva["tasa"] = usdcop.reindex(curva.index)
        m = metricas.calcular(curva, ops)
        usd_serie = curva["valor_cop"] / curva["tasa"]
        usd_inicial = config.CAPITAL_INICIAL_COP / curva["tasa"].iloc[0]
        m["rentabilidad_usd"] = round(usd_serie.iloc[-1] / usd_inicial - 1, 4)
        sims[nombre], mets[nombre] = (curva, ops), m

    tecnico = indicadores.resumen_tecnico(precios_usd, config.MEDIA_CORTA, config.MEDIA_LARGA)
    ultima = vivo.index[-1].date().isoformat()
    texto = informe.generar(hoy, sims["cruce_medias"][0]["tasa"].iloc[-1], ultima, sims, tecnico, calidad, mets)

    ruta = os.path.join(config.CARPETA_INFORMES, f"{ultima}.md")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)
    with open(os.path.join(config.CARPETA_INFORMES, "ULTIMO.md"), "w", encoding="utf-8") as f:
        f.write(texto)
    sims["cruce_medias"][1].to_csv(os.path.join(config.CARPETA_INFORMES, "operaciones_vivo.csv"), index=False)
    print(texto)


if __name__ == "__main__":
    main()
