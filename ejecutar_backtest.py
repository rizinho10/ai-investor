"""Punto de entrada de la fase 1.

Uso:  python ejecutar_backtest.py

Descarga datos, simula las estrategias en el periodo de entrenamiento y en el
de prueba (fuera de muestra) por separado, y guarda resultados en /resultados.
"""

import json
import os
from datetime import datetime

from ai_investor import config, datos, estrategias, metricas, simulador

ESTRATEGIAS = {
    "comprar_y_mantener": estrategias.comprar_y_mantener,
    "cruce_medias": estrategias.cruce_medias,
}


def main():
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M")
    print(f"AI Investor - backtest fase 1 ({ahora}). SOLO SIMULACION.\n")

    precios, usdcop, calidad = datos.preparar_datos()
    print("Calidad de datos:", json.dumps(calidad, indent=2))
    print(f"Tasa USD/COP mas reciente: {usdcop.iloc[-1]:,.0f} "
          f"({usdcop.index[-1].date()}, fuente Yahoo Finance)\n")

    os.makedirs(config.CARPETA_RESULTADOS, exist_ok=True)
    resumen = {"fecha_ejecucion": ahora, "fuente": "Yahoo Finance (yfinance)",
               "calidad_datos": calidad, "resultados": {}}

    # Las medias se calculan con todo el historico (solo miran hacia atras),
    # y despues se evalua cada tramo por separado.
    for nombre, funcion in ESTRATEGIAS.items():
        # senal con el precio en USD; la cartera se valora en COP
        precios_usd = precios.div(usdcop.reindex(precios.index), axis=0)
        pesos, rebalancear = funcion(precios_usd)
        for tramo, (ini, fin) in {"entrenamiento": (None, config.FECHA_CORTE),
                                  "prueba": (config.FECHA_CORTE, None)}.items():
            p = precios.loc[ini:fin]
            w = pesos.loc[ini:fin].copy()
            if nombre == "comprar_y_mantener":
                w, rebalancear = funcion(p)
            curva, ops = simulador.simular(p, w, rebalancear, nombre)
            m = metricas.calcular(curva, ops)
            resumen["resultados"].setdefault(nombre, {})[tramo] = m
            ops.to_csv(os.path.join(config.CARPETA_RESULTADOS, f"operaciones_{nombre}_{tramo}.csv"), index=False)
            curva.to_csv(os.path.join(config.CARPETA_RESULTADOS, f"curva_{nombre}_{tramo}.csv"))

    for nombre, tramos in resumen["resultados"].items():
        print(f"== {nombre} ==")
        for tramo, m in tramos.items():
            print(f"  {tramo:14s} rent. total {m['rentabilidad_total']:+.1%} | "
                  f"anual {m['rentabilidad_anual']:+.1%} | vol {m['volatilidad_anual']:.1%} | "
                  f"Sharpe {m['sharpe']} | max caida {m['max_drawdown']:.1%} | "
                  f"ops {m['num_operaciones']} | comisiones {m['comisiones_cop']:,.0f} COP")

    with open(os.path.join(config.CARPETA_RESULTADOS, "resumen.json"), "w", encoding="utf-8") as f:
        json.dump(resumen, f, indent=2, ensure_ascii=False, default=str)
    print("\nResultados guardados en la carpeta 'resultados'.")
    print("Recuerda: son resultados historicos simulados, no ganancias reales ni garantias.")


if __name__ == "__main__":
    main()
