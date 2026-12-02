
def validar_entero_positivo(cadena : str) -> bool:
    """Recibe una cadena(str) y verifica que los datos sea un entero positivo

    Args:
        cadena (str): La cadena(str) a verificar

    Returns:
        bool:
        Devuelve True si es un entero positivo.
        Devuelve False si NO es un entero positivo.
    """
    if cadena != "":
        for i in range(len(cadena)):
            if cadena[i] >= "0" and cadena[i] <= "9":
                entero = True
            else:
                entero = False
                break
    else:
        entero = False
    return entero

def validar_texto(cadena : str):
    return cadena.strip() != ""
"""
def validar_decimal_positivo(cadena : str) -> bool:
    
    decimal = True
    puntos = 0
    
    if cadena != "":
        for i in range(len(cadena)):
            if cadena[i] >= "0" and cadena[i] <= "9":
                decimal = True
            elif cadena[i] == ".":
                decimal = True
                puntos += 1
            else:
                decimal = False
                break
    else:
        decimal = False
        
    if puntos > 1:
        decimal = False
    return decimal
"""
def validar_cero(decimal : float) -> bool:
    
    retorno = True
    if decimal <= 0:
        retorno = False
    
    return retorno


def pedir_cadena(mensaje : str) -> str:
    
    cadena = input(mensaje)
    
    while not validar_texto(cadena):
        print("El campo no puede estar vacio")
        cadena = input(mensaje)

    return cadena


def pedir_entero(mensaje : str) -> int:
    
    entero = input(mensaje)
    
    while not validar_entero_positivo(entero):
        print("Ingrese un entero valido y no negativo")
        entero = input(mensaje)

    return int(entero)

"""
def pedir_decimal(mensaje : str) -> float:
    
    decimal = input(mensaje)
    
    while not validar_decimal_positivo(decimal):
        print("Ingrese un numero decimal valido y mayor a 0")
        decimal = input(mensaje)
        
    
    return float(decimal)
"""