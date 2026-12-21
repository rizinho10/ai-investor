"""Configuracion central de AI Investor (fase 1).

Todo es simulacion. Ningun valor de este archivo mueve dinero real.
"""

# Capital virtual inicial, en pesos colombianos
CAPITAL_INICIAL_COP = 50_000

# Activos que se estudian en la fase 1 (ETF que cotizan en dolares)
#   SPY: indice S&P 500 (acciones grandes de EE. UU.)
#   QQQ: Nasdaq 100 (tecnologicas)
#   GLD: oro
#   TLT: bonos del Tesoro de EE. UU. a largo plazo
ACTIVOS = ["SPY", "QQQ", "GLD", "TLT"]

# Ticker de Yahoo Finance para la tasa de cambio (pesos por dolar)
TICKER_USDCOP = "COP=X"

# Periodo de datos historicos
FECHA_INICIO = "2015-01-01"

# Fecha que separa entrenamiento (antes) y prueba fuera de muestra (despues).
# Los parametros solo se eligen mirando datos anteriores a esta fecha.
FECHA_CORTE = "2022-01-01"

# Costes hipoteticos: comision por operacion, en tanto por uno (0.005 = 0,5 %)
COMISION = 0.005

# Limites de riesgo
MAX_PESO_POR_ACTIVO = 0.30   # ningun activo puede pasar del 30 % de la cartera
APALANCAMIENTO = False       # prohibido en el prototipo
POSICIONES_CORTAS = False    # prohibido en el prototipo

# Parametros de la estrategia de medias moviles
MEDIA_CORTA = 50
MEDIA_LARGA = 200

# Carpeta donde se guardan datos y resultados
CARPETA_DATOS = "datos"
CARPETA_RESULTADOS = "resultados"

# Fase 2: simulacion "en vivo" (forward test). Desde esta fecha el sistema
# solo ve cada dia los datos que ya existen; es la prueba que de verdad cuenta.
FECHA_INICIO_VIVO = "2026-12-21"
CARPETA_INFORMES = "informes"

# Minimo de dias en vivo antes de sacar conclusiones sobre el modelo
DIAS_MINIMOS_EVALUACION = 60
VERSION_MODELO = "0.4.0"

import os as _os
FECHA_INICIO_VIVO = _os.environ.get("AI_INICIO_VIVO", FECHA_INICIO_VIVO)  # solo para pruebas

# ---------------------------------------------------------------------------
# Fase 4: universo multi-mercado, control de riesgo e informe de analista
# ---------------------------------------------------------------------------
# ticker de Yahoo Finance -> (descripcion, clase de activo)
UNIVERSO = {
    "SPY": ("Acciones EE. UU. (S&P 500)", "acciones"),
    "QQQ": ("Tecnologicas EE. UU. (Nasdaq 100)", "acciones"),
    "EFA": ("Acciones de paises desarrollados sin EE. UU.", "acciones"),
    "EEM": ("Acciones de mercados emergentes", "acciones"),
    "COLO": ("Acciones de Colombia (Global X MSCI Colombia, antes GXG)", "acciones"),
    "VNQ": ("Inmobiliario cotizado EE. UU. (REIT)", "inmobiliario"),
    "IEF": ("Bonos del Tesoro EE. UU. 7-10 anos", "bonos"),
    "TLT": ("Bonos del Tesoro EE. UU. 20+ anos", "bonos"),
    "TIP": ("Bonos ligados a la inflacion EE. UU.", "bonos"),
    "GLD": ("Oro", "materias_primas"),
    "DBC": ("Cesta de materias primas (petroleo, metales, agricolas)", "materias_primas"),
    "BTC-USD": ("Bitcoin", "cripto"),
    "ETH-USD": ("Ethereum", "cripto"),
}
ACTIVOS_UNIVERSO = list(UNIVERSO)

# Indicadores de contexto para el analisis (no se compran)
MACRO = {
    "^VIX": "Indice de miedo (volatilidad implicita del S&P 500)",
    "^TNX": "Rendimiento del bono de EE. UU. a 10 anos (%)",
    "^IRX": "Rendimiento de la letra de EE. UU. a 3 meses (%)",
    "DX-Y.NYB": "Indice del dolar (DXY)",
    "CL=F": "Petroleo WTI (clave para el peso colombiano)",
}

# Limites de riesgo adicionales
MAX_PESO_POR_CLASE = {"cripto": 0.10, "acciones": 0.60, "inmobiliario": 0.15,
                      "bonos": 0.60, "materias_primas": 0.30}
VOLATILIDAD_OBJETIVO = 0.10   # la cartera apunta a ~10 % de volatilidad anual
HISTORIA_MINIMA = 252         # un activo no se compra con menos de 1 ano de datos

# Resultado del protocolo de la fase 4 (resultados/fase4.json): ningun candidato
# se acepto, asi que el modelo en vivo es la referencia multi-mercado. Los
# candidatos se siguen "en la sombra" (se simulan, no deciden nada).
MODELO_VIVO = "referencia"
MODELOS_SOMBRA = ["tendencia", "paridad_riesgo", "analista"]
