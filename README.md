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

## Próximas fases

2. Informe diario automático.
3. Modelos estadísticos y de aprendizaje automático, validados fuera de muestra.
4. Historial de versiones del modelo y comparación entre ellas.

Autor: Jose David Rizo Rodriguez
