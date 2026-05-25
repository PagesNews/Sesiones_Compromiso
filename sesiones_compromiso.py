
# Mairon Esteban Baquero Cerquera
# TI: 1029988196
# Grupo: 213022_974
# Curso: Fundamentos de Programación 
# Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 1: Nivel de Compromiso de Sesiones de Clientes

#-------------------------------------------------------------------------------------

# DATOS INICIALES: Matriz con 7 filas
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]
 
sesiones = [
    ["C001", 250, 12],
    ["C002",  45,  5],
    ["C003", 120,  7],
    ["C004",  30,  1],
    ["C005", 200,  9],
    ["C006",  90,  2],
    ["C007", 185, 10],
]


# MÓDULO: Función para clasificar el compromiso de una sesión
# Parámetros: duracion (int), clics (int)
# Retorna: clasificación (str) -> "Alto", "Bajo" o "Medio"

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# FUNCIÓN PRINCIPAL: Genera el informe de compromiso

def generar_informe(sesiones):
    print("=" * 52)
    print("   INFORME DE NIVEL DE COMPROMISO DE SESIONES")
    print("=" * 52)
    print(f"{'ID Cliente':<12} {'Duración (s)':<14} {'Clics':<8} {'Clasificación'}")
    print("-" * 52)

    for sesion in sesiones:
        id_cliente   = sesion[0]
        duracion     = sesion[1]
        clics        = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12} {duracion:<14} {clics:<8} {clasificacion}")

    print("=" * 52)


# LLAMADA AL PROGRAMA PRINCIPAL-
generar_informe(sesiones)
