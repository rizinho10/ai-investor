---
name: market-research
description: Investigar mercados, activos o noticias para AI Investor (simulacion). Usar cuando se pida analizar un mercado, una empresa, un ETF, cripto o el contexto macro antes de decidir algo en el portafolio virtual.
---

# Investigacion de mercados (AI Investor)

Proyecto de investigacion y simulacion. Nada de lo que produzca esta skill es un consejo de inversion ni una orden real.

## Reglas
- No inventes precios, cifras, noticias ni resultados. Si no puedes consultar un dato, dilo.
- Cada dato lleva su fuente y la fecha/hora de consulta.
- Separa siempre tres cosas: **datos** (verificables), **estimaciones** (calculadas por nosotros) y **opiniones o predicciones**.
- Avisa si una fuente es gratuita/no oficial (por ejemplo Yahoo Finance) o esta desactualizada.
- Nunca pidas credenciales ni conectes cuentas de broker o banco.

## Procedimiento
1. Define la pregunta: que activo o mercado, para que horizonte y que decision depende de ella.
2. Comprueba si el activo esta en `ai_investor/config.py` (`UNIVERSO`, `MACRO`). Si no esta, indicalo: anadirlo es un cambio de universo que debe pasar por `backtesting-lab` antes de usarse.
3. Recoge contexto en este orden:
   - Precio y tendencia (media de 200 dias, rentabilidad 1/3/12 meses) con `ai_investor/indicadores.py`.
   - Regimen de mercado: `analista.regimen()` (S&P 500 vs media, VIX, curva de tipos, dolar, petroleo, peso colombiano, Bitcoin).
   - Para empresas: ingresos, margenes, deuda y valoracion, solo de fuentes citables (informes anuales, reguladores, la propia empresa).
   - Riesgo cambiario: el portafolio se mide en COP, asi que cualquier activo en USD lleva el riesgo USD/COP.
4. Cuestiona la hipotesis: busca activamente el argumento contrario y escribelo.

## Datos en este entorno
Yahoo Finance no es accesible desde los contenedores en la nube de Claude. Si hace falta descargar datos, hazlo en GitHub Actions (workflow "Investigacion (backtests)") o en el PC de David, no simules los datos.

## Formato de salida
```
## <Activo o mercado> - <fecha>
Pregunta:
Datos (fuente, fecha):
Estimaciones:
Argumento a favor:
Argumento en contra:
Que falta saber:
Conclusion: sin cambios / estudiar en backtesting-lab / descartar
```
La conclusion nunca es "comprar ya": como mucho propone una hipotesis para probar.
