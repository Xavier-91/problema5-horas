# Matriz con los datos de los cuatro recursos
recursos = [
    ["Carlos", 8, 8, 8, 8, 10],
    ["Andrea", 8, 8, 8, 8, 8],
    ["Daniel", 7, 8, 8, 8, 7],
    ["Laura", 9, 9, 9, 9, 9]
]

# Funcion para calcular las horas y clasificar
def calcular_jornada(recurso):
    total = sum(recurso[1:])

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


# Inicio del recorrido de la matriz
i = 0

print("INFORME DE HORAS SEMANALES")
print("--------------------------")

while i < 4:
    total, clasificacion = calcular_jornada(recursos[i])

    print("Recurso:", recursos[i][0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("--------------------------")

    i = i + 1

print("FIN DEL PROGRAMA")
