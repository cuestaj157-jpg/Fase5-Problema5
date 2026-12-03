# PROBLEMA 5: CONTROL DE HORAS TRABAJADAS

# Matriz con las horas trabajadas por cada recurso
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Marta", 7, 8, 8, 7, 8],
    ["Carlos", 10, 9, 8, 9, 8]
]

def calcular_horas_semanales(recurso):
    total = sum(recurso[1:6])
    return total

def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

print("===== INFORME DE HORAS SEMANALES =====")

for recurso in recursos:
    nombre = recurso[0]
    total = calcular_horas_semanales(recurso)
    clasificacion = clasificar_jornada(total)

    print("-----------------------------------")
    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)

print("-----------------------------------")
