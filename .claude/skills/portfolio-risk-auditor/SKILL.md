---
name: portfolio-risk-auditor
description: Auditar el riesgo del portafolio virtual de AI Investor - exposicion, concentracion, volatilidad, VaR/CVaR, estres y cumplimiento de limites. Usar al revisar la cartera, tras un rebalanceo o cuando haya una caida fuerte.
---

# Auditor de riesgo (AI Investor)

Objetivo del proyecto: perder poco y ganar lo razonable. Esta skill vigila la primera parte.

## Comprobaciones de seguridad (siempre primero)
- Buscar en el repo cualquier conexion a broker, banco o exchange, claves de API financieras u ordenes reales (`grep -ri "api_key\|broker\|order\|binance\|alpaca"`). Debe no haber ninguna. Si aparece, detener y avisar.
- Confirmar `APALANCAMIENTO = False` y `POSICIONES_CORTAS = False` en `ai_investor/config.py`.

## Limites a verificar
| Limite | Valor (config.py) |
|---|---|
| Maximo por activo | `MAX_PESO_POR_ACTIVO` = 30 % |
| Maximo por clase | `MAX_PESO_POR_CLASE` (cripto 10 %, acciones 60 %, inmobiliario 15 %, bonos 60 %, materias primas 30 %) |
| Volatilidad objetivo | `VOLATILIDAD_OBJETIVO` = 10 % anual |
| Historia minima | `HISTORIA_MINIMA` = 252 dias |

## Procedimiento
1. Pesos actuales por activo y por clase (`riesgo.clase_de()`); marcar cualquier exceso.
2. Volatilidad estimada de la cartera (`riesgo.volatilidad_cartera()`), frente al objetivo.
3. VaR y CVaR al 95 % a 21 dias en COP (`riesgo.var_cvar()`): "en un mes malo de cada 20 se perderian unos X pesos".
4. Pruebas de estres con crisis reales (`riesgo.pruebas_estres()`): 2020, 2022, etc.
5. Riesgo de divisa: parte de la cartera expuesta al USD/COP.
6. Correlaciones recientes: avisar si la diversificacion se ha perdido (todo cae junto).

## Salida
Semaforo (verde/amarillo/rojo) por cada limite, cifras en COP, y una lista de acciones posibles en simulacion. Si hay perdidas, se informan tal cual; no se maquillan.
