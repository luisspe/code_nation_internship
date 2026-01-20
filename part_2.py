#1 Escribir una función max_in_list() que tome una lista de números y devuelva el más grande.

def max_in_list(numbers):
    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest


#2 Escribir una función mas_larga() que tome una lista de palabras y devuelva la más larga.

def mas_larga(words):
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest


#3 Escribir una función filtrar_palabras() que tome una lista de palabras y un entero n, y devuelva las palabras que tengan más de n caracteres.

def filtrar_palabras(words, n):
    filtered = []
    for word in words:
        if len(word) > n:
            filtered.append(word)
    return filtered


#4 Escribir un programa que le diga al usuario que ingrese una cadena. El programa tiene que evaluar la cadena y decir cuantas letras mayúsculas tiene.

def count_uppercase():
    text = input("Ingrese una cadena: ")
    count = 0
    for char in text:
        if char.isupper():
            count += 1
    print("Cantidad de letras mayusculas:", count)


#5 Construir un pequeño programa que convierta números binarios en enteros.

def binary_to_integer():
    binary = input("Ingrese un numero binario: ")
    result = 0
    for digit in binary:
        result = result * 2 + int(digit)
    print("El numero entero es:", result)


#6 Escribir un pequeño programa donde se ingresa el año en curso, se ingresa el nombre y el año de nacimiento de tres personas, se calcula cuántos años cumplirán durante el año en curso y se imprime en pantalla.

def calculate_ages():
    current_year = int(input("Ingrese el ano en curso: "))

    for i in range(3):
        name = input("Ingrese el nombre de la persona " + str(i + 1) + ": ")
        birth_year = int(input("Ingrese el ano de nacimiento de " + name + ": "))
        age = current_year - birth_year
        print(name + " cumplira " + str(age) + " anos durante este ano.")


#7 Definir una tupla con 10 edades de personas. Imprimir la cantidad de personas con edades superiores a 20.

def count_ages_over_20():
    ages = (15, 22, 30, 18, 25, 19, 45, 12, 28, 21)
    count = 0
    for age in ages:
        if age > 20:
            count += 1
    print("Cantidad de personas con edad superior a 20:", count)


#8 Definir una lista con un conjunto de nombres, imprimir la cantidad que comienzan con la letra a. También se puede hacer elegir al usuario la letra a buscar.

def count_names_starting_with():
    names = ["Ana", "Pedro", "Alberto", "Maria", "Andrea", "Juan", "Antonio", "Laura"]
    letter = input("Ingrese la letra a buscar: ")
    count = 0
    for name in names:
        if name.lower().startswith(letter.lower()):
            count += 1
    print("Cantidad de nombres que comienzan con '" + letter + "':", count)


#9 Crear una función contar_vocales(), que reciba una palabra y cuente cuantas letras "a" tiene, cuantas letras "e" tiene y así hasta completar todas las vocales.

def contar_vocales():
    word = input("Ingrese una palabra: ")
    word_lower = word.lower()

    count_a = 0
    count_e = 0
    count_i = 0
    count_o = 0
    count_u = 0

    for char in word_lower:
        if char == 'a':
            count_a += 1
        elif char == 'e':
            count_e += 1
        elif char == 'i':
            count_i += 1
        elif char == 'o':
            count_o += 1
        elif char == 'u':
            count_u += 1

    print("Cantidad de 'a':", count_a)
    print("Cantidad de 'e':", count_e)
    print("Cantidad de 'i':", count_i)
    print("Cantidad de 'o':", count_o)
    print("Cantidad de 'u':", count_u)


#10 Escriba una función es_bisiesto() que determine si un año determinado es un año bisiesto. Un año bisiesto es divisible por 4, pero no por 100. También es divisible por 400.

def es_bisiesto(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False
