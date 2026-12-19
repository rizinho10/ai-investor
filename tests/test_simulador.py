"""Pruebas con datos inventados (no reales) para comprobar que el simulador cuadra.

Uso:  python -m pytest
"""

import numpy as np
import pandas as pd
import pytest

from ai_investor import estrategias, metricas, simulador


def precios_falsos(dias=400):
    idx = pd.bdate_range("2020-01-01", periods=dias)
    rng = np.random.default_rng(0)
    datos = {t: 100 * np.cumprod(1 + rng.normal(0.0003, 0.01, dias)) for t in "ABCD"}
    return pd.DataFrame(datos, index=idx)


def test_sin_comisiones_el_valor_sigue_a_los_precios():
    p = precios_falsos()
    pesos, reb = estrategias.comprar_y_mantener(p)
    curva, _ = simulador.simular(p, pesos, reb, "bh", comision=0)
    esperado = 50_000 * 0.25 * (p.iloc[-1] / p.iloc[0]).sum()
    assert curva["valor_cop"].iloc[-1] == pytest.approx(esperado, rel=1e-9)


def test_nunca_hay_efectivo_negativo():
    p = precios_falsos()
    pesos, reb = estrategias.cruce_medias(p, corta=10, larga=30)
    curva, ops = simulador.simular(p, pesos, reb, "medias")
    assert (curva["efectivo_cop"] > -1e-6).all()
    assert len(ops) > 0


def test_senal_no_usa_el_futuro():
    p = precios_falsos()
    pesos1, _ = estrategias.cruce_medias(p, 10, 30)
    p2 = p.copy()
    p2.iloc[-1] *= 3  # cambiar el ultimo dia no puede alterar pesos anteriores
    pesos2, _ = estrategias.cruce_medias(p2, 10, 30)
    pd.testing.assert_frame_equal(pesos1.iloc[:-1], pesos2.iloc[:-1])


def test_apalancamiento_prohibido():
    p = precios_falsos(10)
    pesos = pd.DataFrame(0.5, index=p.index, columns=p.columns)
    with pytest.raises(ValueError):
        simulador.simular(p, pesos, True, "x")


def test_metricas_drawdown():
    curva = pd.DataFrame({"valor_cop": [100, 120, 60, 90]})
    m = metricas.calcular(curva, pd.DataFrame(columns=["comision_cop"]))
    assert m["max_drawdown"] == -0.5
