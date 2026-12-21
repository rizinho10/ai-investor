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
    usdcop, descartados = limpiar_tasa(usdcop)
    informe_calidad["USDCOP"] = {"datos_erroneos_descartados": descartados}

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


def limpiar_tasa(tasa, tolerancia=0.15, ventana=10):
    """Quita datos imposibles de la tasa USD/COP.

    Yahoo Finance tiene dias con la tasa dividida por 10 o por 100
    (por ejemplo 24 en lugar de 2.431). Se descarta todo valor que se aleje
    mas de un 15 % de la mediana de los dias ANTERIORES (nunca de los
    posteriores) y se sustituye por el ultimo valor valido.
    """
    tasa = tasa.copy()
    descartados = 0
    # se repite por si un dato malo contamino la mediana de los siguientes
    for _ in range(5):
        referencia = tasa.rolling(ventana, min_periods=3).median().shift(1)
        malos = (tasa / referencia - 1).abs() > tolerancia
        if not malos.any():
            break
        descartados += int(malos.sum())
        tasa[malos] = float("nan")
        tasa = tasa.ffill()
    return tasa, descartados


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


def alinear_calendario(precios, referencia="SPY"):
    """Deja solo los dias en que abre la bolsa de Nueva York.

    Las criptomonedas cotizan todos los dias: se toma su ultimo precio conocido
    en cada dia bursatil (nunca uno posterior). Los huecos iniciales (activos
    que aun no existian) se dejan vacios.
    """
    dias = precios[referencia].dropna().index
    completos = precios.ffill()
    return completos.reindex(dias)


def preparar_universo(activos=None, inicio=config.FECHA_INICIO):
    """Fase 4: descarga el universo multi-mercado y la tasa USD/COP.

    Devuelve (precios_usd, usdcop, calidad). Los activos sin datos se quitan y
    se anotan en `calidad["descartados"]`.
    """
    activos = activos or config.ACTIVOS_UNIVERSO
    crudo = descargar_precios(activos, inicio)
    vacios = [a for a in activos if a not in crudo.columns or crudo[a].dropna().empty]
    # yfinance falla a veces con un ticker suelto (p. ej. "database is locked"): se reintenta uno a uno
    for a in list(vacios):
        try:
            serie = descargar_precios([a], inicio)[a]
        except Exception:
            continue
        if not serie.dropna().empty:
            crudo = crudo.join(serie.rename(a), how="outer") if a not in crudo.columns else crudo.assign(**{a: serie})
            vacios.remove(a)
    crudo = crudo[[a for a in activos if a not in vacios]]
    precios_usd = alinear_calendario(crudo)

    usdcop = descargar_precios([config.TICKER_USDCOP], inicio)[config.TICKER_USDCOP]
    usdcop, descartados = limpiar_tasa(usdcop)
    usdcop = usdcop.reindex(precios_usd.index.union(usdcop.index)).ffill().reindex(precios_usd.index)
    validos = usdcop.notna()
    precios_usd, usdcop = precios_usd[validos], usdcop[validos]

    calidad = revisar_calidad(precios_usd)
    calidad["USDCOP"] = {"datos_erroneos_descartados": descartados}
    calidad["descartados"] = vacios
    return precios_usd, usdcop, calidad


def descargar_macro(inicio=config.FECHA_INICIO):
    """Indicadores de contexto. Si alguno falla, se sigue sin el (y se dice)."""
    try:
        macro = descargar_precios(list(config.MACRO), inicio)
    except Exception as e:  # el analisis no debe caerse por un indicador
        print(f"Aviso: no se pudieron descargar los indicadores macro ({e}).")
        return pd.DataFrame()
    return macro.ffill()
