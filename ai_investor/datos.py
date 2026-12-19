"""Descarga y limpieza de precios historicos.

Fuente: Yahoo Finance mediante la libreria yfinance (gratuita, no oficial).
Limitaciones conocidas: puede tener huecos, retrasos y cambios sin aviso.
Por eso se guarda una copia local con la fecha de descarga.
"""

import os
from datetime import datetime

import pandas as pd

from . import config


def descargar_precios(tickers, inicio=config.FECHA_INICIO):
    """Devuelve una tabla de precios de cierre ajustados (una columna por ticker)."""
    import yfinance as yf  # se importa aqui para que los tests no lo necesiten

    datos = yf.download(tickers, start=inicio, auto_adjust=True, progress=False)
    if datos.empty:
        raise RuntimeError("Yahoo Finance no devolvio datos. Revisa la conexion.")
    cierres = datos["Close"]
    if isinstance(cierres, pd.Series):
        cierres = cierres.to_frame(tickers[0])
    return cierres


def preparar_datos(guardar=True):
    """Descarga activos y tasa USD/COP, y pasa los precios a pesos."""
    precios_usd = descargar_precios(config.ACTIVOS)
    usdcop = descargar_precios([config.TICKER_USDCOP])[config.TICKER_USDCOP]

    informe_calidad = revisar_calidad(precios_usd)

    # La tasa de cambio y las bolsas no abren los mismos dias:
    # se usa el ultimo valor conocido de la tasa (nunca uno futuro).
    usdcop = usdcop.reindex(precios_usd.index).ffill()
    precios_cop = precios_usd.mul(usdcop, axis=0).dropna()

    if guardar:
        os.makedirs(config.CARPETA_DATOS, exist_ok=True)
        sello = datetime.now().strftime("%Y-%m-%d_%H%M")
        precios_usd.to_csv(os.path.join(config.CARPETA_DATOS, f"precios_usd_{sello}.csv"))
        usdcop.to_csv(os.path.join(config.CARPETA_DATOS, f"usdcop_{sello}.csv"))

    return precios_cop, usdcop, informe_calidad


def revisar_calidad(precios):
    """Cuenta huecos y saltos raros para no decidir con datos dudosos."""
    informe = {}
    for col in precios.columns:
        serie = precios[col]
        cambios = serie.pct_change().abs()
        informe[col] = {
            "primer_dato": str(serie.first_valid_index().date()),
            "ultimo_dato": str(serie.last_valid_index().date()),
            "dias_sin_dato": int(serie.isna().sum()),
            "saltos_mayores_20pct": int((cambios > 0.20).sum()),
        }
    return informe
