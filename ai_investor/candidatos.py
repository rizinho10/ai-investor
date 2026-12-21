"""Fase 3: estrategias candidatas.

Todas rebalancean una vez al mes (primer dia de cotizacion del mes) para
contener comisiones, y todas usan solo informacion anterior a cada decision.
La senal del dia t se aplica en t+1 (shift(1)).
"""

import numpy as np
import pandas as pd

from . import config
from .indicadores import rsi


def _dias_de_rebalanceo(indice):
    meses = pd.Series(indice.to_period("M"), index=indice)
    return meses != meses.shift(1)


def _mensualizar(pesos_diarios):
    """Mantiene fijos los pesos durante el mes; solo cambian en el rebalanceo."""
    marca = _dias_de_rebalanceo(pesos_diarios.index)
    pesos = pesos_diarios.where(marca, np.nan).ffill().fillna(0.0)
    return pesos.shift(1).fillna(0.0)


def _limitar(pesos):
    """Aplica el maximo por activo; lo que sobra queda en efectivo."""
    return pesos.clip(upper=config.MAX_PESO_POR_ACTIVO)


def momentum(precios_usd, ventana=252, salto=21, top=2):
    """Compra los `top` activos con mejor rentabilidad de 12 meses (sin el ultimo mes),
    solo si esa rentabilidad es positiva (momentum absoluto)."""
    rend = precios_usd.shift(salto) / precios_usd.shift(ventana) - 1
    rango = rend.rank(axis=1, ascending=False)
    elegidos = (rango <= top) & (rend > 0)
    pesos = elegidos.astype(float) * config.MAX_PESO_POR_ACTIVO
    return _mensualizar(pesos), True


def volatilidad_inversa(precios_usd, ventana=63):
    """Pesa mas a los activos menos volatiles (paridad de riesgo simplificada)."""
    vol = precios_usd.pct_change().rolling(ventana).std()
    inv = 1 / vol
    pesos = inv.div(inv.sum(axis=1), axis=0)
    return _mensualizar(_limitar(pesos).fillna(0.0)), True


def caracteristicas(precios_usd):
    """Variables por activo y dia. Todas miran hacia atras."""
    filas = []
    for a in precios_usd.columns:
        s = precios_usd[a]
        r = s.pct_change()
        df = pd.DataFrame({
            "r21": s / s.shift(21) - 1,
            "r63": s / s.shift(63) - 1,
            "r252": s / s.shift(252) - 1,
            "vol21": r.rolling(21).std(),
            "rsi14": rsi(s) / 100,
            "dist200": s / s.rolling(200).mean() - 1,
            # objetivo: rentabilidad de los proximos 21 dias (SOLO para entrenar)
            "futuro21": s.shift(-21) / s - 1,
        })
        df["activo"] = a
        filas.append(df)
    return pd.concat(filas).dropna(subset=["r252", "dist200"])


VARIABLES = ["r21", "r63", "r252", "vol21", "rsi14", "dist200"]


def aprendizaje_automatico(precios_usd, umbral=0.55, min_anios=3):
    """Regresion logistica con validacion walk-forward.

    Cada mes se entrena con los datos anteriores cuya rentabilidad futura de
    21 dias ya era conocida en ese momento (se dejan 21 dias de margen para no
    filtrar informacion futura). Se compra un activo si la probabilidad
    estimada de subir en el proximo mes supera el umbral.
    """
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    datos = caracteristicas(precios_usd)
    indice = precios_usd.index
    marcas = indice[_dias_de_rebalanceo(indice).values]
    pesos = pd.DataFrame(np.nan, index=indice, columns=precios_usd.columns)
    inicio_modelo = indice[0] + pd.DateOffset(years=min_anios)
    diagnostico = []

    for fecha in marcas:
        if fecha < inicio_modelo:
            pesos.loc[fecha] = 0.0
            continue
        pos = indice.get_loc(fecha)
        limite = indice[max(pos - 21, 0)]  # objetivos ya conocidos en `fecha`
        entreno = datos[(datos.index < limite)].dropna(subset=["futuro21"])
        modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
        modelo.fit(entreno[VARIABLES], (entreno["futuro21"] > 0).astype(int))

        hoy = datos[datos.index == fecha]
        if hoy.empty:
            pesos.loc[fecha] = 0.0
            continue
        prob = pd.Series(modelo.predict_proba(hoy[VARIABLES])[:, 1], index=hoy["activo"].values)
        fila = (prob > umbral).astype(float) * min(1 / len(precios_usd.columns), config.MAX_PESO_POR_ACTIVO)
        pesos.loc[fecha] = fila.reindex(precios_usd.columns).fillna(0.0)
        for a in prob.index:
            diagnostico.append({"fecha": fecha, "activo": a, "prob": prob[a]})

    pesos = pesos.ffill().fillna(0.0).shift(1).fillna(0.0)
    return pesos, True, pd.DataFrame(diagnostico)
