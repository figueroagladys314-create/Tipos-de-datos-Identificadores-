"""
Programa: Cálculo del área de un rectángulo
Descripción: Este programa solicita al usuario las dimensiones de un rectángulo,
calcula su área y determina si el área es considerada grande o pequeña.
"""

# Función para calcular el área de un rectángulo
def calcular_area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.
    :param base: ancho del rectángulo (float)
    :param altura: alto del rectángulo (float)
    :return: área del rectángulo (float)
    """
    area = base * altura
    return area


# Solicitud de datos al usuario (uso de string y float)
nombre_usuario = input("Ingresa tu nombre: ")
base_rectangulo = float(input("Ingresa la base del rectángulo: "))
altura_rectangulo = float(input("Ingresa la altura del rectángulo: "))

# Cálculo del área
area_rectangulo = calcular_area_rectangulo(base_rectangulo, altura_rectangulo)

# Uso de tipo de dato boolean
area_grande = area_rectangulo > 100

# Mostrar resultados
print("\nHola,", nombre_usuario)
print("El área del rectángulo es:", area_rectangulo)

# Condición basada en un valor booleano
if area_grande:
    print("El área del rectángulo es considerada GRANDE.")
else:
    print("El área del rectángulo es considerada PEQUEÑA.")