
def mostrar_estadisticas(productos):
    
    print("Estadisticas: ")
    
    mostrar_cantidad_productos(productos)
    mostrar_valor_total_inventario(productos)
    mostrar_precio_promedio_productos(productos)
    mostrar_producto_mas_caro(productos)
    mostrar_cantidad_sin_stock(productos)
    mostrar_cantidad_stock_bajo(productos)
    mostrar_porcentaje_stock_bajo(productos)




def mostrar_cantidad_productos(productos):
    
    
    if len(productos) == 0:
        print("No se encontraron productos")
    else:
        cantidad_productos = len(productos)
        print(f"Cantidad total de productos: {cantidad_productos}")
        




def mostrar_valor_total_inventario(productos):

    valor_total_inventario = 0
    
    for articulo in productos:
        
        precio =  productos[articulo]["precio"]
        stock = productos[articulo]["stock"]
        total = precio * stock
        valor_total_inventario += total

    print(f"Valor total del inventario: {valor_total_inventario}")


def mostrar_precio_promedio_productos(productos):
    total_precios = 0
    for articulo in productos:
        
        precio =  productos[articulo]["precio"]
        
        total_precios += precio

    promedio_precios = total_precios / len(productos)
    print(f"Precio promedio de los productos: {promedio_precios}")




def mostrar_producto_mas_caro(productos):

    bandera = 0
    for articulo in productos:
        precio = productos[articulo]["precio"]
        if bandera == 0:
            precio_mayor = precio
            bandera +=1
        else :
            if precio_mayor < precio:
                precio_mayor = precio
                
    for articulo in productos:
        precio =  productos[articulo]["precio"]
        if precio == precio_mayor:
            nombre = productos[articulo]["nombre"]
    print(f"Producto más caro: {nombre}")


def mostrar_cantidad_sin_stock(productos):
    
    cantidad_sin_stock = 0
    for articulo in productos:
        
        stock = productos[articulo]["stock"]
        
        if stock == 0:
            cantidad_sin_stock += 1
    print(f"cantidad de productos sin stock: {cantidad_sin_stock}")
    
def mostrar_cantidad_stock_bajo(productos):
    cantidad_stock_bajo = 0
    for articulo in productos:
        estado = productos[articulo]["estado"]
        if estado == "Stock Minimo":
            cantidad_stock_bajo += 1
    print(f"Cantidad de productos con stock bajo: {cantidad_stock_bajo}")
    
    
def mostrar_porcentaje_stock_bajo(productos):
    cantidad_stock_bajo = 0
    for articulo in productos:
        estado = productos[articulo]["estado"]
        if estado == "Stock Minimo":
            cantidad_stock_bajo += 1
            
    if cantidad_stock_bajo != 0:
        porcentaje_stock_bajo = cantidad_stock_bajo * 100 / len(productos)
        print(f"Porcentaje de productos con stock bajo respecto del total: {porcentaje_stock_bajo}")
    else:
        print("No se encontraron productos con stock bajo")