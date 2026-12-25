# INFORME DIARIO — AI INVESTOR — 2026-12-25

> Simulación. Ningún valor de este informe corresponde a dinero real ni es una recomendación de inversión.
> Datos: Yahoo Finance (yfinance), último cierre disponible 2026-12-24. Generado automáticamente.

## 1. Resumen ejecutivo

- Modelo en vivo: `referencia` (versión 0.4.0), desde 2026-12-21 (4 sesiones).
- Valor inicial: 50.000 COP (14.93 USD).
- Valor actual: 51.288 COP (14.97 USD).
- Resultado simulado: 1.288 COP, de los cuales 237 COP se fueron en comisiones hipotéticas.
- Rentabilidad del día: -1.27%. Acumulada en COP: +2.58%. Acumulada en USD: +0.25%.
- Aportes adicionales: 0 COP.
- Tasa USD/COP usada: 3,427 (2026-12-24, Yahoo Finance).

## 2. Distribución del portafolio

| Activo | Valor | % cartera |
|---|---|---|
| SPY (Acciones EE. UU. (S&P 500)) | 3.982 COP | 7.8% |
| QQQ (Tecnologicas EE. UU. (Nasdaq 100)) | 3.952 COP | 7.7% |
| EFA (Acciones de paises desarrollados sin EE. UU.) | 4.015 COP | 7.8% |
| EEM (Acciones de mercados emergentes) | 3.906 COP | 7.6% |
| COLO (Acciones de Colombia (Global X MSCI Colombia, antes GXG)) | 3.984 COP | 7.8% |
| VNQ (Inmobiliario cotizado EE. UU. (REIT)) | 4.042 COP | 7.9% |
| IEF (Bonos del Tesoro EE. UU. 7-10 anos) | 3.936 COP | 7.7% |
| TLT (Bonos del Tesoro EE. UU. 20+ anos) | 3.920 COP | 7.6% |
| TIP (Bonos ligados a la inflacion EE. UU.) | 3.937 COP | 7.7% |
| GLD (Oro) | 3.949 COP | 7.7% |
| DBC (Cesta de materias primas (petroleo, metales, agricolas)) | 3.913 COP | 7.6% |
| BTC-USD (Bitcoin) | 2.672 COP | 5.2% |
| ETH-USD (Ethereum) | 2.624 COP | 5.1% |
| Efectivo | 2.456 COP | 4.8% |

## 3. Movimientos del día

- Ninguna operación. Las señales no cambiaron, así que no había motivo para operar.

## 4. Análisis técnico rápido

| Activo | Cierre | Día | 20 días | RSI14 | Tendencia 50/200 | Vol. 20d |
|---|---|---|---|---|---|---|
| SPY | 740.23 USD | +0.79% | +3.62% | 57.5 | alcista (+0.49%) | 21.2% |
| QQQ | 680.84 USD | +0.53% | +7.59% | 56.9 | bajista (-2.16%) | 29.3% |
| EFA | 100.62 USD | +0.87% | +2.08% | 55.5 | bajista (-1.04%) | 16.8% |
| EEM | 57.11 USD | +0.30% | +2.68% | 47.9 | bajista (-6.18%) | 28.9% |
| COLO | 43.03 USD | +0.16% | +4.54% | 50.8 | alcista (+2.15%) | 25.0% |
| VNQ | 98.04 USD | +1.15% | +3.34% | 68.4 | alcista (+0.71%) | 11.9% |
| IEF | 90.73 USD | -0.02% | -0.75% | 49.3 | bajista (-0.68%) | 5.7% |
| TLT | 79.67 USD | -0.28% | -2.34% | 43.0 | bajista (-1.36%) | 10.9% |
| TIP | 104.12 USD | -0.12% | -0.92% | 42.1 | bajista (-0.91%) | 3.7% |
| GLD | 332.44 USD | +0.34% | +1.52% | 42.5 | bajista (-9.96%) | 25.0% |
| DBC | 28.3 USD | -0.49% | -3.31% | 34.6 | alcista (+1.81%) | 18.7% |
| BTC-USD | 46998.79 USD | +0.00% | -22.16% | 34.8 | bajista (-8.68%) | 79.1% |
| ETH-USD | 1524.11 USD | +0.00% | -9.86% | 42.2 | bajista (-9.57%) | 64.8% |

- Noticias: el sistema no tiene una fuente automática y verificable, así que no las incluye para no inventar nada. El contexto macro medible está en la sección de análisis.
- Calidad de datos: 7 valores erróneos de la tasa USD/COP descartados en el histórico.

## 5. Evaluación del modelo

| Estrategia | Valor | Rent. COP | Rent. USD | Máx. caída | Operaciones |
|---|---|---|---|---|---|
| referencia | 51.288 COP | +2.58% | +0.25% | -1.3% | 13 |
| tendencia | 50.461 COP | +0.92% | -1.36% | -0.4% | 4 |
| paridad_riesgo | 51.209 COP | +2.42% | +0.10% | -1.4% | 13 |
| analista | 51.142 COP | +2.28% | -0.03% | -1.1% | 4 |

- Los modelos distintos del modelo en vivo se simulan en la sombra: no deciden nada, solo se miden con datos reales desde el inicio en vivo.
- Recordatorio del backtest (fase 4): en la prueba 2022–2026 ningún modelo activo superó a la referencia multi-mercado en rentabilidad por unidad de caída.
- Cambios propuestos: ninguno. No se ajustan parámetros por resultados de pocos días.

## Análisis de mercado (analista)

### Contexto general

- Bolsa de EE. UU.: el S&P 500 está por encima de su media de 200 días (+1.0%). Tendencia de fondo alcista.
- Miedo del mercado (VIX): 14.8, nivel de calma.
- Curva de tipos EE. UU.: bono a 10 años 5.03 %, letra a 3 meses 4.33 %, diferencia +0.70 puntos. Pendiente positiva: sin señal de recesión por este lado.
- Dólar global (DXY): +4.8% en 3 meses, sobre su media de 200 días.
- Petróleo WTI: -12.6% en 3 meses, bajo su media de 200 días.
- Peso colombiano: 3,427 COP por dólar, +2.1% en 3 meses. Si el dólar sube frente al peso, los activos en dólares valen más en pesos (y al revés).
- Cripto: Bitcoin -44.1% en 3 meses, bajo su media de 200 días.
- **Lectura del régimen: favorable** (0 señales de riesgo de 3 posibles: tendencia del S&P 500, VIX ≥ 25, curva invertida).

### Ficha de cada mercado

| Activo | Qué es | 1 mes | 3 meses | 12 meses* | vs media 200 | Volatilidad | Desde máx. 1 año | RSI | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| SPY | Acciones EE. UU. (S&P 500) | +3.3% | -3.7% | +5.3% | +1.0% | 22% | -4.7% | 57 | Comprar / mantener |
| QQQ | Tecnologicas EE. UU. (Nasdaq 100) | +6.9% | -8.4% | +2.9% | -0.8% | 34% | -10.2% | 57 | Vigilar |
| EFA | Acciones de paises desarrollados sin EE. UU. | +2.4% | -4.1% | +4.3% | -1.2% | 18% | -7.0% | 56 | Vigilar |
| EEM | Acciones de mercados emergentes | +2.2% | -14.8% | +4.9% | -8.8% | 33% | -18.7% | 48 | Vigilar |
| COLO | Acciones de Colombia (Global X MSCI Colombia, antes GXG) | +6.1% | -10.3% | +13.1% | -1.7% | 25% | -16.7% | 51 | Vigilar |
| VNQ | Inmobiliario cotizado EE. UU. (REIT) | +4.3% | +8.6% | +10.5% | +4.9% | 16% | -1.2% | 68 | Comprar / mantener |
| IEF | Bonos del Tesoro EE. UU. 7-10 anos | -0.3% | +2.2% | -1.4% | -0.4% | 6% | -3.9% | 49 | Evitar |
| TLT | Bonos del Tesoro EE. UU. 20+ anos | -1.4% | +2.1% | -3.2% | -2.1% | 11% | -8.4% | 43 | Evitar |
| TIP | Bonos ligados a la inflacion EE. UU. | -0.6% | +0.5% | -0.6% | -1.5% | 4% | -3.0% | 42 | Evitar |
| GLD | Oro | +2.1% | -15.5% | -21.3% | -14.9% | 27% | -33.0% | 43 | Evitar |
| DBC | Cesta de materias primas (petroleo, metales, agricolas) | -2.5% | -13.2% | +28.2% | -6.3% | 18% | -17.0% | 35 | Vigilar |
| BTC-USD | Bitcoin | -21.3% | -44.1% | -31.6% | -33.0% | 53% | -51.5% | 35 | Evitar |
| ETH-USD | Ethereum | -9.2% | -43.4% | -43.4% | -26.7% | 53% | -54.6% | 42 | Evitar |

\* 12 meses sin contar el último (así se mide el momentum en los estudios académicos).

- Mercados con tendencia y momentum a favor (de más a menos fuerte): VNQ, SPY.
- Mercados en tendencia bajista, que el modelo no compra: IEF, TLT, TIP, GLD, BTC-USD, ETH-USD.
- Cerca de cambiar de señal (a menos de un 2 % de su media de 200 días): SPY (+1.0%), QQQ (-0.8%), EFA (-1.2%), COLO (-1.7%), IEF (-0.4%), TIP (-1.5%).

### Diversificación

- Los que menos se mueven con la bolsa de EE. UU. en los últimos 6 meses (correlación con SPY): TIP (-0.21), IEF (-0.14), DBC (-0.12). Son los que más ayudan a amortiguar una caída de la bolsa.

### Riesgo de la cartera actual

- Volatilidad prevista: 14.2% anual (objetivo del sistema: 10%).
- En un mes malo (1 de cada 20), la cartera perdería al menos -6.8% (unos 3.509 COP). En los meses peores que ese, la pérdida media es -8.4% (4.331 COP). Calculado con los últimos 5 años reales (VaR y CVaR al 95 %).
- Si se repitiera una crisis pasada con la cartera de hoy (sin que el modelo reaccione):
  - Covid (feb-mar 2020): -22.4%, unos -11.478 COP.
  - Subida de tipos 2022: -23.2%, unos -11.902 COP.
  - Venta de diciembre 2018: -12.0%, unos -6.145 COP.
  - Desplome cripto 2018: -14.6%, unos -7.466 COP.
  El modelo en vivo (comprar y mantener) no reacciona a las caídas: estas cifras son lo que se perdería de verdad.

### Opinión del analista

Contexto favorable según las señales medibles. Aun así, el modelo no sube el riesgo por encima de su objetivo.

Lo que este análisis **no** tiene: noticias, resultados de empresas, decisiones de bancos centrales ni opinión humana. Por eso no hace predicciones de precio: solo describe tendencia, riesgo y contexto con datos de Yahoo Finance.

## 6. Conclusión del director

El modelo en vivo es la propia referencia (comprar y mantener diversificado), porque ningún modelo activo pasó el protocolo. Con 4 sesiones, lo útil es comparar los modelos en la sombra: hasta 60 sesiones, cualquier diferencia es ruido.
