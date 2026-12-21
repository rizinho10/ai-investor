"""Indicadores tecnicos basicos. Todos miran solo hacia atras."""

import pandas as pd


def rsi(serie, periodo=14):
    cambio = serie.diff()
    subidas = cambio.clip(lower=0).ewm(alpha=1 / periodo, adjust=False).mean()
    bajadas = (-cambio.clip(upper=0)).ewm(alpha=1 / periodo, adjust=False).mean()
    rs = subidas / bajadas
    return 100 - 100 / (1 + rs)


def resumen_tecnico(precios_usd, corta=50, larga=200):
    """Una fila por activo con la foto tecnica del ultimo dia disponible."""
    filas = []
    for a in precios_usd.columns:
        s = precios_usd[a].dropna()
        mc, ml = s.rolling(corta).mean().iloc[-1], s.rolling(larga).mean().iloc[-1]
        filas.append({
            "activo": a,
            "fecha": s.index[-1].date().isoformat(),
            "cierre_usd": round(s.iloc[-1], 2),
            "cambio_dia": s.pct_change().iloc[-1],
            "cambio_20d": s.iloc[-1] / s.iloc[-21] - 1,
            "rsi14": round(rsi(s).iloc[-1], 1),
            "media_corta": round(mc, 2),
            "media_larga": round(ml, 2),
            "tendencia": "alcista" if mc > ml else "bajista",
            "distancia_cruce": mc / ml - 1,
            "volatilidad_20d": s.pct_change().iloc[-20:].std() * (252 ** 0.5),
        })
    return pd.DataFrame(filas).set_index("activo")
