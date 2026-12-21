---
name: backtesting-lab
description: Disenar y ejecutar backtests honestos para AI Investor con protocolo fijado de antemano, costes y prueba fuera de muestra. Usar antes de aceptar cualquier estrategia, cambio de modelo o nuevo activo.
---

# Laboratorio de backtesting (AI Investor)

Un modelo solo pasa al portafolio virtual en vivo si supera un protocolo escrito **antes** de ver los resultados.

## Reglas fijas
- Entrenamiento hasta `FECHA_CORTE` (2022-01-01); prueba fuera de muestra desde ahi. Los parametros solo se eligen con datos de entrenamiento.
- Comision `COMISION` (0,5 %) en cada operacion. Indicar que no se modelan impuestos ni diferencial compra/venta.
- Sin apalancamiento ni cortos; limites de `riesgo.aplicar_limites()` (30 % por activo, cripto 10 %, acciones 60 %...).
- Senales con retraso de un dia.
- La referencia a batir es comprar y mantener el mismo universo (`estrategias_fase4.referencia`).

## Procedimiento
1. **Escribir el protocolo** en un script nuevo `investigacion_faseN.py` (ver `investigacion_fase4.py` como plantilla): hipotesis, candidatos, metrica de aceptacion (fase 4: mejor Calmar que la referencia en entrenamiento *y* prueba, y caida no peor). Hacer commit del protocolo antes de ejecutarlo.
2. **Tests**: anadir pruebas en `tests/` para la logica nueva (sin datos de red) y pasar `python -m pytest`.
3. **Ejecutar una sola vez** con datos reales en GitHub Actions: pestana Actions -> "Investigacion (backtests)" -> Run workflow. Guardar log y JSON en `resultados/`.
4. **Decidir segun el protocolo**, aunque el resultado decepcione. No retocar parametros y repetir sobre los mismos datos: eso es sobreajuste. Si no pasa, el candidato puede seguirse "en la sombra" (`MODELOS_SOMBRA`).
5. **Documentar** en el README la tabla de resultados y la conclusion.

## Sesgos a revisar siempre
Supervivencia (activos que existen hoy), mirada al futuro, sobreajuste por muchas variantes, periodos demasiado cortos, cripto que domina la cartera si no se rebalancea, y un solo regimen de mercado en la prueba.

## Salida
Tabla Modelo | Entrenamiento | Prueba (rentabilidad, caida, Calmar), veredicto "aceptado / no aceptado" segun el protocolo y la razon.
