import numpy as np
import pandas as pd

from ai_investor import config, datos, estrategias_fase4 as e4, riesgo


def universo(n=900, seed=3):
    idx = pd.bdate_range("2015-01-01", periods=n)
    rng = np.random.default_rng(seed)
    cols = ["SPY", "QQQ", "TLT", "GLD", "BTC-USD", "ETH-USD"]
    vols = [0.01, 0.013, 0.008, 0.009, 0.04, 0.05]
    p = pd.DataFrame({c: 100 * np.cumprod(1 + rng.normal(0.0004, v, n)) for c, v in zip(cols, vols)}, index=idx)
    p.iloc[:300, p.columns.get_loc("ETH-USD")] = np.nan  # ETH aun no existia
    return p


def test_limites_por_clase_y_activo():
    w = pd.DataFrame([[0.5, 0.0, 0.0, 0.0, 0.3, 0.3]], columns=universo().columns)
    r = riesgo.aplicar_limites(w)
    assert r.iloc[0].max() <= config.MAX_PESO_POR_ACTIVO + 1e-9
    assert r[["BTC-USD", "ETH-USD"]].sum(axis=1).iloc[0] <= config.MAX_PESO_POR_CLASE["cripto"] + 1e-9


def test_estrategias_respetan_limites_y_no_usan_el_futuro():
    p = universo()
    p2 = p.copy()
    p2.iloc[-30:] *= 1.8
    for nombre, f in e4.CANDIDATOS.items():
        w1, _ = f(p)
        w2, _ = f(p2)
        pd.testing.assert_frame_equal(w1.iloc[:-31], w2.iloc[:-31], obj=nombre)
        assert (w1 >= -1e-12).all().all()
        assert (w1 <= config.MAX_PESO_POR_ACTIVO + 1e-9).all().all()
        assert (w1[["BTC-USD", "ETH-USD"]].sum(axis=1) <= 0.10 + 1e-9).all()
        assert (w1.sum(axis=1) <= 1 + 1e-9).all()
        # nunca se compra un activo sin un ano de historia
        assert (w1["ETH-USD"].iloc[:300 + config.HISTORIA_MINIMA] == 0).all()


def test_objetivo_volatilidad_no_apalanca_y_reduce():
    p = universo()
    w = pd.DataFrame(0.0, index=p.index, columns=p.columns)
    w["BTC-USD"] = 1.0  # cartera muy volatil
    r = riesgo.objetivo_volatilidad(w, p, objetivo=0.10)
    assert (r.sum(axis=1) <= 1 + 1e-9).all()
    assert r["BTC-USD"].iloc[-1] < 0.5


def test_alinear_calendario_rellena_cripto_hacia_atras():
    idx = pd.date_range("2024-01-05", periods=4)  # vie, sab, dom, lun
    p = pd.DataFrame({"SPY": [1, np.nan, np.nan, 2], "BTC-USD": [10, 11, 12, 13]}, index=idx, dtype=float)
    a = datos.alinear_calendario(p)
    assert list(a.index) == [idx[0], idx[3]]
    assert a["BTC-USD"].tolist() == [10, 13]


def test_var_y_estres():
    p = universo(n=1500)
    w = pd.Series({"SPY": 0.5, "TLT": 0.5})
    var, cvar = riesgo.var_cvar(w, p.pct_change())
    assert cvar <= var < 0.05


def test_reintenta_ticker_que_falla(monkeypatch):
    idx = pd.bdate_range("2024-01-01", periods=5)
    llamadas = []

    def falso(tickers, inicio=None):
        llamadas.append(list(tickers))
        if tickers == ["COP=X"]:
            return pd.DataFrame({"COP=X": 4000.0}, index=idx)
        df = pd.DataFrame({t: 100.0 for t in tickers}, index=idx)
        if len(tickers) > 1:
            df["EEM"] = np.nan  # fallo puntual en la descarga conjunta
        return df

    monkeypatch.setattr(datos, "descargar_precios", falso)
    p, tasa, cal = datos.preparar_universo(["SPY", "EEM"])
    assert cal["descartados"] == []
    assert p["EEM"].notna().all()
    assert ["EEM"] in llamadas
