lista = [0, 1, 2, 3, 4,]
print("Lista =" + str(lista[0])) #Output: 0
lista[0] = 1 #Las listas se pueden modificar
print("Lista =" + str(lista[0])) #Output: 1
#--------------------------------------------------
tupla = (0, 1, 2, 3, 4,)
print("Tupla =" + str(tupla[0])) #Output: 0
# tupla[0] = 1 #Las tuplas no se modifican
#--------------------------------------------------
conjunto = {0, 1, 2, 3, 4, 4, 3, 2, 1,  0} #Los conjuntos no tienen elementos repetidos
print("Conjunto =" + str(conjunto)) #Output: {0, 1, 2, 3, 4}
#print("Conjunto =" + str(conjunto[0])) #Output: Error, los conjuntos no tienen indices
#--------------------------------------------------
#Diccionarios: Son colecciones de datos que se almacenan en pares clave-valor. Se pueden modificar y no tienen un orden específico.
diccionario = {
    "nombre": "Juan",
    "apellido": "Perez",
    "edad": 30
}

print("Diccionario =" + str(diccionario["nombre"])) #Output: Juan





