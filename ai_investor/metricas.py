"""Metricas de desempeno."""

import numpy as np

DIAS_BURSATILES = 252


def calcular(curva, operaciones, capital=None):
    from . import config
    capital = capital or config.CAPITAL_INICIAL_COP
    valor = curva["valor_cop"]
    rend = valor.pct_change().dropna()
    anios = len(valor) / DIAS_BURSATILES

    total = valor.iloc[-1] / capital - 1  # incluye la comision de la primera compra
    anual = (1 + total) ** (1 / anios) - 1 if anios > 0 else np.nan
    vol = rend.std() * np.sqrt(DIAS_BURSATILES)
    # Sharpe simplificado con tasa libre de riesgo 0 (limitacion documentada)
    sharpe = rend.mean() / rend.std() * np.sqrt(DIAS_BURSATILES) if rend.std() > 0 else np.nan
    caida = (valor / valor.cummax() - 1).min()

    return {
        "valor_inicial_cop": capital,
        "valor_final_cop": round(valor.iloc[-1], 0),
        "rentabilidad_total": round(total, 4),
        "rentabilidad_anual": round(anual, 4),
        "volatilidad_anual": round(vol, 4),
        "sharpe": round(sharpe, 2),
        "max_drawdown": round(caida, 4),
        "num_operaciones": int(len(operaciones)),
        "comisiones_cop": round(float(operaciones["comision_cop"].sum()) if len(operaciones) else 0.0, 0),
    }
