"""
En Python, *args y **kwargs permiten que una función reciba una cantidad
variable de argumentos. Es decir, la función no sabe de antemano cuántos
datos le vas a pasar.
*args (Arguments)Se usa para pasar una lista de argumentos sin nombre.
Que hace: Empaqueta todos los valores extra en una tupla.
Uso común: Cuando quieres que una función sume números, 
pero no sabes si serán dos o cien.

"""


def sumar(*args):
    return sum(args)


print(sumar(10, 20))        # args es (10, 20)
print(sumar(1, 2, 3, 4, 5))  # args es (1, 2, 3, 4, 5)
# =============================================================================
"""
**kwargs (Keyword Arguments)Se usa para pasar argumentos con nombre
(como variables).
Que hace: Empaqueta los valores en un diccionario.
Uso común: Para configuraciones o diccionarios de datos.

"""


def presentarse(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")


presentarse(nombre="Juan", edad=49)
# kwargs es {"nombre": "Juan", "edad": 49}
