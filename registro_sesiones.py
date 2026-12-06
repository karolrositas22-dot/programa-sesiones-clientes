# ==============================================
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso
# Estudiante: Andrea Carolina Campos Bravo
# Grupo: 213022_731
# ==============================================

matriz_sesiones = [
    ["Cliente_001", 200, 10],
    ["Cliente_002", 120, 5],
    ["Cliente_003", 45, 12],
    ["Cliente_004", 300, 4],
    ["Cliente_005", 50, 2]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("=" * 50)
print("   INFORME DE COMPROMISO POR CLIENTE")
print("=" * 50)
print(f"{'ID Cliente':<15} | {'Nivel de Compromiso'}")
print("-" * 50)

for sesion in matriz_sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    nivel = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<15} | {nivel}")

print("=" * 50)
print("✅ Proceso finalizado correctamente.")
