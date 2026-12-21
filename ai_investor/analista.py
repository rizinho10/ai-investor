"""Fase 4: analisis de mercado al estilo de un analista, solo con datos verificables.

Cada afirmacion sale de un numero calculado aqui. Lo que el sistema no sabe
(noticias, resultados de empresas, decisiones de bancos centrales) se dice.
"""

import numpy as np
import pandas as pd

from . import config, riesgo


def _p(x):
    return "n/d" if pd.isna(x) else f"{x:+.1%}"


def _cop(x):
    return f"{x:,.0f}".replace(",", ".") + " COP"


def ficha_activo(s):
    """Indicadores de un activo (serie de precios en USD)."""
    s = s.dropna()
    if len(s) < config.HISTORIA_MINIMA:
        return None
    from .indicadores import rsi
    sma200 = s.rolling(200).mean().iloc[-1]
    mom12 = s.iloc[-22] / s.iloc[-253] - 1
    f = {
        "r1m": s.iloc[-1] / s.iloc[-22] - 1,
        "r3m": s.iloc[-1] / s.iloc[-64] - 1,
        "mom12": mom12,
        "vs_sma200": s.iloc[-1] / sma200 - 1,
        "vol": s.pct_change().iloc[-63:].std() * np.sqrt(252),
        "caida_max52": s.iloc[-1] / s.iloc[-252:].max() - 1,
        "rsi": rsi(s).iloc[-1],
    }
    puntos = int(f["vs_sma200"] > 0) + int(mom12 > 0) + int(f["r3m"] > 0)
    if f["vs_sma200"] > 0 and mom12 > 0:
        veredicto = "Sobreextendido: mantener, no ampliar" if f["rsi"] > 75 else "Comprar / mantener"
    elif f["vs_sma200"] <= 0 and mom12 <= 0:
        veredicto = "Evitar"
    else:
        veredicto = "Vigilar"
    f["puntos"], f["veredicto"] = puntos, veredicto
    return f


def regimen(precios_usd, macro, usdcop):
    """Lectura del contexto general. Devuelve (lineas, puntos_riesgo)."""
    L, alertas = [], 0

    def ultimo(t):
        return macro[t].dropna().iloc[-1] if t in macro and macro[t].notna().any() else np.nan

    spy = precios_usd["SPY"].dropna()
    spy_ok = spy.iloc[-1] > spy.rolling(200).mean().iloc[-1]
    L.append(f"- Bolsa de EE. UU.: el S&P 500 está {'por encima' if spy_ok else 'por debajo'} de su media de 200 días "
             f"({_p(spy.iloc[-1] / spy.rolling(200).mean().iloc[-1] - 1)}). "
             + ("Tendencia de fondo alcista." if spy_ok else "Tendencia de fondo bajista: prudencia."))
    alertas += 0 if spy_ok else 1

    vix = ultimo("^VIX")
    if not pd.isna(vix):
        estado = "calma" if vix < 15 else "normal" if vix < 25 else "tensión" if vix < 35 else "pánico"
        L.append(f"- Miedo del mercado (VIX): {vix:.1f}, nivel de {estado}.")
        alertas += int(vix >= 25)

    tnx, irx = ultimo("^TNX"), ultimo("^IRX")
    if not (pd.isna(tnx) or pd.isna(irx)):
        dif = tnx - irx
        L.append(f"- Curva de tipos EE. UU.: bono a 10 años {tnx:.2f} %, letra a 3 meses {irx:.2f} %, diferencia {dif:+.2f} puntos. "
                 + ("Invertida: históricamente ha precedido recesiones, aunque con mucho retraso." if dif < 0
                    else "Pendiente positiva: sin señal de recesión por este lado."))
        alertas += int(dif < 0)

    for t, nombre in (("DX-Y.NYB", "Dólar global (DXY)"), ("CL=F", "Petróleo WTI")):
        if t in macro and macro[t].notna().sum() > 200:
            m = macro[t].dropna()
            L.append(f"- {nombre}: {_p(m.iloc[-1] / m.iloc[-64] - 1)} en 3 meses, "
                     f"{'sobre' if m.iloc[-1] > m.rolling(200).mean().iloc[-1] else 'bajo'} su media de 200 días.")

    c = usdcop.dropna()
    L.append(f"- Peso colombiano: {c.iloc[-1]:,.0f} COP por dólar, {_p(c.iloc[-1] / c.iloc[-64] - 1)} en 3 meses. "
             "Si el dólar sube frente al peso, los activos en dólares valen más en pesos (y al revés).")
    if "BTC-USD" in precios_usd:
        b = precios_usd["BTC-USD"].dropna()
        L.append(f"- Cripto: Bitcoin {_p(b.iloc[-1] / b.iloc[-64] - 1)} en 3 meses, "
                 f"{'sobre' if b.iloc[-1] > b.rolling(200).mean().iloc[-1] else 'bajo'} su media de 200 días.")

    lectura = ("favorable" if alertas == 0 else "mixto" if alertas == 1 else "defensivo")
    L.append(f"- **Lectura del régimen: {lectura}** ({alertas} {'señal' if alertas == 1 else 'señales'} de riesgo de 3 posibles: tendencia del S&P 500, VIX ≥ 25, curva invertida).")
    return L, lectura


def generar(precios_usd, macro, usdcop, pesos_actuales, valor_cop, reactivo=False):
    """Seccion de analisis del informe diario.

    pesos_actuales: Serie activo -> fraccion de la cartera hoy (sin el efectivo).
    """
    L = []
    w = L.append
    w("## Análisis de mercado (analista)")
    w("")
    w("### Contexto general")
    w("")
    lineas, lectura = regimen(precios_usd, macro, usdcop)
    L.extend(lineas)
    w("")

    w("### Ficha de cada mercado")
    w("")
    w("| Activo | Qué es | 1 mes | 3 meses | 12 meses* | vs media 200 | Volatilidad | Desde máx. 1 año | RSI | Veredicto |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    fichas = {}
    for a in precios_usd.columns:
        f = ficha_activo(precios_usd[a])
        if f is None:
            continue
        fichas[a] = f
        w(f"| {a} | {config.UNIVERSO.get(a, (a,))[0]} | {_p(f['r1m'])} | {_p(f['r3m'])} | {_p(f['mom12'])} | "
          f"{_p(f['vs_sma200'])} | {f['vol']:.0%} | {_p(f['caida_max52'])} | {f['rsi']:.0f} | {f['veredicto']} |")
    w("")
    w("\\* 12 meses sin contar el último (así se mide el momentum en los estudios académicos).")
    w("")
    fuertes = sorted([a for a, f in fichas.items() if f["veredicto"].startswith("Comprar")],
                     key=lambda a: -fichas[a]["mom12"])
    evitar = [a for a, f in fichas.items() if f["veredicto"] == "Evitar"]
    if fuertes:
        w(f"- Mercados con tendencia y momentum a favor (de más a menos fuerte): {', '.join(fuertes)}.")
    if evitar:
        w(f"- Mercados en tendencia bajista, que el modelo no compra: {', '.join(evitar)}.")
    frontera = [f"{a} ({_p(f['vs_sma200'])})" for a, f in fichas.items() if abs(f["vs_sma200"]) < 0.02]
    if frontera:
        w(f"- Cerca de cambiar de señal (a menos de un 2 % de su media de 200 días): {', '.join(frontera)}.")
    w("")

    rend = precios_usd.pct_change()
    if "SPY" in rend:
        corr = rend.iloc[-126:].corr()["SPY"].drop("SPY").sort_values()
        w("### Diversificación")
        w("")
        w(f"- Los que menos se mueven con la bolsa de EE. UU. en los últimos 6 meses (correlación con SPY): "
          + ", ".join(f"{a} ({c:+.2f})" for a, c in corr.head(3).items())
          + ". Son los que más ayudan a amortiguar una caída de la bolsa.")
        w("")

    w("### Riesgo de la cartera actual")
    w("")
    invertido = pesos_actuales[pesos_actuales > 0]
    if invertido.sum() <= 0:
        w("- La cartera está en efectivo. Riesgo de mercado: nulo (salvo la moneda, si se mide en dólares).")
    else:
        vol = riesgo.volatilidad_cartera(pesos_actuales, rend.iloc[-63:].fillna(0.0))
        var, cvar = riesgo.var_cvar(pesos_actuales, rend)
        w(f"- Volatilidad prevista: {vol:.1%} anual (objetivo del sistema: {config.VOLATILIDAD_OBJETIVO:.0%}).")
        w(f"- En un mes malo (1 de cada 20), la cartera perdería al menos {_p(-abs(var))} "
          f"(unos {_cop(abs(var) * valor_cop)}). En los meses peores que ese, la pérdida media es {_p(-abs(cvar))} "
          f"({_cop(abs(cvar) * valor_cop)}). Calculado con los últimos 5 años reales (VaR y CVaR al 95 %).")
        w("- Si se repitiera una crisis pasada con la cartera de hoy (sin que el modelo reaccione):")
        for e in riesgo.pruebas_estres(pesos_actuales, precios_usd):
            nota = f" ({', '.join(e['sin_datos'])} no existía y cuenta como efectivo)" if e["sin_datos"] else ""
            w(f"  - {e['crisis']}: {_p(e['resultado'])}, unos {_cop(e['resultado'] * valor_cop)}{nota}.")
        if reactivo:
            w("  El modelo revisa la cartera cada mes y reduce posiciones en tendencia bajista, "
              "así que la caída real sería normalmente menor, pero no se puede garantizar.")
        else:
            w("  El modelo en vivo (comprar y mantener) no reacciona a las caídas: estas cifras son lo que se perdería de verdad.")
    w("")

    w("### Opinión del analista")
    w("")
    if lectura == "defensivo":
        w("El contexto pide prudencia: varias señales de riesgo a la vez. Es momento de proteger capital, no de buscar más rentabilidad.")
    elif lectura == "mixto":
        w("Contexto mixto: hay una señal de riesgo. Se mantiene la disciplina del modelo sin aumentar el riesgo.")
    else:
        w("Contexto favorable según las señales medibles. Aun así, el modelo no sube el riesgo por encima de su objetivo.")
    w("")
    w("Lo que este análisis **no** tiene: noticias, resultados de empresas, decisiones de bancos centrales ni opinión humana. "
      "Por eso no hace predicciones de precio: solo describe tendencia, riesgo y contexto con datos de Yahoo Finance.")
    w("")
    return "\n".join(L)
