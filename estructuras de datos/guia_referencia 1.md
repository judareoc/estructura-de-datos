# Guía de Referencia: Estructuras de Datos en Python

## Para Estudiantes
Este documento sirve como referencia completa sobre las estructuras de datos en Python. Consúltalo cuando necesites recordar conceptos clave, operaciones, o determinar cuál estructura usar en tus proyectos.

---

## Índice
1. [Listas](#1-listas)
2. [Tuplas](#2-tuplas)
3. [Diccionarios](#3-diccionarios)
4. [Conjuntos](#4-conjuntos)
5. [Elegir la Estructura Correcta](#5-elegir-la-estructura-correcta)
6. [Estructuras Especializadas](#6-estructuras-especializadas)
7. [Consejos de Optimización](#7-consejos-de-optimización)

---

## 1. Listas
Las listas son **colecciones ordenadas y mutables** de elementos que pueden ser de cualquier tipo.

### Características Principales
- **Ordenadas**: Mantienen el orden de inserción
- **Mutables**: Se pueden modificar después de crearse
- **Indexadas**: Acceso a elementos mediante índice (0-based)
- **Permiten duplicados**: El mismo valor puede aparecer múltiples veces

### Creación
```python
# Lista vacía
lista_vacia = []
otra_lista_vacia = list()

# Lista con elementos
numeros = [1, 2, 3, 4, 5]
mixta = [1, "hola", 3.14, True, [1, 2]]

# Por comprensión
cuadrados = [x**2 for x in range(1, 6)]  # [1, 4, 9, 16, 25]
pares = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
```

### Acceso y Modificación
```python
frutas = ["manzana", "banana", "cereza", "durazno"]

# Acceso por índice
primera = frutas[0]       # "manzana"
ultima = frutas[-1]       # "durazno"

# Slicing (rebanado)
dos_primeras = frutas[:2]  # ["manzana", "banana"]
dos_ultimas = frutas[-2:]  # ["cereza", "durazno"]

# Modificación
frutas[0] = "kiwi"         # ["kiwi", "banana", "cereza", "durazno"]
```

### Operaciones Comunes
```python
numeros = [1, 2, 3]

# Añadir elementos
numeros.append(4)         # [1, 2, 3, 4]
numeros.insert(0, 0)      # [0, 1, 2, 3, 4]
numeros.extend([5, 6])    # [0, 1, 2, 3, 4, 5, 6]

# Eliminar elementos
ultimo = numeros.pop()    # 6, numeros = [0, 1, 2, 3, 4, 5]
primero = numeros.pop(0)  # 0, numeros = [1, 2, 3, 4, 5]
numeros.remove(2)         # numeros = [1, 3, 4, 5]
del numeros[0]            # numeros = [3, 4, 5]
numeros.clear()           # numeros = []

# Búsqueda
frutas = ["manzana", "banana", "cereza", "banana"]
indice = frutas.index("banana")    # 1 (primera ocurrencia)
conteo = frutas.count("banana")    # 2 (número de ocurrencias)
existe = "manzana" in frutas       # True

# Ordenamiento
numeros = [3, 1, 4, 2]
numeros.sort()                     # numeros = [1, 2, 3, 4]
numeros.sort(reverse=True)         # numeros = [4, 3, 2, 1]
ordenados = sorted(numeros)        # No modifica la lista original

# Inversión
numeros.reverse()                  # numeros = [1, 2, 3, 4]
```

### Copia vs. Referencia
```python
lista1 = [1, 2, 3]
lista2 = lista1           # Referencia (ambas variables apuntan al mismo objeto)
lista2.append(4)          # Modifica ambas listas: lista1 = lista2 = [1, 2, 3, 4]

# Formas de crear copias reales
copia1 = lista1.copy()    # Método copy()
copia2 = lista1[:]        # Slicing
copia3 = list(lista1)     # Constructor list()

# Para listas con estructuras anidadas (copia profunda)
import copy
anidada = [1, [2, 3]]
copia_superficial = anidada.copy()  # [1, [2, 3]] (comparten la lista interna)
copia_profunda = copy.deepcopy(anidada)  # [1, [2, 3]] (completamente independiente)
```

### Complejidad de Operaciones
| Operación | Tiempo | Explicación |
|-----------|--------|-------------|
| Acceso por índice | O(1) | Acceso directo a la posición de memoria |
| Append | O(1)* | Generalmente constante, ocasionalmente O(n) cuando necesita realocación |
| Insert | O(n) | Requiere mover todos los elementos posteriores |
| Búsqueda (in) | O(n) | Requiere recorrer toda la lista en el peor caso |
| Pop último | O(1) | Eliminar del final es rápido |
| Pop índice | O(n) | Requiere mover todos los elementos posteriores |
| Sort | O(n log n) | Implementa TimSort, un algoritmo híbrido |

### Casos de Uso Ideales
- Cuando el **orden de los elementos es importante**
- Cuando necesitas una colección que **cambiará frecuentemente**
- Para representar **secuencias ordenadas** (historial, pasos, etc.)
- Cuando necesitas **acceso por índice**
- Cuando puedes tener **valores duplicados**

---

## 2. Tuplas
Las tuplas son **colecciones ordenadas e inmutables** de elementos. Son similares a las listas pero no pueden modificarse después de crearse.

### Características Principales
- **Ordenadas**: Mantienen el orden de inserción
- **Inmutables**: No se pueden modificar después de crearse
- **Indexadas**: Acceso a elementos mediante índice (0-based)
- **Permiten duplicados**: El mismo valor puede aparecer múltiples veces
- **Pueden contener cualquier tipo de datos**: Incluso objetos mutables

### Creación
```python
# Tupla vacía
tupla_vacia = ()
otra_tupla_vacia = tuple()

# Tupla con elementos
numeros = (1, 2, 3, 4, 5)
mixta = (1, "hola", 3.14, True, [1, 2])

# Tupla de un solo elemento (¡requiere coma!)
singleton = (1,)  # Sin la coma sería un entero: (1) == 1

# A partir de otros iterables
tupla_lista = tuple([1, 2, 3])
tupla_string = tuple("abc")  # ('a', 'b', 'c')
```

### Acceso
```python
colores = ("rojo", "verde", "azul", "amarillo")

# Acceso por índice
primero = colores[0]      # "rojo"
ultimo = colores[-1]      # "amarillo"

# Slicing (rebanado)
dos_primeros = colores[:2]  # ("rojo", "verde")
dos_ultimos = colores[-2:]  # ("azul", "amarillo")
```

### Inmutabilidad y Excepciones
```python
coordenadas = (10, 20, 30)

# Intentar modificar genera error
try:
    coordenadas[0] = 5    # TypeError: 'tuple' object does not support item assignment
except TypeError as e:
    print(e)

# Caso especial: contenido mutable dentro de tupla
tupla_lista = (1, 2, [3, 4])
tupla_lista[2].append(5)  # Válido: (1, 2, [3, 4, 5])
# La tupla sigue siendo el mismo objeto, solo cambió su contenido mutable
```

### Operaciones Comunes
```python
colores = ("rojo", "verde", "azul", "verde")

# Conteo y búsqueda
indice = colores.index("verde")    # 1 (primera ocurrencia)
conteo = colores.count("verde")    # 2 (número de ocurrencias)
existe = "rojo" in colores         # True

# Concatenación (crea nueva tupla)
mas_colores = colores + ("amarillo", "morado")

# Repetición
repetidos = colores * 2  # ("rojo", "verde", "azul", "verde", "rojo", "verde", "azul", "verde")

# Longitud
longitud = len(colores)   # 4
```

### Desempaquetado
```python
# Asignación múltiple
punto = (10, 20, 30)
x, y, z = punto           # x=10, y=20, z=30

# Con asterisco para capturar múltiples elementos
primero, *resto = punto   # primero=10, resto=[20, 30]
*inicio, ultimo = punto   # inicio=[10, 20], ultimo=30

# Intercambio de variables (no requiere variable temporal)
a, b = 1, 2
a, b = b, a               # a=2, b=1
```

### Complejidad de Operaciones
| Operación | Tiempo | Explicación |
|-----------|--------|-------------|
| Acceso por índice | O(1) | Acceso directo a la posición de memoria |
| Búsqueda (in) | O(n) | Requiere recorrer toda la tupla en el peor caso |
| Concatenación | O(n+m) | Debe crear una nueva tupla con todos los elementos |

### Casos de Uso Ideales
- Para representar **colecciones que no deben cambiar** (constantes)
- **Claves de diccionarios** (las listas no pueden ser claves)
- **Retorno múltiple** de funciones
- **Datos heterogéneos** relacionados (como registros/filas de una base de datos)
- Cuando quieres **garantizar que los datos no cambien accidentalmente**
- Ligeramente **más eficientes que las listas** en términos de rendimiento y memoria

---

## 3. Diccionarios
Los diccionarios son **colecciones de pares clave-valor**, donde cada clave debe ser única. Permiten acceso rápido a valores mediante claves en lugar de índices.

### Características Principales
- **No ordenados** (aunque desde Python 3.7 mantienen orden de inserción)
- **Mutables**: Se pueden modificar después de crearse
- **Claves únicas**: No puede haber claves duplicadas
- **Claves inmutables**: Solo objetos hashables pueden ser claves (strings, números, tuplas...)
- **Valores de cualquier tipo**: Sin restricciones para los valores

### Creación
```python
# Diccionario vacío
dict_vacio = {}
otro_dict_vacio = dict()

# Diccionario con elementos
estudiante = {
    "nombre": "Ana García",
    "edad": 20,
    "cursos": ["Python", "Bases de Datos", "Estadística"]
}

# Usando constructor dict()
contacto = dict(nombre="Juan", telefono="555-1234", email="juan@ejemplo.com")

# A partir de lista de tuplas
items = [("a", 1), ("b", 2)]
dict_items = dict(items)  # {"a": 1, "b": 2}

# Por comprensión
cuadrados = {x: x**2 for x in range(5)}  # {0:0, 1:1, 2:4, 3:9, 4:16}
```

### Acceso y Modificación
```python
estudiante = {
    "nombre": "Ana García",
    "edad": 20,
    "cursos": ["Python", "Bases de Datos"]
}

# Acceso por clave
nombre = estudiante["nombre"]    # "Ana García"

# Error si la clave no existe
try:
    telefono = estudiante["telefono"]  # KeyError
except KeyError:
    telefono = "No disponible"

# Método get() - más seguro, con valor predeterminado
telefono = estudiante.get("telefono")          # None
telefono = estudiante.get("telefono", "N/A")   # "N/A"

# Modificación y adición
estudiante["edad"] = 21          # Actualiza valor existente
estudiante["telefono"] = "555-1234"  # Añade nuevo par clave-valor
```

### Operaciones Comunes
```python
# Obtener todas las claves, valores o pares
claves = estudiante.keys()       # dict_keys(['nombre', 'edad', 'cursos', 'telefono'])
valores = estudiante.values()    # dict_values(['Ana García', 21, ['Python', 'Bases de Datos'], '555-1234'])
items = estudiante.items()       # dict_items([('nombre', 'Ana García'), ('edad', 21), ...])

# Verificar existencia de clave
tiene_nombre = "nombre" in estudiante      # True
tiene_direccion = "direccion" in estudiante  # False

# Eliminar elementos
del estudiante["telefono"]       # Elimina por clave
edad = estudiante.pop("edad")    # Elimina y devuelve el valor
ultimo = estudiante.popitem()    # Elimina y devuelve el último par (Python 3.7+)
estudiante.clear()               # Vacía el diccionario

# Combinar diccionarios
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
dict1.update(dict2)              # dict1 = {"a": 1, "b": 3, "c": 4}

# En Python 3.9+
dict3 = dict1 | dict2            # Unión de diccionarios (crea uno nuevo)
```

### Diccionarios Anidados
```python
usuario = {
    "nombre": "Carlos",
    "contacto": {
        "email": "carlos@ejemplo.com",
        "telefono": {
            "casa": "555-1234",
            "trabajo": "555-5678"
        }
    }
}

# Acceso a valores anidados
email = usuario["contacto"]["email"]  # "carlos@ejemplo.com"
tel_casa = usuario["contacto"]["telefono"]["casa"]  # "555-1234"

# Acceso seguro a valores anidados
direccion = usuario.get("contacto", {}).get("direccion", "No disponible")
```

### Complejidad de Operaciones
| Operación | Tiempo | Explicación |
|-----------|--------|-------------|
| Acceso por clave | O(1) promedio | Usa tabla hash para acceso directo |
| Inserción | O(1) promedio | Ocasionalmente O(n) si necesita rehash |
| Eliminación | O(1) promedio | Acceso directo por clave |
| Búsqueda (in) | O(1) promedio | Verifica existencia de clave |
| Iteración | O(n) | Debe recorrer todos los elementos |

### Casos de Uso Ideales
- Cuando necesitas **acceso rápido por clave** (no por posición)
- Para **mapear** un valor con un identificador
- **Contar frecuencias** (palabras, resultados, etc.)
- Representar **objetos con atributos** (JSON-like)
- **Caché** de resultados (memoización)
- **Tablas de búsqueda** para evitar condicionales complejos
- **Configuración** y parámetros

---

## 4. Conjuntos
Los conjuntos (sets) son **colecciones no ordenadas de elementos únicos**. Implementan las operaciones matemáticas de teoría de conjuntos.

### Características Principales
- **No ordenados**: No mantienen un orden específico
- **Elementos únicos**: No permiten duplicados
- **Mutables**: Se pueden modificar después de crearse (excepto frozenset)
- **Solo elementos hashables**: Los elementos deben ser inmutables
- **Implementan operaciones matemáticas**: Unión, intersección, diferencia, etc.

### Creación
```python
# Conjunto vacío (no se puede usar {}, eso crea un diccionario)
conjunto_vacio = set()

# Conjunto con elementos
colores = {"rojo", "verde", "azul"}

# Eliminación automática de duplicados
numeros = {1, 2, 3, 2, 1, 4}     # {1, 2, 3, 4}

# A partir de otros iterables
conjunto_lista = set([1, 2, 3, 2])  # {1, 2, 3}
conjunto_string = set("mississippi")  # {'m', 'i', 's', 'p'}

# Por comprensión
pares = {x for x in range(10) if x % 2 == 0}  # {0, 2, 4, 6, 8}
```

### Operaciones Básicas
```python
colores = {"rojo", "verde", "azul"}

# Añadir elementos
colores.add("amarillo")      # {"rojo", "verde", "azul", "amarillo"}
colores.add("rojo")          # No cambia (ya existe)

# Eliminar elementos
colores.remove("verde")      # Error si no existe
colores.discard("verde")     # No error si no existe
elemento = colores.pop()     # Elimina y devuelve un elemento arbitrario
colores.clear()              # Vacía el conjunto

# Verificación
existe = "rojo" in colores   # True/False
tamano = len(colores)        # Número de elementos
```

### Operaciones de Conjuntos
```python
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

# Unión (elementos en A, B o ambos)
union1 = A | B               # {1, 2, 3, 4, 5, 6, 7, 8}
union2 = A.union(B)          # Mismo resultado

# Intersección (elementos en ambos A y B)
inter1 = A & B               # {4, 5}
inter2 = A.intersection(B)   # Mismo resultado

# Diferencia (elementos en A pero no en B)
diff1 = A - B                # {1, 2, 3}
diff2 = A.difference(B)      # Mismo resultado

# Diferencia simétrica (elementos en A o B pero no en ambos)
sym_diff1 = A ^ B            # {1, 2, 3, 6, 7, 8}
sym_diff2 = A.symmetric_difference(B)  # Mismo resultado
```

### Relaciones de Conjuntos
```python
A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
C = {6, 7}

# Subconjunto (todos los elementos de A están en B)
es_subconjunto = A <= B      # True
es_subconjunto = A.issubset(B)  # True

# Subconjunto propio (A ⊂ B: todos en B y A ≠ B)
es_propio = A < B            # True

# Superconjunto (todos los elementos de B están en A)
es_superconjunto = B >= A    # True
es_superconjunto = B.issuperset(A)  # True

# Conjuntos disjuntos (sin elementos comunes)
son_disjuntos = A.isdisjoint(C)  # True
```

### Conjuntos Inmutables (frozenset)
```python
# Crear frozenset
fs = frozenset([1, 2, 3])

# No permite modificaciones
try:
    fs.add(4)                # AttributeError
except AttributeError:
    print("No se puede modificar")

# Se puede usar como clave de diccionario
dict_conj = {fs: "conjunto inmutable"}
```

### Complejidad de Operaciones
| Operación | Tiempo | Explicación |
|-----------|--------|-------------|
| Añadir (add) | O(1) promedio | Usa tabla hash |
| Eliminar (remove/discard) | O(1) promedio | Acceso directo por hash |
| Verificación (in) | O(1) promedio | Muy eficiente |
| Unión/Intersección | O(min(len(s), len(t))) | Optimizado para conjuntos |

### Casos de Uso Ideales
- **Eliminar duplicados** de una secuencia
- **Verificar pertenencia** eficientemente en grandes colecciones
- **Operaciones matemáticas** de conjuntos (unión, intersección, etc.)
- **Filtrar elementos únicos**
- **Encontrar similitudes/diferencias** entre colecciones
- Cuando el **orden no importa** pero la **unicidad sí**

---

## 5. Elegir la Estructura Correcta
Guía para seleccionar la estructura de datos más adecuada según tus necesidades.

### Diagrama de Decisión
```
¿Necesitas almacenar pares clave-valor?
├── SÍ → DICCIONARIO
│
└── NO → ¿Es importante mantener un orden específico?
        ├── SÍ → ¿Los datos cambiarán después de crearse?
        │       ├── SÍ → LISTA
        │       └── NO → TUPLA
        │
        └── NO → ¿Necesitas elementos únicos?
                ├── SÍ → CONJUNTO
                └── NO → LISTA
```

### Tabla Comparativa
| Característica | Lista | Tupla | Diccionario | Conjunto |
|----------------|-------|-------|-------------|----------|
| Ordenado | ✅ | ✅ | ✅* | ❌ |
| Mutable | ✅ | ❌ | ✅ | ✅ |
| Indexado | ✅ | ✅ | ❌ | ❌ |
| Duplicados | ✅ | ✅ | ❌ (claves) | ❌ |
| Búsqueda | O(n) | O(n) | O(1) | O(1) |
| Uso como clave | ❌ | ✅** | ❌ | ❌ |

* Desde Python 3.7 los diccionarios mantienen el orden de inserción
** Solo si no contiene elementos mutables

### Reglas de Oro
1. Si necesitas **acceso por nombre/clave** → Diccionario
2. Si necesitas **elementos únicos** → Conjunto
3. Si los datos **no cambiarán** → Tupla
4. Si necesitas **mantener orden** → Lista o Tupla
5. Si harás **muchas búsquedas** → Conjunto o Diccionario
6. Si usarás como **clave de diccionario** → Tupla (sin elementos mutables)
7. Si necesitas **operaciones matemáticas de conjuntos** → Conjunto

---

## 6. Estructuras Especializadas
Python ofrece estructuras adicionales para casos de uso específicos (módulo collections).

### defaultdict
Diccionario que proporciona un valor por defecto para claves inexistentes.

```python
from collections import defaultdict

# Contador de frecuencias
contador = defaultdict(int)  # Valor por defecto: 0
for palabra in ["a", "b", "a", "c", "b", "a"]:
    contador[palabra] += 1   # No genera KeyError
print(contador)  # defaultdict(<class 'int'>, {'a': 3, 'b': 2, 'c': 1})

# Agrupación
grupos = defaultdict(list)   # Valor por defecto: []
for persona in personas:
    grupos[persona.ciudad].append(persona)
```

### Counter
Diccionario especializado para conteo de elementos.

```python
from collections import Counter

# Contar elementos
conteo = Counter(["a", "b", "a", "c", "b", "a"])
print(conteo)  # Counter({'a': 3, 'b': 2, 'c': 1})

# Operaciones útiles
print(conteo.most_common(2))  # [('a', 3), ('b', 2)]
print(conteo["d"])            # 0 (no genera KeyError)

# Operaciones matemáticas
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2)
print(c1 + c2)               # Counter({'a': 4, 'b': 3})
print(c1 - c2)               # Counter({'a': 2})
```

### OrderedDict
Diccionario que garantiza orden de inserción (menos útil desde Python 3.7).

```python
from collections import OrderedDict

# Diccionario ordenado
od = OrderedDict([("z", 1), ("a", 2), ("b", 3)])
print(od)  # OrderedDict([('z', 1), ('a', 2), ('b', 3)])

# Mover al final
od.move_to_end("z")
print(od)  # OrderedDict([('a', 2), ('b', 3), ('z', 1)])
```

### deque
Lista doblemente terminada, optimizada para inserción/eliminación en ambos extremos.

```python
from collections import deque

# Crear deque
cola = deque([1, 2, 3])

# Operaciones eficientes en ambos extremos
cola.append(4)        # [1, 2, 3, 4]
cola.appendleft(0)    # [0, 1, 2, 3, 4]
cola.pop()            # 4, cola = [0, 1, 2, 3]
cola.popleft()        # 0, cola = [1, 2, 3]

# Rotación
cola.rotate(1)        # [3, 1, 2]
```

### namedtuple
Tuplas con campos nombrados, más legibles que las tuplas normales.

```python
from collections import namedtuple

# Definir nuevo tipo
Punto = namedtuple("Punto", ["x", "y", "z"])

# Crear instancias
p1 = Punto(1, 2, 3)
p2 = Punto(x=4, y=5, z=6)

# Acceso por nombre o índice
print(p1.x)           # 1
print(p1[0])          # 1

# Inmutable como tuplas normales
try:
    p1.x = 10         # AttributeError
except AttributeError:
    print("No se puede modificar")
```

---

## 7. Consejos de Optimización

### Para Listas
- Usa `append()` en lugar de `+= [elemento]` para añadir elementos
- Usa comprensión de listas en lugar de bucles cuando sea posible
- Si necesitas buscar elementos frecuentemente, considera usar un conjunto o diccionario
- Usa `collections.deque` para añadir/eliminar en ambos extremos
- Considera `array.array` para grandes cantidades de datos numéricos del mismo tipo

### Para Diccionarios
- Inicializa con valores conocidos en lugar de añadirlos uno a uno
- Usa `dict.get()` para evitar excepciones KeyError
- Usa `defaultdict` para valores por defecto
- Usa `update()` para añadir múltiples elementos
- Para acceso seguro a diccionarios anidados: `d.get('a', {}).get('b', {})`

### Para Conjuntos
- Usa conjuntos para eliminar duplicados de una lista: `list(set(lista))`
- Aprovecha las operaciones matemáticas (`|`, `&`, `-`, `^`)
- Para conjuntos inmutables usa `frozenset`

### Rendimiento General
- Evita copias innecesarias de grandes estructuras
- Usa vistas de diccionario (`.items()`, `.keys()`, `.values()`) en lugar de convertir a listas
- Prefiere compresión de listas/diccionarios/conjuntos sobre bucles para creación
- Usa `sorted()` con el parámetro `key` para ordenamientos complejos
- Para estructuras muy grandes, considera módulos como `numpy` o `pandas`

### Antipatrones
1. ❌ Buscar en listas grandes frecuentemente
2. ❌ Concatenar strings con `+` en bucles (usa `join()`)
3. ❌ Añadir elementos uno por uno a un diccionario (usa diccionarios por comprensión)
4. ❌ Eliminar elementos mientras iteras (usa comprensión o `filter()`)
5. ❌ Ignorar las copias poco profundas vs. profundas

---

## Referencias Adicionales
- [Documentación oficial de Python - Estructuras de datos](https://docs.python.org/es/3/tutorial/datastructures.html)
- [Complejidad temporal de operaciones en Python](https://wiki.python.org/moin/TimeComplexity)
- [Colecciones en Python](https://docs.python.org/es/3/library/collections.html)
- [PEP 3106 - Reviving dictionary.iteritems()](https://peps.python.org/pep-3106/)

---

*Este documento fue preparado como parte del material didáctico para el curso de Programación Orientada a Objetos.*
