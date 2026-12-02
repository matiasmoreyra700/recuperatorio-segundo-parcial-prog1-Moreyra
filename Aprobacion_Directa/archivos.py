import json
from productos import *

def cargar_productos():
    

    with open("Aprobacion_Directa/productos.json", "r", encoding="utf-8") as archivo:
        productos = json.load(archivo)
        
        return productos



def guardar_productos(productos):
    
    with open("Aprobacion_Directa/productos.json", "w", encoding="utf-8") as archivo:
        json.dump(productos, archivo, indent=4)
        


def validar_archivo():
    with open("Aprobacion_Directa/productos.json", "a", encoding="utf-8"):
        pass
    
    with open("Aprobacion_Directa/productos.json", "r+", encoding="utf-8") as archivo:
        producto = archivo.read()
        if producto == "":
            producto = {}
            json.dump(producto, archivo)