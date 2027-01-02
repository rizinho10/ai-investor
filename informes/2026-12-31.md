# INFORME DIARIO — AI INVESTOR — 2027-01-02

> Simulación. Ningún valor de este informe corresponde a dinero real ni es una recomendación de inversión.
> Datos: Yahoo Finance (yfinance), último cierre disponible 2026-12-31. Generado automáticamente.

## 1. Resumen ejecutivo

- Modelo en vivo: `referencia` (versión 0.4.0), desde 2026-12-21 (8 sesiones).
- Valor inicial: 50.000 COP (14.93 USD).
- Valor actual: 51.256 COP (14.74 USD).
- Resultado simulado: 1.256 COP, de los cuales 237 COP se fueron en comisiones hipotéticas.
- Rentabilidad del día: +1.18%. Acumulada en COP: +2.51%. Acumulada en USD: -1.27%.
- Aportes adicionales: 0 COP.
- Tasa USD/COP usada: 3,477 (2026-12-31, Yahoo Finance).

## 2. Distribución del portafolio

| Activo | Valor | % cartera |
|---|---|---|
| SPY (Acciones EE. UU. (S&P 500)) | 3.949 COP | 7.7% |
| QQQ (Tecnologicas EE. UU. (Nasdaq 100)) | 3.902 COP | 7.6% |
| EFA (Acciones de paises desarrollados sin EE. UU.) | 4.012 COP | 7.8% |
| EEM (Acciones de mercados emergentes) | 3.916 COP | 7.6% |
| COLO (Acciones de Colombia (Global X MSCI Colombia, antes GXG)) | 3.722 COP | 7.3% |
| VNQ (Inmobiliario cotizado EE. UU. (REIT)) | 3.967 COP | 7.7% |
| IEF (Bonos del Tesoro EE. UU. 7-10 anos) | 3.945 COP | 7.7% |
| TLT (Bonos del Tesoro EE. UU. 20+ anos) | 3.884 COP | 7.6% |
| TIP (Bonos ligados a la inflacion EE. UU.) | 3.970 COP | 7.7% |
| GLD (Oro) | 3.940 COP | 7.7% |
| DBC (Cesta de materias primas (petroleo, metales, agricolas)) | 3.956 COP | 7.7% |
| BTC-USD (Bitcoin) | 2.846 COP | 5.6% |
| ETH-USD (Ethereum) | 2.791 COP | 5.4% |
| Efectivo | 2.456 COP | 4.8% |

## 3. Movimientos del día

- Ninguna operación. Las señales no cambiaron, así que no había motivo para operar.

## 4. Análisis técnico rápido

| Activo | Cierre | Día | 20 días | RSI14 | Tendencia 50/200 | Vol. 20d |
|---|---|---|---|---|---|---|
| SPY | 723.41 USD | -0.85% | -1.77% | 48.2 | bajista (-0.07%) | 20.7% |
| QQQ | 662.52 USD | -1.06% | -0.39% | 49.2 | bajista (-2.91%) | 27.7% |
| EFA | 99.09 USD | -0.42% | -2.12% | 47.8 | bajista (-1.36%) | 15.8% |
| EEM | 56.42 USD | +0.09% | -4.58% | 45.0 | bajista (-6.93%) | 24.2% |
| COLO | 39.61 USD | -0.03% | -7.00% | 30.3 | alcista (+0.56%) | 31.3% |
| VNQ | 94.81 USD | -1.34% | +0.19% | 47.0 | alcista (+1.05%) | 13.4% |
| IEF | 89.62 USD | -1.02% | -0.51% | 34.0 | bajista (-0.54%) | 5.8% |
| TLT | 77.79 USD | -1.74% | -2.12% | 29.4 | bajista (-1.24%) | 10.4% |
| TIP | 103.46 USD | -0.49% | -0.58% | 32.6 | bajista (-0.91%) | 3.5% |
| GLD | 326.88 USD | +1.44% | -2.54% | 40.8 | bajista (-10.46%) | 24.6% |
| DBC | 28.19 USD | +2.47% | -6.66% | 39.5 | alcista (+0.35%) | 19.2% |
| BTC-USD | 49323.19 USD | -1.23% | -16.21% | 42.8 | bajista (-11.81%) | 83.5% |
| ETH-USD | 1597.61 USD | +0.19% | -2.88% | 49.3 | bajista (-12.29%) | 67.4% |

- RSI por debajo de 30 (posible sobreventa): TLT.
- Noticias: el sistema no tiene una fuente automática y verificable, así que no las incluye para no inventar nada. El contexto macro medible está en la sección de análisis.
- Calidad de datos: 7 valores erróneos de la tasa USD/COP descartados en el histórico.

## 5. Evaluación del modelo

| Estrategia | Valor | Rent. COP | Rent. USD | Máx. caída | Operaciones |
|---|---|---|---|---|---|
| referencia | 51.256 COP | +2.51% | -1.27% | -2.5% | 13 |
| tendencia | 50.132 COP | +0.26% | -3.43% | -1.5% | 4 |
| paridad_riesgo | 51.231 COP | +2.46% | -1.32% | -2.4% | 13 |
| analista | 50.405 COP | +0.81% | -2.91% | -3.9% | 4 |

- Los modelos distintos del modelo en vivo se simulan en la sombra: no deciden nada, solo se miden con datos reales desde el inicio en vivo.
- Recordatorio del backtest (fase 4): en la prueba 2022–2026 ningún modelo activo superó a la referencia multi-mercado en rentabilidad por unidad de caída.
- Cambios propuestos: ninguno. No se ajustan parámetros por resultados de pocos días.

## Análisis de mercado (analista)

### Contexto general

- Bolsa de EE. UU.: el S&P 500 está por debajo de su media de 200 días (-1.5%). Tendencia de fondo bajista: prudencia.
- Miedo del mercado (VIX): 17.7, nivel de normal.
- Curva de tipos EE. UU.: bono a 10 años 5.20 %, letra a 3 meses 4.31 %, diferencia +0.89 puntos. Pendiente positiva: sin señal de recesión por este lado.
- Dólar global (DXY): +5.4% en 3 meses, sobre su media de 200 días.
- Petróleo WTI: -11.2% en 3 meses, bajo su media de 200 días.
- Peso colombiano: 3,477 COP por dólar, +5.0% en 3 meses. Si el dólar sube frente al peso, los activos en dólares valen más en pesos (y al revés).
- Cripto: Bitcoin -41.9% en 3 meses, bajo su media de 200 días.
- **Lectura del régimen: mixto** (1 señal de riesgo de 3 posibles: tendencia del S&P 500, VIX ≥ 25, curva invertida).

### Ficha de cada mercado

| Activo | Qué es | 1 mes | 3 meses | 12 meses* | vs media 200 | Volatilidad | Desde máx. 1 año | RSI | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| SPY | Acciones EE. UU. (S&P 500) | -1.8% | -5.0% | +8.4% | -1.5% | 22% | -6.8% | 48 | Vigilar |
| QQQ | Tecnologicas EE. UU. (Nasdaq 100) | -0.9% | -10.6% | +8.5% | -3.7% | 34% | -12.6% | 49 | Vigilar |
| EFA | Acciones de paises desarrollados sin EE. UU. | -1.3% | -3.0% | +6.4% | -2.8% | 18% | -8.4% | 48 | Vigilar |
| EEM | Acciones de mercados emergentes | -5.3% | -14.4% | +10.7% | -9.9% | 33% | -19.7% | 45 | Vigilar |
| COLO | Acciones de Colombia (Global X MSCI Colombia, antes GXG) | -9.0% | -14.6% | +21.6% | -9.6% | 29% | -23.4% | 30 | Vigilar |
| VNQ | Inmobiliario cotizado EE. UU. (REIT) | +0.7% | +7.2% | +9.5% | +1.3% | 16% | -4.5% | 47 | Comprar / mantener |
| IEF | Bonos del Tesoro EE. UU. 7-10 anos | -0.6% | +1.4% | -2.7% | -1.6% | 6% | -5.1% | 34 | Evitar |
| TLT | Bonos del Tesoro EE. UU. 20+ anos | -2.2% | +1.3% | -5.1% | -4.3% | 11% | -10.6% | 29 | Evitar |
| TIP | Bonos ligados a la inflacion EE. UU. | -0.8% | +0.0% | -1.2% | -2.1% | 4% | -3.6% | 33 | Evitar |
| GLD | Oro | -1.1% | -14.6% | -17.1% | -15.7% | 26% | -34.1% | 41 | Evitar |
| DBC | Cesta de materias primas (petroleo, metales, agricolas) | -5.8% | -13.9% | +32.2% | -6.6% | 18% | -17.3% | 39 | Vigilar |
| BTC-USD | Bitcoin | -17.3% | -41.9% | -32.6% | -29.2% | 54% | -49.1% | 43 | Evitar |
| ETH-USD | Ethereum | -3.9% | -41.0% | -44.1% | -22.7% | 54% | -52.4% | 49 | Evitar |

\* 12 meses sin contar el último (así se mide el momentum en los estudios académicos).

- Mercados con tendencia y momentum a favor (de más a menos fuerte): VNQ.
- Mercados en tendencia bajista, que el modelo no compra: IEF, TLT, TIP, GLD, BTC-USD, ETH-USD.
- Cerca de cambiar de señal (a menos de un 2 % de su media de 200 días): SPY (-1.5%), VNQ (+1.3%), IEF (-1.6%).

### Diversificación

- Los que menos se mueven con la bolsa de EE. UU. en los últimos 6 meses (correlación con SPY): TIP (-0.19), DBC (-0.12), IEF (-0.12). Son los que más ayudan a amortiguar una caída de la bolsa.

### Riesgo de la cartera actual

- Volatilidad prevista: 14.4% anual (objetivo del sistema: 10%).
- En un mes malo (1 de cada 20), la cartera perdería al menos -6.9% (unos 3.543 COP). En los meses peores que ese, la pérdida media es -8.5% (4.375 COP). Calculado con los últimos 5 años reales (VaR y CVaR al 95 %).
- Si se repitiera una crisis pasada con la cartera de hoy (sin que el modelo reaccione):
  - Covid (feb-mar 2020): -22.3%, unos -11.425 COP.
  - Subida de tipos 2022: -23.4%, unos -11.985 COP.
  - Venta de diciembre 2018: -12.1%, unos -6.199 COP.
  - Desplome cripto 2018: -15.0%, unos -7.709 COP.
  El modelo en vivo (comprar y mantener) no reacciona a las caídas: estas cifras son lo que se perdería de verdad.

### Opinión del analista

Contexto mixto: hay una señal de riesgo. Se mantiene la disciplina del modelo sin aumentar el riesgo.

Lo que este análisis **no** tiene: noticias, resultados de empresas, decisiones de bancos centrales ni opinión humana. Por eso no hace predicciones de precio: solo describe tendencia, riesgo y contexto con datos de Yahoo Finance.

## 6. Conclusión del director

El modelo en vivo es la propia referencia (comprar y mantener diversificado), porque ningún modelo activo pasó el protocolo. Con 8 sesiones, lo útil es comparar los modelos en la sombra: hasta 60 sesiones, cualquier diferencia es ruido.
