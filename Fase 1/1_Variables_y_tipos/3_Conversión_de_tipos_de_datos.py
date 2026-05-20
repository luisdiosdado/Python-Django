# Conversión de tipos de datos

# string → int
numero_texto = "25"
numero_entero = int(numero_texto)

# int → float
numero_float = float(numero_entero)

# float → string
numero_string = str(numero_float)

# Mostrar resultados
print("String original:", numero_texto, type(numero_texto))
print("Convertido a int:", numero_entero, type(numero_entero))
print("Convertido a float:", numero_float, type(numero_float))
print("Convertido a string:", numero_string, type(numero_string))