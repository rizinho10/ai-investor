"""Fase 4: estrategias para el universo multi-mercado.

Todas: rebalanceo mensual, senal con precios en USD, aplicada al dia
siguiente, limites por activo y por clase, y nunca un activo con menos de un
ano de historia. Los parametros son los habituales en la literatura
(media de 200 dias, momentum 12-1, volatilidad de 63 dias); no se optimizan.
"""

import pandas as pd

from . import config, riesgo
from .candidatos import _mensualizar


def _con_historia(precios_usd, minimo=config.HISTORIA_MINIMA):
    """True donde el activo ya tiene al menos `minimo` dias de datos."""
    return precios_usd.notna().cumsum() >= minimo


def referencia(precios_usd):
    """Comprar y mantener a partes iguales los activos disponibles el primer dia,
    respetando los mismos limites (cripto 10 %...). No se vuelve a tocar."""
    disponibles = precios_usd.iloc[0].notna()
    fila = disponibles.astype(float) / disponibles.sum()
    pesos = pd.DataFrame(0.0, index=precios_usd.index, columns=precios_usd.columns)
    pesos.iloc[0] = fila
    pesos.iloc[:1] = riesgo.aplicar_limites(pesos.iloc[:1])
    return pesos, False


def tendencia(precios_usd, media=200):
    """Filtro de tendencia (tipo Faber): cada activo tiene una porcion fija de la
    cartera y solo se mantiene si su precio esta por encima de su media de 200
    dias. Si no, esa porcion queda en efectivo. Es la forma clasica de evitar
    lo peor de las caidas largas."""
    ok = (precios_usd > precios_usd.rolling(media).mean()) & _con_historia(precios_usd)
    n = _con_historia(precios_usd).sum(axis=1).replace(0, 1)
    pesos = ok.astype(float).div(n, axis=0)
    return _mensualizar(riesgo.aplicar_limites(pesos)), True


def paridad_riesgo(precios_usd, ventana=63):
    """Todos los activos, cada uno con un peso inversamente proporcional a su
    volatilidad, y la cartera ajustada al objetivo de volatilidad."""
    vol = precios_usd.pct_change().rolling(ventana).std()
    inv = (1 / vol).where(_con_historia(precios_usd))
    pesos = inv.div(inv.sum(axis=1), axis=0).fillna(0.0)
    pesos = _mensualizar(riesgo.aplicar_limites(pesos))
    return riesgo.objetivo_volatilidad(pesos, precios_usd), True


def analista(precios_usd, media=200, ventana_vol=63):
    """Lo que haria un gestor prudente con reglas:
      1. Solo activos en tendencia alcista (precio sobre la media de 200 dias)
         Y con momentum de 12 meses positivo (sin contar el ultimo mes).
      2. Entre ellos, mas peso a los menos volatiles (cada uno aporta un riesgo parecido).
      3. Limites por activo y clase, y objetivo de volatilidad del 10 %.
    Si nada cumple, todo en efectivo."""
    sma = precios_usd.rolling(media).mean()
    mom = precios_usd.shift(21) / precios_usd.shift(252) - 1
    elegible = (precios_usd > sma) & (mom > 0) & _con_historia(precios_usd)
    vol = precios_usd.pct_change().rolling(ventana_vol).std()
    inv = (1 / vol).where(elegible)
    pesos = inv.div(inv.sum(axis=1), axis=0).fillna(0.0)
    pesos = _mensualizar(riesgo.aplicar_limites(pesos))
    return riesgo.objetivo_volatilidad(pesos, precios_usd), True


CANDIDATOS = {"tendencia": tendencia, "paridad_riesgo": paridad_riesgo, "analista": analista}
