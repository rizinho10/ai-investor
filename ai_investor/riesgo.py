"""Fase 4: control de riesgo.

Tres capas, en este orden, todas con datos del pasado:
  1. Limites por activo y por clase (cripto como maximo 10 %, etc.).
  2. Objetivo de volatilidad: si la cartera prevista es mas volatil que el
     objetivo, se reduce todo en proporcion y el resto queda en efectivo.
     Nunca se apalanca (factor maximo 1).
  3. Medidas de riesgo para el informe: VaR y CVaR historicos y pruebas de
     estres con crisis reales.
"""

import numpy as np
import pandas as pd

from . import config

DIAS = 252

# Crisis reales para las pruebas de estres (fechas en que ocurrieron)
CRISIS = {
    "Covid (feb-mar 2020)": ("2020-02-19", "2020-03-23"),
    "Subida de tipos 2022": ("2022-01-03", "2022-10-12"),
    "Venta de diciembre 2018": ("2018-09-20", "2018-12-24"),
    "Desplome cripto 2018": ("2018-01-06", "2018-12-15"),
}


def clase_de(activo):
    return config.UNIVERSO.get(activo, ("", "otros"))[1]


def aplicar_limites(pesos, max_activo=config.MAX_PESO_POR_ACTIVO,
                    max_clase=config.MAX_PESO_POR_CLASE):
    """Recorta cada fila para respetar limites por activo y por clase.

    Lo recortado no se reparte: queda en efectivo (mas prudente).
    """
    pesos = pesos.clip(lower=0, upper=max_activo)
    for clase, tope in max_clase.items():
        cols = [a for a in pesos.columns if clase_de(a) == clase]
        if not cols:
            continue
        total = pesos[cols].sum(axis=1)
        factor = (tope / total).where(total > tope, 1.0)
        pesos[cols] = pesos[cols].mul(factor, axis=0)
    return pesos


def volatilidad_cartera(pesos_fila, rend_pasados):
    """Volatilidad anual prevista de unos pesos, con la covarianza del pasado."""
    w = pesos_fila.reindex(rend_pasados.columns).fillna(0.0).values
    cov = rend_pasados.cov().fillna(0.0).values * DIAS
    return float(np.sqrt(max(w @ cov @ w, 0.0)))


def objetivo_volatilidad(pesos, precios_usd, objetivo=config.VOLATILIDAD_OBJETIVO, ventana=63):
    """Escala los pesos para que la volatilidad prevista no pase del objetivo.

    `pesos` debe estar ya desplazado (se aplica en t con datos hasta t-1), asi que
    la covarianza se calcula con rendimientos hasta el dia anterior.
    """
    rend = precios_usd.pct_change()
    salida = pesos.copy()
    previa, factor, mes = None, 1.0, None
    for i, fecha in enumerate(pesos.index):
        fila = pesos.loc[fecha]
        # se recalcula cuando cambian los pesos y, ademas, una vez al mes
        if previa is None or not fila.equals(previa) or fecha.month != mes:
            mes = fecha.month
            pasado = rend.iloc[max(0, i - ventana):i].dropna(how="all")
            if fila.sum() > 0 and len(pasado) >= 20:
                vol = volatilidad_cartera(fila, pasado.fillna(0.0))
                factor = min(1.0, objetivo / vol) if vol > 0 else 1.0
            else:
                factor = 1.0
            previa = fila
        salida.loc[fecha] = fila * factor
    return salida


def var_cvar(pesos_fila, rend_usd, horizonte=21, nivel=0.95, anios=5):
    """VaR y CVaR historicos a `horizonte` dias, en tanto por uno (negativos = perdida).

    Usa los ultimos `anios` de rendimientos reales de cada activo con los pesos de hoy.
    """
    r = rend_usd.iloc[-anios * DIAS:].fillna(0.0)
    w = pesos_fila.reindex(r.columns).fillna(0.0)
    cartera = (r * w).sum(axis=1)
    acumulado = (1 + cartera).rolling(horizonte).apply(np.prod, raw=True).dropna() - 1
    if acumulado.empty:
        return np.nan, np.nan
    var = acumulado.quantile(1 - nivel)
    cvar = acumulado[acumulado <= var].mean()
    return float(var), float(cvar)


def pruebas_estres(pesos_fila, precios_usd):
    """Cuanto habria perdido la cartera de HOY en cada crisis real.

    Los activos que no existian en esa crisis cuentan como efectivo (se avisa).
    """
    filas = []
    for nombre, (ini, fin) in CRISIS.items():
        tramo = precios_usd.loc[ini:fin]
        if len(tramo) < 2:
            continue
        cambio = tramo.iloc[-1] / tramo.iloc[0] - 1
        faltan = [a for a in pesos_fila.index if pesos_fila[a] > 0 and pd.isna(cambio.get(a))]
        w = pesos_fila.reindex(cambio.index).fillna(0.0)
        filas.append({"crisis": nombre, "resultado": float((w * cambio.fillna(0.0)).sum()),
                      "sin_datos": faltan})
    return filas
