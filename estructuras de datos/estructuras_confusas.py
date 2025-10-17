"""
ESTRUCTURAS DE DATOS CONFUSAS - Actividad 1
Este código demuestra errores comunes y confusión con estructuras de datos en Python.
Los estudiantes deben identificar los problemas y entender cómo funcionan estas estructuras.
"""

print("=" * 70)
print("ESTRUCTURAS DE DATOS EN PYTHON - Problemas Comunes")
print("=" * 70)
print()

# Problema 1: Confusión con modificación de listas
print("Problema 1: Modificación de Listas")
print("-" * 50)

# Dos listas que parecen iguales
lista1 = [1, 2, 3, 4, 5]
lista2 = lista1  # ¿Copia?

print(f"Lista 1 original: {lista1}")
print(f"Lista 2 original: {lista2}")

# Modificando solo lista2
lista2.append(6)

print(f"Después de lista2.append(6):")
print(f"Lista 1: {lista1}")
print(f"Lista 2: {lista2}")
print()

# Intentando otra forma de "copiar"
lista3 = [1, 2, 3, 4, 5]
lista4 = lista3[:]  # ¿Copia profunda?

# Modificando una lista anidada
lista3.append([10, 20])
lista3[5].append(30)  # Añadimos 30 a la lista anidada

print(f"Lista 3: {lista3}")
print(f"Lista 4: {lista4}")
print()

# Problema 2: Listas vs Tuplas
print("Problema 2: Listas vs Tuplas")
print("-" * 50)

# Una lista y una tupla con los mismos elementos
mi_lista = [1, 2, 3, 4]
mi_tupla = (1, 2, 3, 4)

print(f"mi_lista: {mi_lista}, tipo: {type(mi_lista).__name__}")
print(f"mi_tupla: {mi_tupla}, tipo: {type(mi_tupla).__name__}")

# Operaciones similares
print(f"mi_lista[0]: {mi_lista[0]}")
print(f"mi_tupla[0]: {mi_tupla[0]}")

# Intentando modificar
try:
    mi_lista[0] = 100
    print(f"mi_lista después de modificar: {mi_lista}")
except Exception as e:
    print(f"Error al modificar mi_lista: {e}")

try:
    mi_tupla[0] = 100
    print(f"mi_tupla después de modificar: {mi_tupla}")
except Exception as e:
    print(f"Error al modificar mi_tupla: {type(e).__name__}: {e}")

# ¿Qué pasa con tuplas que contienen listas?
tupla_con_lista = (1, 2, [3, 4])
print(f"tupla_con_lista: {tupla_con_lista}")

try:
    tupla_con_lista[2].append(5)
    print(f"tupla_con_lista después de modificar la lista interna: {tupla_con_lista}")
except Exception as e:
    print(f"Error al modificar lista dentro de tupla: {e}")
print()

# Problema 3: Diccionarios y claves
print("Problema 3: Diccionarios y Claves")
print("-" * 50)

# Creando un diccionario
estudiantes = {
    "Ana": 10,
    "Juan": 9,
    "Pedro": 8,
}

print(f"Diccionario: {estudiantes}")

# Accediendo a valores
try:
    print(f"Nota de Ana: {estudiantes['Ana']}")
    print(f"Nota de Luis: {estudiantes['Luis']}")
except KeyError as e:
    print(f"Error al acceder: KeyError: {e}")

# Diferentes formas de acceder/añadir
print(f"Usando get() - Nota de Ana: {estudiantes.get('Ana')}")
print(f"Usando get() - Nota de Luis: {estudiantes.get('Luis')}")
print(f"Usando get() con valor predeterminado - Nota de Luis: {estudiantes.get('Luis', 0)}")

# Modificando el diccionario
estudiantes['Ana'] = 10.0
estudiantes['Luis'] = 7  # Añade nueva clave-valor

print(f"Diccionario actualizado: {estudiantes}")

# ¿Qué pasa con claves duplicadas?
calificaciones = {
    "Ana": 9,
    "Juan": 10,
    "Ana": 7,  # ¿Qué pasa con la primera "Ana"?
}
print(f"Calificaciones con clave duplicada: {calificaciones}")
print()

# Problema 4: Sets (Conjuntos)
print("Problema 4: Sets (Conjuntos)")
print("-" * 50)

# Creando conjuntos
conjunto1 = {1, 2, 3, 4, 5}
conjunto2 = {4, 5, 6, 7, 8}
print(f"conjunto1: {conjunto1}")
print(f"conjunto2: {conjunto2}")

# ¿Qué pasa si añadimos duplicados?
conjunto1.add(3)  # Elemento ya existe
print(f"conjunto1 después de añadir 3 (duplicado): {conjunto1}")

# Operaciones entre conjuntos
print(f"conjunto1 | conjunto2 (unión): {conjunto1 | conjunto2}")
print(f"conjunto1 & conjunto2 (intersección): {conjunto1 & conjunto2}")
print(f"conjunto1 - conjunto2 (diferencia): {conjunto1 - conjunto2}")

# ¿Puedo tener un conjunto de listas?
try:
    conjunto_problematico = {[1, 2], [3, 4]}
    print(f"conjunto_problematico: {conjunto_problematico}")
except TypeError as e:
    print(f"Error al crear conjunto de listas: {type(e).__name__}: {e}")

# ¿Y un conjunto de tuplas?
conjunto_tuplas = {(1, 2), (3, 4)}
print(f"conjunto_tuplas: {conjunto_tuplas}")
print()

# Problema 5: Mutabilidad y referencias
print("Problema 5: Mutabilidad y Referencias")
print("-" * 50)

# Una lista como clave de diccionario
try:
    diccionario_lista = {[1, 2]: "valor"}
    print(f"diccionario_lista: {diccionario_lista}")
except TypeError as e:
    print(f"Error al usar lista como clave: {type(e).__name__}: {e}")

# Una tupla como clave
diccionario_tupla = {(1, 2): "valor"}
print(f"diccionario_tupla: {diccionario_tupla}")

# ¿Qué pasa con una tupla que contiene una lista?
try:
    diccionario_tupla_lista = {(1, [2, 3]): "valor"}
    print(f"diccionario_tupla_lista: {diccionario_tupla_lista}")
except TypeError as e:
    print(f"Error al usar tupla con lista como clave: {type(e).__name__}: {e}")
print()

# Problema 6: Comprensiones de listas
print("Problema 6: Comprensiones de Listas")
print("-" * 50)

# Generando una lista de cuadrados
numeros = [1, 2, 3, 4, 5]

# Forma tradicional
cuadrados_tradicional = []
for numero in numeros:
    cuadrados_tradicional.append(numero ** 2)
print(f"Cuadrados (tradicional): {cuadrados_tradicional}")

# Con comprensión de lista
cuadrados_comprension = [numero ** 2 for numero in numeros]
print(f"Cuadrados (comprensión): {cuadrados_comprension}")

# ¿Qué pasa con expresiones más complejas?
pares_por_dos = [numero * 2 for numero in numeros if numero % 2 == 0]
print(f"El doble de los números pares: {pares_por_dos}")

# Comprensiones anidadas
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
aplanada = [elemento for fila in matriz for elemento in fila]
print(f"Matriz original: {matriz}")
print(f"Matriz aplanada: {aplanada}")
print(f"¿Es fácil entender cómo funciona esta comprensión?")
print()

# Problema 7: Eficiencia de operaciones
print("Problema 7: Eficiencia de Operaciones")
print("-" * 50)

# Búsquedas en diferentes estructuras
lista_grande = list(range(10000))
conjunto_grande = set(range(10000))

# Buscando el número 9999
import time

# Búsqueda en lista
inicio = time.perf_counter_ns()
9999 in lista_grande
fin = time.perf_counter_ns()
print(f"Tiempo para buscar en lista: {fin - inicio:.6f} segundos")

# Búsqueda en conjunto
inicio = time.perf_counter_ns()
9999 in conjunto_grande
fin = time.perf_counter_ns()
print(f"Tiempo para buscar en conjunto: {fin - inicio:.6f} segundos")
print("¿Por qué hay diferencia en los tiempos?")
print()

# Problema 8: Confusión con diccionarios anidados
print("Problema 8: Diccionarios Anidados")
print("-" * 50)

usuario = {
    "nombre": "Ana García",
    "contacto": {
        "email": "ana@ejemplo.com",
        "telefono": {
            "trabajo": "555-1234",
            "casa": "555-5678"
        }
    },
    "intereses": ["python", "datos", "IA"]
}

print(f"Usuario: {usuario}")

# Accediendo a datos anidados
try:
    print(f"Email: {usuario['contacto']['email']}")
    print(f"Teléfono de casa: {usuario['contacto']['telefono']['casa']}")
    print(f"Primer interés: {usuario['intereses'][0]}")
    print(f"Dirección: {usuario['contacto']['direccion']}")  # ¿Existe esta clave?
except KeyError as e:
    print(f"Error al acceder a datos anidados: {type(e).__name__}: {e}")

# Acceso seguro
print(f"Dirección (acceso seguro): {usuario.get('contacto', {}).get('direccion', 'No disponible')}")
print()

# Problema 9: Paso de estructuras a funciones
print("Problema 9: Paso de Estructuras a Funciones")
print("-" * 50)

def modificar_lista(lista):
    lista.append("modificado")
    return lista

def modificar_numero(numero):
    numero += 10
    return numero

mi_lista_original = [1, 2, 3]
mi_numero_original = 5

# Llamando a las funciones
lista_resultado = modificar_lista(mi_lista_original)
numero_resultado = modificar_numero(mi_numero_original)

print(f"Lista original después de llamar la función: {mi_lista_original}")
print(f"Lista retornada por la función: {lista_resultado}")
print(f"¿Son la misma lista?: {mi_lista_original is lista_resultado}")

print(f"Número original después de llamar la función: {mi_numero_original}")
print(f"Número retornado por la función: {numero_resultado}")
print()

# Problema 10: Estructuras mixtas complejas
print("Problema 10: Estructuras Mixtas Complejas")
print("-" * 50)

# Lista de diccionarios con tuplas y listas anidadas
datos_complejos = [
    {"nombre": "Proyecto A", "etiquetas": ("urgente", "desarrollo"), "tareas": [1, 2]},
    {"nombre": "Proyecto B", "etiquetas": ("normal", "diseño"), "tareas": [3, 4, 5]}
]

print(f"Estructura compleja: {datos_complejos}")

# Intentando modificar partes
datos_complejos[0]["tareas"].append(10)  # Añadir a lista dentro de diccionario
print(f"Después de modificar tareas: {datos_complejos}")

try:
    datos_complejos[0]["etiquetas"].append("nuevo")  # Intentar modificar tupla
except AttributeError as e:
    print(f"Error al modificar tupla: {type(e).__name__}: {e}")

# Creando una copia
import copy
datos_copia_superficial = datos_complejos.copy()
datos_copia_profunda = copy.deepcopy(datos_complejos)

# Modificando la copia superficial
datos_copia_superficial[0]["nombre"] = "Proyecto Modificado"
datos_copia_superficial[0]["tareas"].append(20)

print(f"Original después de modificar copia superficial: {datos_complejos}")
print(f"Copia superficial modificada: {datos_copia_superficial}")
print()

# Modificando la copia profunda
datos_copia_profunda[0]["nombre"] = "Proyecto Completamente Nuevo"
datos_copia_profunda[0]["tareas"].append(30)

print(f"Original después de modificar copia profunda: {datos_complejos}")
print(f"Copia profunda modificada: {datos_copia_profunda}")
print()

print("=" * 70)
print("¿Puedes identificar todos los problemas y conceptos clave?")
print("¿Entiendes cómo funcionan realmente estas estructuras de datos?")
print("=" * 70)
