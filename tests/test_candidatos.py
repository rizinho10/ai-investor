import numpy as np
import pandas as pd

from ai_investor import candidatos


def precios(n=700):
    idx = pd.bdate_range("2015-01-01", periods=n)
    rng = np.random.default_rng(2)
    return pd.DataFrame({t: 100 * np.cumprod(1 + rng.normal(0.0003, 0.01, n)) for t in "ABCD"}, index=idx)


def test_candidatos_no_usan_el_futuro():
    p = precios()
    p2 = p.copy()
    p2.iloc[-30:] *= 2  # alterar el ultimo mes no puede cambiar decisiones anteriores
    for f in (candidatos.momentum, candidatos.volatilidad_inversa):
        w1, _ = f(p)
        w2, _ = f(p2)
        pd.testing.assert_frame_equal(w1.iloc[:-31], w2.iloc[:-31])


def test_pesos_respetan_limites():
    p = precios()
    for f in (candidatos.momentum, candidatos.volatilidad_inversa):
        w, _ = f(p)
        assert (w >= 0).all().all()
        assert (w <= 0.30 + 1e-9).all().all()
        assert (w.sum(axis=1) <= 1 + 1e-9).all()
