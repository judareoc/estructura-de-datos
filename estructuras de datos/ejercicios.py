

# Ejercicio B1: Filtrado de listas
# Descripción: Escribe una función que filtre los números pares de una lista.

def filtrar_pares(listas):
    return [num for num in listas if num % 2 == 0]

filtrar_pares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(filtrar_pares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))

# Ejercicio B2: Invertir diccionario
# Descripción: Escribe una función que invierta las claves y valores de un diccionario (asumiendo valores únicos).

def invertir_diccionario(diccionario):
    return {valor : clave for clave, valor in diccionario.items()}

print(invertir_diccionario({"a": 1, "b": 2, "c": 3}))


# Ejercicio B3: Elementos comunes en dos listas
# Descripción: Encuentra los elementos comunes entre dos listas, sin duplicados.


def elementos_comunes(lista1,lista2):
    return list(set(lista1) & set(lista2))

print(elementos_comunes([1, 2, 3, 4, 5], [4, 5, 6, 7, 8]))


# Ejercicio B4: Contador de palabras
# Descripción: Escribe una función que cuente la frecuencia de cada palabra en una cadena

def contar_palabras(texto):
    palabra = texto.lower().split()
    contador = {}
    for palabra in palabra:
        contador[palabra] = contador.get(palabra, 0) + 1
    return contador
    
print(contar_palabras("hola mundo hola python"))

# Ejercicio B5: Eliminar duplicados manteniendo orden
# Descripción: Elimina duplicados de una lista manteniendo el orden original.

def eliminar_duplicados(lista):
    return list(dict.fromkeys(lista))

print(eliminar_duplicados([1, 2, 2, 3, 4, 3, 5]))

# Ejercicio I1: Agrupar por atributo
# Descripción: Escribe una función que agrupe objetos por un atributo específico.

estudiantes = [
    {"nombre": "Ana", "ciudad": "Madrid"},
    {"nombre": "Juan", "ciudad": "Barcelona"},
    {"nombre": "Maria", "ciudad": "Madrid"},
    {"nombre": "Pedro", "ciudad": "Valencia"}
]

from collections import defaultdict

def agrupar_por_alt(objetos, atributo):
    resultado = defaultdict(list)
    for obj in objetos:
        resultado[obj[atributo]].append(obj)
    return dict(resultado)

print(agrupar_por_alt(estudiantes,  'ciudad'))

# Ejercicio I2: Fusionar diccionarios anidados
# Descripción: Fusiona dos diccionarios anidados, combinando los valores cuando las claves coincidan

def fucionar_diccionarios(dic1,dic2):
    
    for clave, valor in dic2.items():
        if clave in dic1 and isinstance(dic1[clave], dict) and isinstance(valor, dict):
            fucionar_diccionarios(dic1[clave],valor)
        else:
            dic1[clave] = valor
            
    return dic1

dict1 = {"a": 1, "b": {"x": 10, "y": 20}}
dict2 = {"c": 3, "b": {"y": 30, "z": 40}}
print(fucionar_diccionarios(dict1,dict2))

# Ejercicio I3: Encontrar el par que suma
# Descripción: Dada una lista de números y un valor objetivo, encuentra un par de números que sumen ese valor.


def encontrar_par_suma(lista_num,objetivo):
    vista = set()
    for num in lista_num: 
        comple= objetivo - num
        if comple in vista:
            return(comple,num)
        vista.add(num)
    return None
print('*'*50)
print(encontrar_par_suma([1, 5, 3, 7, 9, 2], 10))

# Ejercicio I4: Matriz como lista de listas
# Descripción: Transponer una matriz representada como lista de listas.

def transponer (matrix):
    return [list(lista) for lista in zip(*matrix)]

print(transponer([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))

#  Ejercicio I5: Contar elementos únicos por categoría
# Descripción: Cuenta elementos únicos por categoría dada una lista de tuplas (categoría, elemento).
datos = [
    ("fruta", "manzana"),
    ("verdura", "zanahoria"),
    ("fruta", "plátano"),
    ("fruta", "manzana"),
    ("verdura", "lechuga")
]

def contar_por_categoria(datos):
    objetos = {}
    for categoria, elementos in datos:
        if categoria not in objetos:
            objetos[categoria]=set()
        objetos[categoria].add(elementos)
            
    return { categoria: len(elementos) for categoria, elementos in objetos.items()}

print(contar_por_categoria(datos))