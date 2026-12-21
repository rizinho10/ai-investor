---
name: daily-investor-report
description: Generar, revisar o explicar el informe diario del portafolio virtual de AI Investor (informes/ULTIMO.md). Usar cuando se pida el informe del dia, un resumen del rendimiento o cambios en el formato del informe.
---

# Informe diario (AI Investor)

El informe lo genera `informe_diario.py` en GitHub Actions (workflow "Informe diario", lunes a viernes 22:37 UTC, 17:37 en Bogota) y se guarda en `informes/ULTIMO.md` y `informes/operaciones_vivo.csv`.

## Como obtenerlo
- Leer el ultimo informe: `git pull` y abrir `informes/ULTIMO.md`.
- Generarlo a mano: Actions -> "Informe diario" -> Run workflow.
- Probarlo sin guardar nada: el mismo workflow con `inicio_prueba` = una fecha pasada (AAAA-MM-DD).
- En local (PC de David): `python informe_diario.py`. No ejecutarlo en el contenedor de Claude en la nube: Yahoo Finance no responde ahi.

## Estructura del informe
1. Resumen: valor del portafolio en COP, rentabilidad desde 50.000 COP y desde ayer, frente a la referencia.
2. Modelo en vivo (`MODELO_VIVO`) y modelos en la sombra (`MODELOS_SOMBRA`), con sus metricas.
3. Regimen de mercado y ficha de cada mercado con veredicto.
4. Riesgo: pesos, limites, VaR/CVaR, estres (ver `portfolio-risk-auditor`).
5. Operaciones simuladas del dia con motivo y comision.
6. Calidad de datos: tickers que faltaron y fecha del ultimo cierre.
7. Aviso: simulacion, no es consejo de inversion.

## Reglas al resumirlo
- Copiar las cifras del informe, no recalcularlas a ojo.
- Menos de `DIAS_MINIMOS_EVALUACION` (60) dias en vivo: decir que aun no se puede sacar conclusiones.
- Si se pierde dinero, decirlo en la primera linea.
- Si el informe no se genero (fallo de Actions o de datos), decirlo y enlazar el error en vez de inventar un resumen.
