# INFORME DIARIO — AI INVESTOR — 2026-12-29

> Simulación. Ningún valor de este informe corresponde a dinero real ni es una recomendación de inversión.
> Datos: Yahoo Finance (yfinance), último cierre disponible 2026-12-28. Generado automáticamente.

## 1. Resumen ejecutivo

- Modelo en vivo: `referencia` (versión 0.4.0), desde 2026-12-21 (5 sesiones).
- Valor inicial: 50.000 COP (14.93 USD).
- Valor actual: 50.983 COP (14.99 USD).
- Resultado simulado: 983 COP, de los cuales 237 COP se fueron en comisiones hipotéticas.
- Rentabilidad del día: -0.95%. Acumulada en COP: +1.97%. Acumulada en USD: +0.41%.
- Aportes adicionales: 0 COP.
- Tasa USD/COP usada: 3,401 (2026-12-28, Yahoo Finance).

## 2. Distribución del portafolio

| Activo | Valor | % cartera |
|---|---|---|
| SPY (Acciones EE. UU. (S&P 500)) | 3.944 COP | 7.7% |
| QQQ (Tecnologicas EE. UU. (Nasdaq 100)) | 3.910 COP | 7.7% |
| EFA (Acciones de paises desarrollados sin EE. UU.) | 3.968 COP | 7.8% |
| EEM (Acciones de mercados emergentes) | 3.853 COP | 7.6% |
| COLO (Acciones de Colombia (Global X MSCI Colombia, antes GXG)) | 3.929 COP | 7.7% |
| VNQ (Inmobiliario cotizado EE. UU. (REIT)) | 4.014 COP | 7.9% |
| IEF (Bonos del Tesoro EE. UU. 7-10 anos) | 3.906 COP | 7.7% |
| TLT (Bonos del Tesoro EE. UU. 20+ anos) | 3.890 COP | 7.6% |
| TIP (Bonos ligados a la inflacion EE. UU.) | 3.910 COP | 7.7% |
| GLD (Oro) | 3.879 COP | 7.6% |
| DBC (Cesta de materias primas (petroleo, metales, agricolas)) | 3.852 COP | 7.6% |
| BTC-USD (Bitcoin) | 2.779 COP | 5.5% |
| ETH-USD (Ethereum) | 2.696 COP | 5.3% |
| Efectivo | 2.456 COP | 4.8% |

## 3. Movimientos del día

- Ninguna operación. Las señales no cambiaron, así que no había motivo para operar.

## 4. Análisis técnico rápido

| Activo | Cierre | Día | 20 días | RSI14 | Tendencia 50/200 | Vol. 20d |
|---|---|---|---|---|---|---|
| SPY | 738.58 USD | -0.22% | +1.74% | 56.6 | alcista (+0.35%) | 20.6% |
| QQQ | 678.67 USD | -0.32% | +4.43% | 56.0 | bajista (-2.36%) | 28.1% |
| EFA | 100.21 USD | -0.41% | +0.31% | 53.5 | bajista (-1.11%) | 16.2% |
| EEM | 56.77 USD | -0.60% | -0.92% | 46.5 | bajista (-6.39%) | 27.0% |
| COLO | 42.75 USD | -0.65% | -0.42% | 48.4 | alcista (+1.78%) | 20.0% |
| VNQ | 98.08 USD | +0.04% | +2.76% | 68.6 | alcista (+0.82%) | 11.8% |
| IEF | 90.72 USD | -0.01% | -0.33% | 49.1 | bajista (-0.64%) | 5.5% |
| TLT | 79.67 USD | +0.00% | -1.18% | 43.0 | bajista (-1.32%) | 10.1% |
| TIP | 104.19 USD | +0.07% | -0.70% | 43.6 | bajista (-0.91%) | 3.7% |
| GLD | 329.02 USD | -1.03% | -1.61% | 40.1 | bajista (-10.08%) | 24.1% |
| DBC | 28.07 USD | -0.81% | -5.01% | 32.5 | alcista (+1.47%) | 18.4% |
| BTC-USD | 49236.99 USD | +0.10% | -17.76% | 41.1 | bajista (-9.44%) | 81.7% |
| ETH-USD | 1577.55 USD | +1.13% | -5.03% | 47.0 | bajista (-10.27%) | 65.5% |

- Noticias: el sistema no tiene una fuente automática y verificable, así que no las incluye para no inventar nada. El contexto macro medible está en la sección de análisis.
- Calidad de datos: 7 valores erróneos de la tasa USD/COP descartados en el histórico.

## 5. Evaluación del modelo

| Estrategia | Valor | Rent. COP | Rent. USD | Máx. caída | Operaciones |
|---|---|---|---|---|---|
| referencia | 50.983 COP | +1.97% | +0.41% | -1.9% | 13 |
| tendencia | 50.276 COP | +0.55% | -0.98% | -0.7% | 4 |
| paridad_riesgo | 50.851 COP | +1.70% | +0.15% | -2.1% | 13 |
| analista | 50.630 COP | +1.26% | -0.28% | -2.1% | 4 |

- Los modelos distintos del modelo en vivo se simulan en la sombra: no deciden nada, solo se miden con datos reales desde el inicio en vivo.
- Recordatorio del backtest (fase 4): en la prueba 2022–2026 ningún modelo activo superó a la referencia multi-mercado en rentabilidad por unidad de caída.
- Cambios propuestos: ninguno. No se ajustan parámetros por resultados de pocos días.

## Análisis de mercado (analista)

### Contexto general

- Bolsa de EE. UU.: el S&P 500 está por encima de su media de 200 días (+0.7%). Tendencia de fondo alcista.
- Miedo del mercado (VIX): 15.4, nivel de normal.
- Curva de tipos EE. UU.: bono a 10 años 5.04 %, letra a 3 meses 4.31 %, diferencia +0.73 puntos. Pendiente positiva: sin señal de recesión por este lado.
- Dólar global (DXY): +5.0% en 3 meses, sobre su media de 200 días.
- Petróleo WTI: -9.4% en 3 meses, bajo su media de 200 días.
- Peso colombiano: 3,401 COP por dólar, +3.0% en 3 meses. Si el dólar sube frente al peso, los activos en dólares valen más en pesos (y al revés).
- Cripto: Bitcoin -41.0% en 3 meses, bajo su media de 200 días.
- **Lectura del régimen: favorable** (0 señales de riesgo de 3 posibles: tendencia del S&P 500, VIX ≥ 25, curva invertida).

### Ficha de cada mercado

| Activo | Qué es | 1 mes | 3 meses | 12 meses* | vs media 200 | Volatilidad | Desde máx. 1 año | RSI | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| SPY | Acciones EE. UU. (S&P 500) | +3.4% | -3.2% | +4.6% | +0.7% | 22% | -4.9% | 57 | Comprar / mantener |
| QQQ | Tecnologicas EE. UU. (Nasdaq 100) | +7.2% | -7.7% | +1.9% | -1.2% | 33% | -10.5% | 56 | Vigilar |
| EFA | Acciones de paises desarrollados sin EE. UU. | +1.7% | -4.0% | +4.5% | -1.7% | 18% | -7.3% | 53 | Vigilar |
| EEM | Acciones de mercados emergentes | +2.1% | -14.3% | +4.2% | -9.4% | 33% | -19.2% | 47 | Vigilar |
| COLO | Acciones de Colombia (Global X MSCI Colombia, antes GXG) | +3.9% | -8.6% | +13.0% | -2.4% | 25% | -17.3% | 48 | Vigilar |
| VNQ | Inmobiliario cotizado EE. UU. (REIT) | +3.4% | +9.2% | +10.8% | +4.9% | 16% | -1.2% | 69 | Comprar / mantener |
| IEF | Bonos del Tesoro EE. UU. 7-10 anos | -0.8% | +2.7% | -1.2% | -0.4% | 6% | -3.9% | 49 | Evitar |
| TLT | Bonos del Tesoro EE. UU. 20+ anos | -2.3% | +3.0% | -2.9% | -2.1% | 11% | -8.4% | 43 | Evitar |
| TIP | Bonos ligados a la inflacion EE. UU. | -0.9% | +1.0% | -0.4% | -1.4% | 4% | -2.9% | 44 | Evitar |
| GLD | Oro | +0.5% | -12.9% | -20.5% | -15.6% | 26% | -33.7% | 40 | Evitar |
| DBC | Cesta de materias primas (petroleo, metales, agricolas) | -4.1% | -13.6% | +29.3% | -7.0% | 18% | -17.7% | 33 | Vigilar |
| BTC-USD | Bitcoin | -18.5% | -41.0% | -31.1% | -29.7% | 54% | -49.2% | 41 | Evitar |
| ETH-USD | Ethereum | -6.7% | -41.3% | -42.6% | -24.0% | 53% | -53.0% | 47 | Evitar |

\* 12 meses sin contar el último (así se mide el momentum en los estudios académicos).

- Mercados con tendencia y momentum a favor (de más a menos fuerte): VNQ, SPY.
- Mercados en tendencia bajista, que el modelo no compra: IEF, TLT, TIP, GLD, BTC-USD, ETH-USD.
- Cerca de cambiar de señal (a menos de un 2 % de su media de 200 días): SPY (+0.7%), QQQ (-1.2%), EFA (-1.7%), IEF (-0.4%), TIP (-1.4%).

### Diversificación

- Los que menos se mueven con la bolsa de EE. UU. en los últimos 6 meses (correlación con SPY): TIP (-0.22), IEF (-0.14), DBC (-0.12). Son los que más ayudan a amortiguar una caída de la bolsa.

### Riesgo de la cartera actual

- Volatilidad prevista: 14.3% anual (objetivo del sistema: 10%).
- En un mes malo (1 de cada 20), la cartera perdería al menos -6.9% (unos 3.516 COP). En los meses peores que ese, la pérdida media es -8.5% (4.343 COP). Calculado con los últimos 5 años reales (VaR y CVaR al 95 %).
- Si se repitiera una crisis pasada con la cartera de hoy (sin que el modelo reaccione):
  - Covid (feb-mar 2020): -22.4%, unos -11.435 COP.
  - Subida de tipos 2022: -23.4%, unos -11.927 COP.
  - Venta de diciembre 2018: -12.1%, unos -6.162 COP.
  - Desplome cripto 2018: -14.9%, unos -7.577 COP.
  El modelo en vivo (comprar y mantener) no reacciona a las caídas: estas cifras son lo que se perdería de verdad.

### Opinión del analista

Contexto favorable según las señales medibles. Aun así, el modelo no sube el riesgo por encima de su objetivo.

Lo que este análisis **no** tiene: noticias, resultados de empresas, decisiones de bancos centrales ni opinión humana. Por eso no hace predicciones de precio: solo describe tendencia, riesgo y contexto con datos de Yahoo Finance.

## 6. Conclusión del director

El modelo en vivo es la propia referencia (comprar y mantener diversificado), porque ningún modelo activo pasó el protocolo. Con 5 sesiones, lo útil es comparar los modelos en la sombra: hasta 60 sesiones, cualquier diferencia es ruido.
