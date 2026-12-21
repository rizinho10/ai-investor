"""Simulador del portafolio virtual.

Registra cada operacion con fecha, precio, cantidad, comision y motivo.
Permite fracciones de participacion porque 50.000 COP no alcanzan para
comprar una accion entera de estos ETF. Es una simplificacion: no todos
los brokers permiten fracciones.
"""

import pandas as pd

from . import config


def simular(precios, pesos, rebalancear, nombre, capital=config.CAPITAL_INICIAL_COP,
            comision=config.COMISION, umbral=0.02):
    if (pesos < 0).any().any() and not config.POSICIONES_CORTAS:
        raise ValueError("Pesos negativos: las posiciones cortas estan prohibidas.")
    if pesos.sum(axis=1).max() > 1.0 + 1e-9 and not config.APALANCAMIENTO:
        raise ValueError("La suma de pesos pasa del 100 %: seria apalancamiento.")

    efectivo = float(capital)
    unidades = {a: 0.0 for a in precios.columns}
    operaciones = []
    valores = []
    pesos_previos = None

    for i, (fecha, fila) in enumerate(precios.iterrows()):
        valor = efectivo + sum(unidades[a] * fila[a] for a in unidades)
        objetivo = pesos.loc[fecha]

        toca = (i == 0) or (rebalancear and not objetivo.equals(pesos_previos))
        if toca:
            # primero ventas (liberan efectivo) y luego compras
            orden = sorted(unidades, key=lambda a: objetivo[a] - unidades[a] * fila[a] / valor)
            for a in orden:
                deseado = objetivo[a] * valor
                actual = unidades[a] * fila[a]
                diferencia = deseado - actual
                if abs(diferencia) < umbral * valor and objetivo[a] > 0 and actual > 0:
                    continue  # cambio pequeno: no compensa pagar comision
                if abs(diferencia) < 1e-6:
                    continue
                coste = abs(diferencia) * comision
                if diferencia > 0:  # compra
                    importe = min(diferencia, (efectivo - coste) )
                    if importe <= 0:
                        continue
                    coste = importe * comision
                    unidades[a] += importe / fila[a]
                    efectivo -= importe + coste
                    tipo = "COMPRA"
                else:  # venta
                    importe = -diferencia
                    unidades[a] -= importe / fila[a]
                    efectivo += importe - coste
                    tipo = "VENTA"
                operaciones.append({
                    "fecha": fecha.date().isoformat(), "estrategia": nombre, "activo": a,
                    "tipo": tipo, "precio_cop": round(fila[a], 2),
                    "unidades": round(importe / fila[a], 6), "importe_cop": round(importe, 2),
                    "comision_cop": round(coste, 2),
                    "motivo": f"peso objetivo {objetivo[a]:.0%}",
                })
            pesos_previos = objetivo

        valor = efectivo + sum(unidades[a] * fila[a] for a in unidades)
        valores.append((fecha, valor, efectivo, *[unidades[a] * fila[a] for a in precios.columns]))

    curva = pd.DataFrame(valores, columns=["fecha", "valor_cop", "efectivo_cop", *[f"pos_{a}" for a in precios.columns]]).set_index("fecha")
    return curva, pd.DataFrame(operaciones)
