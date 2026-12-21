---
name: quantitative-analysis
description: Analisis cuantitativo de series de precios para AI Investor - rentabilidad, volatilidad, correlaciones, indicadores y significancia estadistica. Usar al calcular o interpretar numeros del portafolio virtual o de un activo.
---

# Analisis cuantitativo (AI Investor)

## Reglas
- Calcula con el codigo del repo o con scripts reproducibles; nunca des cifras "de memoria".
- Todo en COP salvo que se diga lo contrario (`precios_usd * usdcop`).
- Sin informacion futura: una senal calculada con el cierre del dia t solo se aplica en t+1.
- Reporta el tamano de la muestra y el periodo junto a cada cifra.

## Herramientas del repo
- `ai_investor/datos.py`: `preparar_universo()`, `descargar_macro()`, `revisar_calidad()`, `limpiar_tasa()`.
- `ai_investor/indicadores.py`: `rsi()`, `resumen_tecnico()`.
- `ai_investor/metricas.py`: `calcular(curva, operaciones, capital)` -> rentabilidad total y anual, volatilidad, Sharpe, maxima caida, comisiones.
- `ai_investor/riesgo.py`: `volatilidad_cartera()`, `var_cvar()`, `pruebas_estres()`.

## Procedimiento
1. Revisa la calidad de los datos primero (huecos, saltos raros en USD/COP, activos con menos de `HISTORIA_MINIMA` dias).
2. Calcula metricas descriptivas: rentabilidad anualizada, volatilidad, maxima caida, Calmar, Sharpe (tasa libre de riesgo 0, indicalo).
3. Correlaciones: usa rendimientos (no precios) y ventanas moviles; destaca si suben en crisis (2020, 2022).
4. Si una idea parece funcionar, pregunta si es ruido:
   - Compara con una regla trivial (por ejemplo "siempre sube" o comprar y mantener).
   - Con pocos datos, un 53 % de aciertos no significa nada: calcula el intervalo de confianza o un test binomial.
   - Cuenta cuantas variantes se han probado; muchas pruebas sobre los mismos datos inflan los resultados.
5. Escribe la interpretacion en lenguaje claro: que significa para un portafolio de 50.000 COP.

## Salida
Tabla con las metricas, periodo y muestra, seguida de 3-5 lineas de interpretacion y de las limitaciones.
