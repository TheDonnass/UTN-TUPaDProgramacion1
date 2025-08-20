# Trabajo Práctico - Algoritmos Secuenciales
# Alumno: Lucas Nicolás Rachich

# ----------------------------------------
# 1) Hola Mundo
print("Ejercicio 1:")
print("Hola Mundo!")
print("-" * 40)

# ----------------------------------------
# 2) Saludo con nombre
print("Ejercicio 2:")
nombre = input("Ingrese su nombre: ")
print(f"Hola {nombre}!")
print("-" * 40)

# ----------------------------------------
# 3) Datos personales
print("Ejercicio 3:")
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = input("Ingrese su edad: ")
residencia = input("Ingrese su lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}.")
print("-" * 40)

# ----------------------------------------
# 4) Área y perímetro de un círculo
print("Ejercicio 4:")
import math
radio = float(input("Ingrese el radio del círculo: "))
area = math.pi * (radio ** 2)
perimetro = 2 * math.pi * radio
print(f"El área es {area:.2f} y el perímetro es {perimetro:.2f}")
print("-" * 40)

# ----------------------------------------
# 5) Segundos a horas
print("Ejercicio 5:")
segundos = int(input("Ingrese la cantidad de segundos: "))
horas = segundos / 3600
print(f"{segundos} segundos equivalen a {horas:.2f} horas")
print("-" * 40)

# ----------------------------------------
# 6) Tabla de multiplicar
print("Ejercicio 6:")
numero = int(input("Ingrese un número: "))
print(f"Tabla de multiplicar del {numero}:")
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
print("-" * 40)

# ----------------------------------------
# 7) Operaciones con dos números
print("Ejercicio 7:")
num1 = int(input("Ingrese el primer número (distinto de 0): "))
num2 = int(input("Ingrese el segundo número (distinto de 0): "))
suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2
division = num1 / num2
print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Multiplicación: {multiplicacion}")
print(f"División: {division}")
print("-" * 40)

# ----------------------------------------
# 8) Índice de masa corporal (IMC)
print("Ejercicio 8:")
peso = float(input("Ingrese su peso en kg: "))
altura = float(input("Ingrese su altura en metros: "))
imc = peso / (altura ** 2)
print(f"Su índice de masa corporal es {imc:.2f}")
print("-" * 40)

# ----------------------------------------
# 9) Conversión Celsius a Fahrenheit
print("Ejercicio 9:")
celsius = float(input("Ingrese la temperatura en grados Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C equivalen a {fahrenheit:.2f}°F")
print("-" * 40)

# ----------------------------------------
# 10) Promedio de 3 números
print("Ejercicio 10:")
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
num3 = float(input("Ingrese el tercer número: "))
promedio = (num1 + num2 + num3) / 3
print(f"El promedio de los tres números es: {promedio:.2f}")
print("-" * 40)
