#1 Definir una función max() que tome como argumento dos números y devuelva el mayor de ellos. (Es cierto que python tiene una función max() incorporada, pero hacerla nosotros mismos es un muy buen ejercicio).

def max(a, b):
    if a > b:
        return a
    return b

#2 Definir una función max_of_tree(), que tome tres números como argumentos y devuelva el mayor de ellos.

def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c

#3 Definir una función que calcule la longitud de una lista o una cadena dada. Es cierto que python tiene la función len() incorporada, pero escribirla por nosotros mismos resulta un muy buen ejercicio.

def length(sequence):
    count = 0
    for _ in sequence:
        count += 1
    return count


#4 Escribir una función que tome un carácter y devuelva True si es una vocal, de lo contrario devuelve False.

def is_vowel(char):
    vowels = "aeiouAEIOU"
    if char in vowels:
        return True
    return False

#5 Escribir una función sum() y una función multip() que sumen y multipliquen respectivamente todos los números de una lista. Por ejemplo: sum([1,2,3,4]) debería devolver 10 y multip([1,2,3,4]) debería devolver 24.

def sum(numbers):
    total = 0
    for n in numbers:
        total += n
    return total


def multip(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result

#6 Definir una función inverse() que calcule la inversión de una cadena. Por ejemplo, la cadena "estoy probando" debería devolver la cadena "odnaborp yotse"

def inverse(text):
    reversed_text = ""
    for i in range(length(text) - 1, -1, -1):
        reversed_text += text[i]
    return reversed_text


#7 Definir una función is_palindromo() que reconoce palíndromos (es decir, palabras que tienen el mismo aspecto escritas invertidas), ejemplo: is_palindromo ("radar") tendría que devolver True.

def is_palindromo(word):
    reversed_word = inverse(word)
    if word == reversed_word:
        return True
    return False


#8 Definir una función superposition() que tome dos listas y devuelva True si tienen al menos 1 miembro en común o devuelva False de lo contrario. Escribir la función usando el bucle for anidado.

def superposition(list1, list2):
    for element1 in list1:
        for element2 in list2:
            if element1 == element2:
                return True
    return False


#9 Definir una función generate_n_characters() que tome un entero n y devuelva el caracter multiplicado por n. Por ejemplo: generate_n_characters(5, "x") debería devolver "xxxxx".

def generate_n_characters(n, char):
    result = ""
    for _ in range(n):
        result += char
    return result


#10 Definir un histograma procedure() que tome una lista de números enteros e imprima un histograma en la pantalla.

def histogram(numbers):
    import matplotlib.pyplot as plt
    plt.hist(numbers)
    plt.title("Histogram")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.show()
