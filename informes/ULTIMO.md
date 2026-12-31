# INFORME DIARIO — AI INVESTOR — 2026-12-31

> Simulación. Ningún valor de este informe corresponde a dinero real ni es una recomendación de inversión.
> Datos: Yahoo Finance (yfinance), último cierre disponible 2026-12-30. Generado automáticamente.

## 1. Resumen ejecutivo

- Modelo en vivo: `referencia` (versión 0.4.0), desde 2026-12-21 (7 sesiones).
- Valor inicial: 50.000 COP (14.93 USD).
- Valor actual: 50.450 COP (14.73 USD).
- Resultado simulado: 450 COP, de los cuales 237 COP se fueron en comisiones hipotéticas.
- Rentabilidad del día: -0.74%. Acumulada en COP: +0.90%. Acumulada en USD: -1.31%.
- Aportes adicionales: 0 COP.
- Tasa USD/COP usada: 3,424 (2026-12-30, Yahoo Finance).

## 2. Distribución del portafolio

| Activo | Valor | % cartera |
|---|---|---|
| SPY (Acciones EE. UU. (S&P 500)) | 3.922 COP | 7.8% |
| QQQ (Tecnologicas EE. UU. (Nasdaq 100)) | 3.884 COP | 7.7% |
| EFA (Acciones de paises desarrollados sin EE. UU.) | 3.967 COP | 7.9% |
| EEM (Acciones de mercados emergentes) | 3.852 COP | 7.6% |
| COLO (Acciones de Colombia (Global X MSCI Colombia, antes GXG)) | 3.666 COP | 7.3% |
| VNQ (Inmobiliario cotizado EE. UU. (REIT)) | 3.959 COP | 7.8% |
| IEF (Bonos del Tesoro EE. UU. 7-10 anos) | 3.925 COP | 7.8% |
| TLT (Bonos del Tesoro EE. UU. 20+ anos) | 3.892 COP | 7.7% |
| TIP (Bonos ligados a la inflacion EE. UU.) | 3.928 COP | 7.8% |
| GLD (Oro) | 3.825 COP | 7.6% |
| DBC (Cesta de materias primas (petroleo, metales, agricolas)) | 3.801 COP | 7.5% |
| BTC-USD (Bitcoin) | 2.729 COP | 5.4% |
| ETH-USD (Ethereum) | 2.643 COP | 5.2% |
| Efectivo | 2.456 COP | 4.9% |

## 3. Movimientos del día

- Ninguna operación. Las señales no cambiaron, así que no había motivo para operar.

## 4. Análisis técnico rápido

| Activo | Cierre | Día | 20 días | RSI14 | Tendencia 50/200 | Vol. 20d |
|---|---|---|---|---|---|---|
| SPY | 729.61 USD | -0.90% | -0.96% | 51.5 | alcista (+0.09%) | 20.5% |
| QQQ | 669.63 USD | -0.75% | +0.12% | 52.2 | bajista (-2.71%) | 27.5% |
| EFA | 99.51 USD | -0.39% | -0.86% | 49.9 | bajista (-1.27%) | 16.1% |
| EEM | 56.37 USD | -0.63% | -5.39% | 44.7 | bajista (-6.75%) | 24.3% |
| COLO | 39.62 USD | -7.28% | -8.96% | 30.3 | alcista (+0.98%) | 31.9% |
| VNQ | 96.1 USD | -1.38% | +2.02% | 54.1 | alcista (+1.00%) | 12.4% |
| IEF | 90.54 USD | +0.03% | +0.39% | 46.2 | bajista (-0.57%) | 4.5% |
| TLT | 79.17 USD | -0.35% | -0.49% | 38.6 | bajista (-1.25%) | 8.4% |
| TIP | 103.97 USD | -0.07% | -0.34% | 39.9 | bajista (-0.90%) | 3.2% |
| GLD | 322.23 USD | -0.62% | -2.54% | 35.6 | bajista (-10.35%) | 24.6% |
| DBC | 27.51 USD | -1.04% | -8.05% | 28.0 | alcista (+0.70%) | 16.9% |
| BTC-USD | 48033.08 USD | +0.00% | -19.44% | 38.7 | bajista (-11.05%) | 81.7% |
| ETH-USD | 1536.23 USD | +0.00% | -7.55% | 43.8 | bajista (-11.67%) | 65.9% |

- RSI por debajo de 30 (posible sobreventa): DBC.
- Noticias: el sistema no tiene una fuente automática y verificable, así que no las incluye para no inventar nada. El contexto macro medible está en la sección de análisis.
- Calidad de datos: 7 valores erróneos de la tasa USD/COP descartados en el histórico.

## 5. Evaluación del modelo

| Estrategia | Valor | Rent. COP | Rent. USD | Máx. caída | Operaciones |
|---|---|---|---|---|---|
| referencia | 50.450 COP | +0.90% | -1.31% | -2.9% | 13 |
| tendencia | 49.887 COP | -0.23% | -2.41% | -1.5% | 4 |
| paridad_riesgo | 50.591 COP | +1.18% | -1.03% | -2.6% | 13 |
| analista | 49.658 COP | -0.68% | -2.86% | -3.9% | 4 |

- Los modelos distintos del modelo en vivo se simulan en la sombra: no deciden nada, solo se miden con datos reales desde el inicio en vivo.
- Recordatorio del backtest (fase 4): en la prueba 2022–2026 ningún modelo activo superó a la referencia multi-mercado en rentabilidad por unidad de caída.
- Cambios propuestos: ninguno. No se ajustan parámetros por resultados de pocos días.

## Análisis de mercado (analista)

### Contexto general

- Bolsa de EE. UU.: el S&P 500 está por debajo de su media de 200 días (-0.6%). Tendencia de fondo bajista: prudencia.
- Miedo del mercado (VIX): 16.8, nivel de normal.
- Curva de tipos EE. UU.: bono a 10 años 5.06 %, letra a 3 meses 4.30 %, diferencia +0.75 puntos. Pendiente positiva: sin señal de recesión por este lado.
- Dólar global (DXY): +4.8% en 3 meses, sobre su media de 200 días.
- Petróleo WTI: -15.5% en 3 meses, bajo su media de 200 días.
- Peso colombiano: 3,424 COP por dólar, +2.7% en 3 meses. Si el dólar sube frente al peso, los activos en dólares valen más en pesos (y al revés).
- Cripto: Bitcoin -42.5% en 3 meses, bajo su media de 200 días.
- **Lectura del régimen: mixto** (1 señal de riesgo de 3 posibles: tendencia del S&P 500, VIX ≥ 25, curva invertida).

### Ficha de cada mercado

| Activo | Qué es | 1 mes | 3 meses | 12 meses* | vs media 200 | Volatilidad | Desde máx. 1 año | RSI | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| SPY | Acciones EE. UU. (S&P 500) | -0.1% | -4.0% | +7.4% | -0.6% | 22% | -6.0% | 52 | Vigilar |
| QQQ | Tecnologicas EE. UU. (Nasdaq 100) | +1.9% | -9.3% | +6.4% | -2.6% | 33% | -11.7% | 52 | Vigilar |
| EFA | Acciones de paises desarrollados sin EE. UU. | -0.3% | -3.6% | +6.0% | -2.4% | 18% | -8.0% | 50 | Vigilar |
| EEM | Acciones de mercados emergentes | -4.3% | -14.4% | +9.9% | -10.0% | 33% | -19.7% | 45 | Vigilar |
| COLO | Acciones de Colombia (Global X MSCI Colombia, antes GXG) | -7.6% | -16.0% | +17.5% | -9.6% | 29% | -23.3% | 30 | Vigilar |
| VNQ | Inmobiliario cotizado EE. UU. (REIT) | +1.8% | +8.1% | +9.9% | +2.7% | 16% | -3.2% | 54 | Comprar / mantener |
| IEF | Bonos del Tesoro EE. UU. 7-10 anos | -0.5% | +2.8% | -1.9% | -0.6% | 6% | -4.1% | 46 | Evitar |
| TLT | Bonos del Tesoro EE. UU. 20+ anos | -2.1% | +3.5% | -3.8% | -2.7% | 11% | -9.0% | 39 | Evitar |
| TIP | Bonos ligados a la inflacion EE. UU. | -0.9% | +0.8% | -0.6% | -1.6% | 4% | -3.1% | 40 | Evitar |
| GLD | Oro | -3.0% | -15.4% | -16.7% | -17.1% | 26% | -35.0% | 36 | Evitar |
| DBC | Cesta de materias primas (petroleo, metales, agricolas) | -6.3% | -14.9% | +30.6% | -8.9% | 18% | -19.3% | 28 | Vigilar |
| BTC-USD | Bitcoin | -19.3% | -42.5% | -31.7% | -31.2% | 54% | -50.4% | 39 | Evitar |
| ETH-USD | Ethereum | -7.6% | -42.8% | -43.3% | -25.8% | 53% | -54.2% | 44 | Evitar |

\* 12 meses sin contar el último (así se mide el momentum en los estudios académicos).

- Mercados con tendencia y momentum a favor (de más a menos fuerte): VNQ.
- Mercados en tendencia bajista, que el modelo no compra: IEF, TLT, TIP, GLD, BTC-USD, ETH-USD.
- Cerca de cambiar de señal (a menos de un 2 % de su media de 200 días): SPY (-0.6%), IEF (-0.6%), TIP (-1.6%).

### Diversificación

- Los que menos se mueven con la bolsa de EE. UU. en los últimos 6 meses (correlación con SPY): TIP (-0.21), IEF (-0.14), DBC (-0.11). Son los que más ayudan a amortiguar una caída de la bolsa.

### Riesgo de la cartera actual

- Volatilidad prevista: 14.3% anual (objetivo del sistema: 10%).
- En un mes malo (1 de cada 20), la cartera perdería al menos -6.9% (unos 3.468 COP). En los meses peores que ese, la pérdida media es -8.5% (4.267 COP). Calculado con los últimos 5 años reales (VaR y CVaR al 95 %).
- Si se repitiera una crisis pasada con la cartera de hoy (sin que el modelo reaccione):
  - Covid (feb-mar 2020): -22.2%, unos -11.186 COP.
  - Subida de tipos 2022: -23.3%, unos -11.777 COP.
  - Venta de diciembre 2018: -12.0%, unos -6.044 COP.
  - Desplome cripto 2018: -14.7%, unos -7.430 COP.
  El modelo en vivo (comprar y mantener) no reacciona a las caídas: estas cifras son lo que se perdería de verdad.

### Opinión del analista

Contexto mixto: hay una señal de riesgo. Se mantiene la disciplina del modelo sin aumentar el riesgo.

Lo que este análisis **no** tiene: noticias, resultados de empresas, decisiones de bancos centrales ni opinión humana. Por eso no hace predicciones de precio: solo describe tendencia, riesgo y contexto con datos de Yahoo Finance.

## 6. Conclusión del director

El modelo en vivo es la propia referencia (comprar y mantener diversificado), porque ningún modelo activo pasó el protocolo. Con 7 sesiones, lo útil es comparar los modelos en la sombra: hasta 60 sesiones, cualquier diferencia es ruido.
