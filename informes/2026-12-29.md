# INFORME DIARIO — AI INVESTOR — 2026-12-30

> Simulación. Ningún valor de este informe corresponde a dinero real ni es una recomendación de inversión.
> Datos: Yahoo Finance (yfinance), último cierre disponible 2026-12-29. Generado automáticamente.

## 1. Resumen ejecutivo

- Modelo en vivo: `referencia` (versión 0.4.0), desde 2026-12-21 (6 sesiones).
- Valor inicial: 50.000 COP (14.93 USD).
- Valor actual: 50.944 COP (14.92 USD).
- Resultado simulado: 944 COP, de los cuales 237 COP se fueron en comisiones hipotéticas.
- Rentabilidad del día: -0.03%. Acumulada en COP: +1.89%. Acumulada en USD: -0.04%.
- Aportes adicionales: 0 COP.
- Tasa USD/COP usada: 3,414 (2026-12-29, Yahoo Finance).

## 2. Distribución del portafolio

| Activo | Valor | % cartera |
|---|---|---|
| SPY (Acciones EE. UU. (S&P 500)) | 3.946 COP | 7.7% |
| QQQ (Tecnologicas EE. UU. (Nasdaq 100)) | 3.901 COP | 7.7% |
| EFA (Acciones de paises desarrollados sin EE. UU.) | 3.971 COP | 7.8% |
| EEM (Acciones de mercados emergentes) | 3.865 COP | 7.6% |
| COLO (Acciones de Colombia (Global X MSCI Colombia, antes GXG)) | 3.941 COP | 7.7% |
| VNQ (Inmobiliario cotizado EE. UU. (REIT)) | 4.002 COP | 7.9% |
| IEF (Bonos del Tesoro EE. UU. 7-10 anos) | 3.911 COP | 7.7% |
| TLT (Bonos del Tesoro EE. UU. 20+ anos) | 3.894 COP | 7.6% |
| TIP (Bonos ligados a la inflacion EE. UU.) | 3.919 COP | 7.7% |
| GLD (Oro) | 3.837 COP | 7.5% |
| DBC (Cesta de materias primas (petroleo, metales, agricolas)) | 3.829 COP | 7.5% |
| BTC-USD (Bitcoin) | 2.774 COP | 5.4% |
| ETH-USD (Ethereum) | 2.698 COP | 5.3% |
| Efectivo | 2.456 COP | 4.8% |

## 3. Movimientos del día

- Ninguna operación. Las señales no cambiaron, así que no había motivo para operar.

## 4. Análisis técnico rápido

| Activo | Cierre | Día | 20 días | RSI14 | Tendencia 50/200 | Vol. 20d |
|---|---|---|---|---|---|---|
| SPY | 736.27 USD | -0.31% | +0.78% | 55.3 | alcista (+0.23%) | 20.5% |
| QQQ | 674.72 USD | -0.58% | +2.70% | 54.3 | bajista (-2.52%) | 28.0% |
| EFA | 99.9 USD | -0.31% | +0.09% | 51.9 | bajista (-1.20%) | 16.2% |
| EEM | 56.73 USD | -0.07% | -3.74% | 46.3 | bajista (-6.56%) | 24.7% |
| COLO | 42.73 USD | -0.05% | -0.40% | 48.3 | alcista (+1.41%) | 20.0% |
| VNQ | 97.44 USD | -0.65% | +3.26% | 63.4 | alcista (+0.91%) | 11.2% |
| IEF | 90.51 USD | -0.23% | -0.53% | 45.6 | bajista (-0.61%) | 5.5% |
| TLT | 79.45 USD | -0.28% | -1.74% | 41.1 | bajista (-1.29%) | 10.1% |
| TIP | 104.04 USD | -0.14% | -0.84% | 41.1 | bajista (-0.91%) | 3.7% |
| GLD | 324.24 USD | -1.45% | -2.38% | 36.9 | bajista (-10.22%) | 24.5% |
| DBC | 27.8 USD | -0.96% | -5.35% | 30.3 | alcista (+1.09%) | 18.5% |
| BTC-USD | 48965.03 USD | +0.00% | -17.76% | 40.5 | bajista (-10.23%) | 81.7% |
| ETH-USD | 1572.89 USD | +0.00% | -5.42% | 46.6 | bajista (-10.98%) | 65.5% |

- Noticias: el sistema no tiene una fuente automática y verificable, así que no las incluye para no inventar nada. El contexto macro medible está en la sección de análisis.
- Calidad de datos: 7 valores erróneos de la tasa USD/COP descartados en el histórico.

## 5. Evaluación del modelo

| Estrategia | Valor | Rent. COP | Rent. USD | Máx. caída | Operaciones |
|---|---|---|---|---|---|
| referencia | 50.944 COP | +1.89% | -0.04% | -1.9% | 13 |
| tendencia | 50.258 COP | +0.52% | -1.38% | -0.8% | 4 |
| paridad_riesgo | 50.854 COP | +1.71% | -0.21% | -2.2% | 13 |
| analista | 50.572 COP | +1.14% | -0.77% | -2.2% | 4 |

- Los modelos distintos del modelo en vivo se simulan en la sombra: no deciden nada, solo se miden con datos reales desde el inicio en vivo.
- Recordatorio del backtest (fase 4): en la prueba 2022–2026 ningún modelo activo superó a la referencia multi-mercado en rentabilidad por unidad de caída.
- Cambios propuestos: ninguno. No se ajustan parámetros por resultados de pocos días.

## Análisis de mercado (analista)

### Contexto general

- Bolsa de EE. UU.: el S&P 500 está por encima de su media de 200 días (+0.4%). Tendencia de fondo alcista.
- Miedo del mercado (VIX): 15.6, nivel de normal.
- Curva de tipos EE. UU.: bono a 10 años 5.06 %, letra a 3 meses 4.32 %, diferencia +0.74 puntos. Pendiente positiva: sin señal de recesión por este lado.
- Dólar global (DXY): +5.2% en 3 meses, sobre su media de 200 días.
- Petróleo WTI: -13.3% en 3 meses, bajo su media de 200 días.
- Peso colombiano: 3,414 COP por dólar, +1.3% en 3 meses. Si el dólar sube frente al peso, los activos en dólares valen más en pesos (y al revés).
- Cripto: Bitcoin -41.4% en 3 meses, bajo su media de 200 días.
- **Lectura del régimen: favorable** (0 señales de riesgo de 3 posibles: tendencia del S&P 500, VIX ≥ 25, curva invertida).

### Ficha de cada mercado

| Activo | Qué es | 1 mes | 3 meses | 12 meses* | vs media 200 | Volatilidad | Desde máx. 1 año | RSI | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| SPY | Acciones EE. UU. (S&P 500) | +1.4% | -3.3% | +6.3% | +0.4% | 22% | -5.2% | 55 | Comprar / mantener |
| QQQ | Tecnologicas EE. UU. (Nasdaq 100) | +3.8% | -8.4% | +4.7% | -1.9% | 33% | -11.0% | 54 | Vigilar |
| EFA | Acciones de paises desarrollados sin EE. UU. | -0.0% | -3.8% | +5.7% | -2.0% | 18% | -7.6% | 52 | Vigilar |
| EEM | Acciones de mercados emergentes | -1.0% | -14.6% | +6.6% | -9.5% | 33% | -19.2% | 46 | Vigilar |
| COLO | Acciones de Colombia (Global X MSCI Colombia, antes GXG) | -0.5% | -8.8% | +17.9% | -2.5% | 25% | -17.3% | 48 | Vigilar |
| VNQ | Inmobiliario cotizado EE. UU. (REIT) | +2.1% | +8.5% | +11.4% | +4.1% | 16% | -1.8% | 63 | Comprar / mantener |
| IEF | Bonos del Tesoro EE. UU. 7-10 anos | -0.6% | +2.6% | -1.7% | -0.7% | 6% | -4.1% | 46 | Evitar |
| TLT | Bonos del Tesoro EE. UU. 20+ anos | -1.4% | +3.2% | -3.7% | -2.3% | 11% | -8.7% | 41 | Evitar |
| TIP | Bonos ligados a la inflacion EE. UU. | -0.8% | +0.9% | -0.5% | -1.5% | 4% | -3.1% | 41 | Evitar |
| GLD | Oro | -3.0% | -15.3% | -19.8% | -16.7% | 26% | -34.6% | 37 | Evitar |
| DBC | Cesta de materias primas (petroleo, metales, agricolas) | -5.9% | -13.1% | +30.2% | -7.9% | 18% | -18.5% | 30 | Vigilar |
| BTC-USD | Bitcoin | -18.2% | -41.4% | -31.4% | -30.0% | 54% | -49.5% | 41 | Evitar |
| ETH-USD | Ethereum | -5.3% | -41.2% | -43.2% | -24.2% | 53% | -53.1% | 47 | Evitar |

\* 12 meses sin contar el último (así se mide el momentum en los estudios académicos).

- Mercados con tendencia y momentum a favor (de más a menos fuerte): VNQ, SPY.
- Mercados en tendencia bajista, que el modelo no compra: IEF, TLT, TIP, GLD, BTC-USD, ETH-USD.
- Cerca de cambiar de señal (a menos de un 2 % de su media de 200 días): SPY (+0.4%), QQQ (-1.9%), IEF (-0.7%), TIP (-1.5%).

### Diversificación

- Los que menos se mueven con la bolsa de EE. UU. en los últimos 6 meses (correlación con SPY): TIP (-0.21), IEF (-0.14), DBC (-0.12). Son los que más ayudan a amortiguar una caída de la bolsa.

### Riesgo de la cartera actual

- Volatilidad prevista: 14.3% anual (objetivo del sistema: 10%).
- En un mes malo (1 de cada 20), la cartera perdería al menos -6.9% (unos 3.517 COP). En los meses peores que ese, la pérdida media es -8.5% (4.341 COP). Calculado con los últimos 5 años reales (VaR y CVaR al 95 %).
- Si se repitiera una crisis pasada con la cartera de hoy (sin que el modelo reaccione):
  - Covid (feb-mar 2020): -22.4%, unos -11.432 COP.
  - Subida de tipos 2022: -23.4%, unos -11.932 COP.
  - Venta de diciembre 2018: -12.1%, unos -6.161 COP.
  - Desplome cripto 2018: -14.9%, unos -7.576 COP.
  El modelo en vivo (comprar y mantener) no reacciona a las caídas: estas cifras son lo que se perdería de verdad.

### Opinión del analista

Contexto favorable según las señales medibles. Aun así, el modelo no sube el riesgo por encima de su objetivo.

Lo que este análisis **no** tiene: noticias, resultados de empresas, decisiones de bancos centrales ni opinión humana. Por eso no hace predicciones de precio: solo describe tendencia, riesgo y contexto con datos de Yahoo Finance.

## 6. Conclusión del director

El modelo en vivo es la propia referencia (comprar y mantener diversificado), porque ningún modelo activo pasó el protocolo. Con 6 sesiones, lo útil es comparar los modelos en la sombra: hasta 60 sesiones, cualquier diferencia es ruido.
