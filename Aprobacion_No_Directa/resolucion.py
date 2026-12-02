

#Parte B 
#Ejercicio 2
"""
turno = {
    "dni": "30123456",
    "fecha": "10-12-2026",
    "hora": "09:00"
}
"""

#Parte E

"""

Respecto a los diccionarios en Python: A-B-C-D-F
A. Permiten almacenar información mediante pares clave-valor. 
B. Las claves deben ser únicas.
C. Un diccionario puede contener listas u otros diccionarios como valores
D. Es posible acceder a un elemento utilizando su clave.
E. Dos claves iguales almacenarán dos registros diferentes.
F. Son adecuados para representar entidades como productos, pacientes o alumnos.

Respecto a las listas: A-B-C-E-F
A. Mantienen el orden de inserción.
B. Permiten elementos duplicados.
C. Sus elementos pueden modificarse.
D. Todos los elementos deben ser del mismo tipo.
E. Permiten acceder mediante índices.
F. Son adecuadas para almacenar colecciones ordenadas de elementos.

Respecto a las tuplas: B-C-D-E
A. Son estructuras mutables.
B. Una vez creadas no es posible modificar sus elementos.
C. Pueden almacenar distintos tipos de datos.
D. Son apropiadas para representar información fija.
E. Permiten acceder mediante índices.
F. Siempre ocupan más memoria que las listas.

Respecto a los conjuntos (set): A-B-D-F
A. No permiten elementos duplicados.
B. Son adecuados para eliminar elementos repetidos.
C. Permiten acceder mediante índices.
D. Pueden utilizarse para representar colecciones de elementos únicos.
E. Mantienen necesariamente el orden de inserción.
F. Admiten operaciones como unión e intersección.

Respecto a las matrices en Python: A-B-C-E
A. Generalmente se representan mediante listas anidadas.
B. Son apropiadas para representar información organizada en filas y columnas.
C. Permiten acceder a un elemento indicando fila y columna.
D. Python posee una estructura nativa llamada matrix.
E. Pueden recorrerse utilizando ciclos anidados.
F. Todos sus elementos deben ser obligatoriamente del mismo tipo.

Respecto al manejo de archivos JSON: A-B-C-E
A. Permite conservar la información luego de finalizar la ejecución del programa.
B. Puede almacenar listas y diccionarios.
C. Es ampliamente utilizado para intercambiar información entre aplicaciones.
D. Cada modificación realizada en memoria se guarda automáticamente en el archivo.
E. Si el archivo no existe, el programa debe contemplar esa situación.
F. JSON permite representar información estructurada.

Respecto al manejo de archivos en Python: A-B-C-D-F
A. El modo "r" permite leer un archivo.
B. El modo "w" sobrescribe el contenido existente.
C. El modo "a" agrega información al final del archivo.
D. La instrucción with open(...) facilita el cierre correcto del archivo.
E. Los archivos únicamente pueden almacenar texto plano.
F. La persistencia permite conservar datos entre distintas ejecuciones.

Respecto a la modularización: A-B-D-F
A. Permite dividir un programa en partes con responsabilidades específicas.
B. Facilita el mantenimiento del software.
C. Evita completamente la necesidad de utilizar funciones.
D. Favorece la reutilización del código.
E. Todos los módulos deben ejecutarse directamente.
F. Contribuye a desarrollar programas más organizados.

"""


#Demostracion Practica

# Respecto a los diccionarios en Python:
# A. Permiten almacenar información mediante pares clave-valor. 

diccionario = {"clave" : "valor"}
print(diccionario)

# B. Las claves deben ser únicas.

diccionario["clave"] = "manzana"
print(diccionario)

# C. Un diccionario puede contener listas u otros diccionarios como valores

alumno = {
    "nombre" : "Lucas",
    "notas" : [6, 8]
}

# D. Es posible acceder a un elemento utilizando su clave.

print(alumno["notas"])

# E. Dos claves iguales almacenarán dos registros diferentes.

alumno["nombre"] = "Ramon"
print(alumno)

# F. Son adecuados para representar entidades como productos, pacientes o alumnos.

producto_1 = {
    "nombre" : "teclado",
    "precio" : 70000
}

print(f"\nProducto: {producto_1["nombre"]} \nValor: {producto_1['precio']}")