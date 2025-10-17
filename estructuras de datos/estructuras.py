
import time

# # Basicamente la lista 1 la lista dos serian las mismas
# listas1 = [1,2,3,4,5]
# listas2 = listas1


# print(listas1)
# print(listas2)
# #si se agraga  un elemento en la lista modifcia directamente las dos listas
# listas2.append(6)

# print(listas1)
# print(listas2)

# listas3 = [1,2,3,4,5]
# listas4 = listas3[:]

# print(listas3)
# print(listas4)

# listas3.append([6, 7])

# print('-'*30)
# print(listas3)
# print(listas4)
#-----importante----------------
# listas_slice1 = [1,2,3,4,5,6,7,8,9,0]
# listas_slice2 = listas_slice1[-3:]
# print("-"*30)
# print(listas_slice2)


# diccionario = {
#     "Antonia": 20,
#     "Gabriel":17,
#     "Antonia":25,
#     "juan":32,
#     "Antonia":37,
#     "pedro":10
# }

# print(diccionario)

# #para acceder atravez del diccionario lo hacemos por medio de la llave

# #print(diccionario["Antonia"])

# try:
#     diccionario["Gabriel"] = "otro valor"
#     print(diccionario["Gabriel"])
# except Exception as e:
#     print(" ")

# print(diccionario["Antonia"])

#Conjuntos siguen la matematica de los conjuntos son representadosa con llave {}

# conjunto1={1,2,3,4,5}
# conjunto2={4,5,7,8,2}

# #se pueden unir los conjuntos
# union = conjunto1 | conjunto2
# print(union)
# # se puede hacer una interseccion
# interseccion = conjunto1 & conjunto2
# print(interseccion)
# # se puede hacer la diferencia
# diferencia1 = conjunto1 - conjunto2
# print(diferencia1)
# diferencia2 =  conjunto2- conjunto1
# print(diferencia2)

# conjunto_ex = {[1,2],[2,3]}
# print(conjunto_ex)
# try:
#     conjunto_ex = {[1,2],[2,3]}
#     print(conjunto_ex)
# except TypeError as e:
#     #ayuda a contral el nombre del error
#     print(f"Error {type(e).__name__} : {e}")



# try:
#     conjunto_tuplas = {(1,2),(2,3)}
#     print(conjunto_tuplas)
# except TypeError as e:
#     #ayuda a contral el nombre del error
#     print(f"Error {type(e).__name__} : {e}")

# try:
#     diccionaro_listas = {[1,2]:"valor"}
#     print(conjunto_tuplas)
# except TypeError as e:
#     #ayuda a contral el nombre del error
#     print(f"Error {type(e).__name__} : {e}")


# try:
#     diccionario_tuplas_lista = {(1,[1,2]):"valor"}
#     print(conjunto_tuplas)
# except TypeError as e:
#     #ayuda a contral el nombre del error
#     print(f"Error {type(e).__name__} : {e}")



# numeros = [1,2,3,4,5]
# cuadrados = []
# print(f"Lsitas inicial: {numeros}")
# for num in numeros:
#     cuadrados.append(num**2)
# print(cuadrados)

# # listas por compresion 
# print(f"Cuadrados: {[num ** 2 for num in numeros]}")


# cua = []
# for num in numeros:
#     if num % 2 == 0:
#         cua.append(num*2)
        
# print(f"for : {cua}")

# print(f"El doble de los numero pares  {[num * 2 for num in numeros if num % 2 == 0]}")


# matriz =[[1,2,3],[4,5,6],[7,8,9]]
# matriz aplanada es obtenr todos los valores dentro de una matriz
# matriz aplanada [1,2,3,4,5,6,7,8,9]

#manera cotidiana
# matriz_aplanada = []
# for i in range (len(matriz)):
#     for j in range (len(matriz[i])):
#         matriz_aplanada.append(matriz[i][j])
# print(matriz_aplanada)

# #manera por listas de comprecion

# print(f"matriz aplanada {[i for fila in matriz for i in fila]} ")

lista_grande = list(range(1000000))
conjunto_grande = set(range(1000000))


inicio = time.perf_counter()
999999 in conjunto_grande
fin = time.perf_counter()

print(f"{fin-inicio:.6f}")

inicio = time.perf_counter()
999999 in lista_grande
fin = time.perf_counter()

print(f"{fin-inicio:.6f}")