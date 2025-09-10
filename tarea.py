#Autor: Wilman Porto Carcamo


#ejercicio 18
def numero():
  num_inicial = int(input("Introduce un número entero: "))

  suma_total = 0


  for i in range(1, 101):
    suma_total += (num_inicial + i)


  print("La suma de los 100 números siguientes a", num_inicial, "es:", suma_total)

#ejercicio 19

def tasa_interes():
  tasa_de_cambio =4.6

  euros = float(input("Introduce la cantidad en euros: "))

  dolares = euros * tasa_de_cambio

  print(f"{euros} euros equivalen a {dolares:.2f} dólares.")

#ejercicio 20
def area():
  altura = float(input("Introduce la altura del rectángulo: "))
  anchura = float(input("Introduce la anchura del rectángulo: "))


  area = altura * anchura

  print("El área del rectángulo es:", area)

#ejercicio 21
def mayor_menor():
  num1 = int(input("Introduce el primer número entero: "))
  num2 = int(input("Introduce el segundo número entero: "))

  if num1 > num2:
    print("El número mayor es:", num1)
    print("El número menor es:", num2)
  elif num2 > num1:
    print("El número mayor es:", num2)
    print("El número menor es:", num1)
  else:
    print("Ambos números son iguales.")
    
#ejercicio 22
def impar():
  num_limite = int(input("Introduce un número entero: "))

  print("Los números impares menores que", num_limite, "son:")

  for i in range(1, num_limite):
    
    if i % 2 != 0:
        print(i)
        
 #ejercicio 23
def mcd_euclides(a, b):
    while b:
        a, b = b, a % b
    return a  # Devolver el resultado del MCD

# Solicitar los valores fuera de la función
a = int(input("Introduce el primer número para calcular el MCD: "))
b = int(input("Introduce el segundo número para calcular el MCD: "))

# Llamar a la función y mostrar el resultado
resultado = mcd_euclides(a, b)
print(f"El Máximo Común Divisor de {a} y {b} es: {resultado}")

#ejercicio 24
def ecuacion():
   import cmath  

   a = float(input("Introduce el coeficiente 'a': "))
   b = float(input("Introduce el coeficiente 'b': "))
   c = float(input("Introduce el coeficiente 'c': "))

   discriminante = (b**2) - (4 * a * c)

   if a == 0:
    print("No es una ecuación de segundo grado.")
   elif discriminante > 0:
    sol1 = (-b - cmath.sqrt(discriminante)) / (2 * a)
    sol2 = (-b + cmath.sqrt(discriminante)) / (2 * a)
    print("La ecuación tiene dos soluciones reales:")
    print("Solución 1:", sol1.real)
    print("Solución 2:", sol2.real)
   elif discriminante == 0:
    sol_unica = -b / (2 * a)
    print("La ecuación tiene una única solución real:")
    print("Solución única:", sol_unica)
   else:
    sol1_compleja = (-b - cmath.sqrt(discriminante)) / (2 * a)
    sol2_compleja = (-b + cmath.sqrt(discriminante)) / (2 * a)
    print("La ecuación no tiene soluciones reales (tiene soluciones complejas):")
    print("Solución 1:", sol1_compleja)
    print("Solución 2:", sol2_compleja)

#ejercicio 25
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

numero = int(input("ingrese el numero: "))
print(f"El factorial de {numero} es: {factorial(numero)}")

#ejercicio 26

def encontrar_mayor_menor():
    print("Ingrese tres números enteros positivos:")
    num1 = int(input("Primer número: "))
    num2 = int(input("Segundo número: "))
    num3 = int(input("Tercer número: "))
    menor = num1
    if num2 < menor:
        menor = num2
    if num3 < menor:
        menor = num3
    mayor = num1
    if num2 > mayor:
        mayor = num2
    if num3 > mayor:
        mayor = num3

    print(f"El número menor es: {menor}")
    print(f"El número mayor es: {mayor}")

#ejercicio 27
def conversor_temperatura():
    print("Conversor de Fahrenheit a Celsius. Ingrese 999 para salir.")
    while True:
        try:
            temp_f = float(input("Ingrese la temperatura en Fahrenheit: "))
            
            if temp_f == 999:
                print("Finalizando el programa.")
                break
            
            temp_c = (5/9) * (temp_f - 32)
            print(f"{temp_f} °F es igual a {temp_c:.2f} °C")
        
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número.")

numero()