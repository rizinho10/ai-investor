"""Genera el informe diario en Markdown a partir de la simulacion en vivo.

Todo lo que no se puede calcular con datos verificables se dice explicitamente.
"""

from . import config


def pct(x):
    return f"{x:+.2%}"


def cop(x):
    return f"{x:,.0f}".replace(",", ".") + " COP"


def usd(x):
    return f"{x:,.2f} USD"


def generar(hoy, tasa, tasa_fecha, simulaciones, tecnico, calidad, metricas_vivo,
            principal=None, referencia=None, analisis=""):
    """simulaciones: {nombre: (curva, operaciones)} solo del periodo en vivo."""
    principal = principal or config.MODELO_VIVO
    referencia = referencia or "referencia"
    curva, ops = simulaciones[principal]
    dias = len(curva)

    v0, v1 = config.CAPITAL_INICIAL_COP, curva["valor_cop"].iloc[-1]
    vprev = curva["valor_cop"].iloc[-2] if dias > 1 else v0
    efectivo = curva["efectivo_cop"].iloc[-1]
    L = []
    w = L.append

    w(f"# INFORME DIARIO — AI INVESTOR — {hoy}")
    w("")
    w("> Simulación. Ningún valor de este informe corresponde a dinero real ni es una recomendación de inversión.")
    w(f"> Datos: Yahoo Finance (yfinance), último cierre disponible {tasa_fecha}. Generado automáticamente.")
    w("")

    w("## 1. Resumen ejecutivo")
    w("")
    w(f"- Modelo en vivo: `{principal}` (versión {config.VERSION_MODELO}), desde {config.FECHA_INICIO_VIVO} ({dias} sesiones).")
    w(f"- Valor inicial: {cop(v0)} ({usd(v0 / curva['tasa'].iloc[0])}).")
    w(f"- Valor actual: {cop(v1)} ({usd(v1 / tasa)}).")
    w(f"- Resultado simulado: {cop(v1 - v0)}, de los cuales {cop(ops['comision_cop'].sum() if len(ops) else 0)} se fueron en comisiones hipotéticas.")
    w(f"- Rentabilidad del día: {pct(v1 / vprev - 1)}. Acumulada en COP: {pct(v1 / v0 - 1)}. "
      f"Acumulada en USD: {pct((v1 / tasa) / (v0 / curva['tasa'].iloc[0]) - 1)}.")
    w(f"- Aportes adicionales: 0 COP.")
    w(f"- Tasa USD/COP usada: {tasa:,.0f} ({tasa_fecha}, Yahoo Finance).")
    w("")

    w("## 2. Distribución del portafolio")
    w("")
    w("| Activo | Valor | % cartera |")
    w("|---|---|---|")
    for a in [c[4:] for c in curva.columns if c.startswith("pos_")]:
        val = curva[f"pos_{a}"].iloc[-1]
        if val > 0:
            w(f"| {a} ({config.UNIVERSO.get(a, (a,))[0]}) | {cop(val)} | {val / v1:.1%} |")
    w(f"| Efectivo | {cop(efectivo)} | {efectivo / v1:.1%} |")
    w("")

    w("## 3. Movimientos del día")
    w("")
    hoy_ops = ops[ops["fecha"] == curva.index[-1].date().isoformat()] if len(ops) else ops
    if len(hoy_ops):
        for _, o in hoy_ops.iterrows():
            w(f"- {o['tipo']} {o['activo']}: {cop(o['importe_cop'])} a {o['precio_cop']:,.0f} COP/unidad, "
              f"comisión {cop(o['comision_cop'])}. Motivo: {o['motivo']}.")
    else:
        w("- Ninguna operación. Las señales no cambiaron, así que no había motivo para operar.")
    w("")

    w("## 4. Análisis técnico rápido")
    w("")
    w("| Activo | Cierre | Día | 20 días | RSI14 | Tendencia 50/200 | Vol. 20d |")
    w("|---|---|---|---|---|---|---|")
    for a, r in tecnico.iterrows():
        w(f"| {a} | {r['cierre_usd']} USD | {pct(r['cambio_dia'])} | {pct(r['cambio_20d'])} | {r['rsi14']} | "
          f"{r['tendencia']} ({pct(r['distancia_cruce'])}) | {r['volatilidad_20d']:.1%} |")
    w("")
    sobre = [a for a, r in tecnico.iterrows() if r["rsi14"] > 70]
    bajo = [a for a, r in tecnico.iterrows() if r["rsi14"] < 30]
    if sobre:
        w(f"- RSI por encima de 70 (posible sobrecompra): {', '.join(sobre)}.")
    if bajo:
        w(f"- RSI por debajo de 30 (posible sobreventa): {', '.join(bajo)}.")
    w("- Noticias: el sistema no tiene una fuente automática y verificable, así que no las incluye para no inventar nada. El contexto macro medible está en la sección de análisis.")
    malos = calidad.get("USDCOP", {}).get("datos_erroneos_descartados", 0)
    w(f"- Calidad de datos: {malos} valores erróneos de la tasa USD/COP descartados en el histórico.")
    if calidad.get("descartados"):
        w(f"- **Aviso:** hoy no se pudieron descargar {', '.join(calidad['descartados'])}. Quedan fuera del análisis y de la cartera hasta que vuelvan los datos.")
    w("")

    w("## 5. Evaluación del modelo")
    w("")
    w("| Estrategia | Valor | Rent. COP | Rent. USD | Máx. caída | Operaciones |")
    w("|---|---|---|---|---|---|")
    for nombre, m in metricas_vivo.items():
        w(f"| {nombre} | {cop(m['valor_final_cop'])} | {pct(m['rentabilidad_total'])} | {pct(m['rentabilidad_usd'])} | "
          f"{m['max_drawdown']:.1%} | {m['num_operaciones']} |")
    w("")
    w("- Los modelos distintos del modelo en vivo se simulan en la sombra: no deciden nada, solo se miden con datos reales desde el inicio en vivo.")
    w("- Recordatorio del backtest (fase 4): en la prueba 2022–2026 ningún modelo activo superó a la referencia multi-mercado en rentabilidad por unidad de caída.")
    w("- Cambios propuestos: ninguno. No se ajustan parámetros por resultados de pocos días.")
    w("")

    w(analisis)

    w("## 6. Conclusión del director")
    w("")
    m_mod, m_ref = metricas_vivo[principal], metricas_vivo[referencia]
    if principal == referencia:
        w(f"El modelo en vivo es la propia referencia (comprar y mantener diversificado), porque ningún modelo activo pasó el protocolo. "
          f"Con {dias} sesiones, lo útil es comparar los modelos en la sombra: hasta {config.DIAS_MINIMOS_EVALUACION} sesiones, cualquier diferencia es ruido.")
    elif dias < config.DIAS_MINIMOS_EVALUACION:
        w(f"Con {dias} sesiones en vivo no hay evidencia suficiente para decir si el sistema mejora o empeora "
          f"(el mínimo fijado es {config.DIAS_MINIMOS_EVALUACION}). Diferencia actual frente a comprar y mantener: "
          f"{pct(m_mod['rentabilidad_total'] - m_ref['rentabilidad_total'])}. Es ruido hasta que se demuestre lo contrario.")
    else:
        dif = m_mod["rentabilidad_total"] - m_ref["rentabilidad_total"]
        estado = "por encima" if dif > 0 else "por debajo"
        w(f"Tras {dias} sesiones, el modelo va {estado} de comprar y mantener ({pct(dif)}), con máxima caída "
          f"{m_mod['max_drawdown']:.1%} frente a {m_ref['max_drawdown']:.1%}.")
    w("")
    return "\n".join(L)
