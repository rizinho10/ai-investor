"""Estrategias. Cada una recibe precios y devuelve pesos objetivo por dia.

Un peso es la fraccion de la cartera que se quiere en cada activo (0.25 = 25 %).
Lo que no se asigna queda en efectivo virtual.

Regla anti-trampa: la senal calculada con el cierre del dia t se aplica
al dia siguiente (shift(1)), asi nunca se usa informacion futura.
"""

import pandas as pd

from . import config


def comprar_y_mantener(precios):
    """Referencia: reparte el capital a partes iguales el primer dia y no toca nada."""
    n = len(precios.columns)
    peso = min(1 / n, config.MAX_PESO_POR_ACTIVO) if n > 1 else 1.0
    pesos = pd.DataFrame(0.0, index=precios.index, columns=precios.columns)
    pesos.iloc[0] = peso
    return pesos, False  # False = no rebalancear tras el primer dia


def cruce_medias(precios, corta=config.MEDIA_CORTA, larga=config.MEDIA_LARGA):
    """Mantiene un activo solo cuando su media corta esta por encima de la larga."""
    media_c = precios.rolling(corta).mean()
    media_l = precios.rolling(larga).mean()
    senal = (media_c > media_l).astype(float)

    n = len(precios.columns)
    peso_unitario = min(1 / n, config.MAX_PESO_POR_ACTIVO)
    pesos = (senal * peso_unitario).shift(1).fillna(0.0)
    return pesos, True  # True = ajustar cuando cambie la senal
