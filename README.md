# AI Investor

Proyecto personal de investigación financiera con Python: un portafolio virtual de 50.000 COP que se gestiona en simulación y se compara siempre contra la estrategia de comprar y mantener.

Es solo simulación. No se conecta a ningún banco ni broker, no mueve dinero real y sus resultados no son consejos de inversión ni garantías de rentabilidad.

## Fase 1 (actual)

- Descarga de precios históricos de cuatro ETF (SPY, QQQ, GLD, TLT) y de la tasa USD/COP desde Yahoo Finance.
- Conversión de los precios a pesos colombianos.
- Simulador con registro de cada operación (fecha, precio, cantidad, comisión y motivo).
- Dos estrategias: comprar y mantener (referencia) y cruce de medias móviles 50/200.
- Métricas: rentabilidad total y anual, volatilidad, Sharpe, máxima caída y comisiones.
- Separación entre periodo de entrenamiento (hasta 2021) y prueba fuera de muestra (desde 2022).

## Reglas del prototipo

Sin apalancamiento, sin posiciones cortas, máximo 30 % de la cartera en un mismo activo y comisión hipotética del 0,5 % por operación. Las señales de un día se aplican al día siguiente para no usar información futura.

## Cómo ejecutarlo

```
pip install -r requirements.txt
python -m pytest
python ejecutar_backtest.py
```

Los resultados se guardan en la carpeta `resultados`.

## Limitaciones conocidas

- Yahoo Finance es una fuente gratuita y no oficial; puede tener huecos o cambios.
- Se permiten fracciones de participación, algo que no todos los brokers ofrecen.
- El Sharpe usa una tasa libre de riesgo de 0.
- No se modelan impuestos ni el diferencial de compra y venta.

## Fase 2

Simulación en vivo desde el 21 de diciembre de 2026 e informe diario automático con GitHub Actions (carpeta `informes`).

## Fase 3: resultados

Se compararon cuatro candidatos con comprar y mantener siguiendo un protocolo fijado antes de ver los resultados (`investigacion_fase3.py`). Ninguno superó a la referencia en Sharpe, ni en entrenamiento ni en prueba. La regresión logística acertó la dirección del mes siguiente el 53,4 % de las veces, exactamente lo mismo que decir siempre "sube", así que no tiene capacidad predictiva. El modelo en vivo no se cambia.

## Fase 4: multi-mercado, control de riesgo y análisis de analista

Universo de 13 mercados: acciones de EE. UU. (SPY, QQQ), países desarrollados (EFA), emergentes (EEM), Colombia (COLO), inmobiliario (VNQ), bonos del Tesoro (IEF, TLT, TIP), oro (GLD), materias primas (DBC) y cripto (BTC-USD, ETH-USD).

Reglas de riesgo: máximo 30 % por activo, cripto como máximo 10 % en total, acciones 60 %, objetivo de volatilidad del 10 % anual, nunca un activo con menos de un año de historia, sin apalancamiento ni cortos.

Protocolo (`investigacion_fase4.py`, fijado antes de ejecutar): un candidato se acepta solo si, en entrenamiento y en prueba, tiene mejor Calmar (rentabilidad anual / máxima caída) que comprar y mantener todo el universo, y una caída no peor. Se ejecutó una sola vez en GitHub Actions con datos reales (`resultados/investigacion_fase4.log`).

| Modelo | Entrenamiento 2015–2021 | Prueba 2022–2026 |
|---|---|---|
| Referencia (comprar y mantener 13 mercados) | +2.141 %, caída −66,7 %, Calmar 0,84 | +9,9 %, caída −19,2 %, Calmar 0,10 |
| Tendencia (media de 200 días) | +199 %, caída −14,6 %, Calmar 1,16 | +4,1 %, caída −19,1 %, Calmar 0,04 |
| Paridad de riesgo | +131 %, caída −12,8 %, Calmar 0,99 | +0,6 %, caída −19,1 %, Calmar 0,01 |
| Analista (tendencia + momentum + volatilidad) | +119 %, caída −10,9 %, Calmar 1,08 | −12,2 %, caída −26,2 %, Calmar −0,10 |

Cifras en COP. Ninguno se acepta: los tres modelos activos cortan muy bien las caídas en entrenamiento, pero en la prueba no. 2022 golpeó a la vez a acciones, bonos y cripto, y las señales mensuales llegan tarde. El +2.141 % de la referencia en entrenamiento viene casi todo de Bitcoin, que pasó de 5 % a dominar la cartera; su caída del 66,7 % muestra el riesgo de no rebalancear.

Según el protocolo, el modelo en vivo es la referencia multi-mercado, y los tres candidatos se siguen en la sombra en el informe diario.

El informe diario incluye ahora una sección de análisis: régimen de mercado (S&P 500 frente a su media, VIX, curva de tipos, dólar, petróleo, peso colombiano, Bitcoin), ficha de cada mercado con veredicto, diversificación, VaR y CVaR en pesos, y pruebas de estrés con crisis reales.

Para repetir una investigación con datos reales: pestaña Actions → "Investigacion (backtests)" → Run workflow.

## Skills de Claude Code

En `.claude/skills/` hay cinco skills de investigacion y simulacion (ninguna opera con dinero real ni se conecta a brokers):

| Skill | Para que sirve |
|---|---|
| `/market-research` | Investigar mercados, activos y contexto macro con fuentes y fechas |
| `/quantitative-analysis` | Metricas, correlaciones y comprobar si un resultado es ruido |
| `/backtesting-lab` | Probar estrategias con protocolo fijado antes, costes y prueba fuera de muestra |
| `/portfolio-risk-auditor` | Revisar limites, volatilidad, VaR/CVaR, estres y que no haya conexiones reales |
| `/daily-investor-report` | Leer, generar o resumir el informe diario |

Instalacion en Windows: no hace falta instalador. Basta con tener el repositorio actualizado (`git pull`) y abrir Claude Code dentro de la carpeta del proyecto; Claude Code carga solo las skills de `.claude/skills/`. Para verlas, escribe `/` en Claude Code o pregunta "que skills tienes".

Autor: Jose David Rizo Rodriguez
