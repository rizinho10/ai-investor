import pandas as pd

from ai_investor.datos import limpiar_tasa


def test_limpiar_tasa_quita_valores_divididos_por_100():
    idx = pd.bdate_range("2015-01-01", periods=20)
    tasa = pd.Series([2400.0 + i for i in range(20)], index=idx)
    tasa.iloc[8] = 24.1
    tasa.iloc[14] = 250.0
    limpia, descartados = limpiar_tasa(tasa)
    assert descartados == 2
    assert limpia.min() > 2000
