from part_1 import (
    max, max_of_three, length, is_vowel, sum, multip, inverse,
    is_palindromo, superposition, generate_n_characters, histogram
)

from part_2 import (
    max_in_list, mas_larga, filtrar_palabras, count_uppercase,
    binary_to_integer, calculate_ages, count_ages_over_20,
    count_names_starting_with, contar_vocales, es_bisiesto
)


print("=== PART 1 ===")
print("max(5, 10):", max(5, 10))
print("max_of_three(3, 7, 2):", max_of_three(3, 7, 2))
print("length('hello'):", length("hello"))
print("is_vowel('a'):", is_vowel("a"))
print("is_vowel('b'):", is_vowel("b"))
print("sum([1, 2, 3, 4]):", sum([1, 2, 3, 4]))
print("multip([1, 2, 3, 4]):", multip([1, 2, 3, 4]))
print("inverse('estoy probando'):", inverse("estoy probando"))
print("is_palindromo('radar'):", is_palindromo("radar"))
print("is_palindromo('hello'):", is_palindromo("hello"))
print("superposition([1, 2, 3], [4, 5, 3]):", superposition([1, 2, 3], [4, 5, 3]))
print("superposition([1, 2, 3], [4, 5, 6]):", superposition([1, 2, 3], [4, 5, 6]))
print("generate_n_characters(5, 'x'):", generate_n_characters(5, "x"))


print("\n=== PART 2 ===")
print("max_in_list([3, 1, 4, 1, 5, 9, 2, 6]):", max_in_list([3, 1, 4, 1, 5, 9, 2, 6]))
print("mas_larga(['casa', 'edificio', 'auto']):", mas_larga(["casa", "edificio", "auto"]))
print("filtrar_palabras(['sol', 'estrella', 'luna', 'universo'], 4):", filtrar_palabras(["sol", "estrella", "luna", "universo"], 4))
print("es_bisiesto(2000):", es_bisiesto(2000))
print("es_bisiesto(1900):", es_bisiesto(1900))
print("es_bisiesto(2024):", es_bisiesto(2024))
print("es_bisiesto(2023):", es_bisiesto(2023))



print("\n=== PART 2 - Funciones interactivas ===")
count_ages_over_20()

print("\n--- Ejercicio 4: Contar mayusculas ---")
count_uppercase()

print("\n--- Ejercicio 5: Binario a entero ---")
binary_to_integer()

print("\n--- Ejercicio 6: Calcular edades ---")
calculate_ages()

print("\n--- Ejercicio 8: Nombres por letra ---")
count_names_starting_with()

print("\n--- Ejercicio 9: Contar vocales ---")
contar_vocales()

print("\n--- Ejercicio 10 Part 1: Histograma ---")
histogram([4, 9, 7, 3, 5, 8, 2, 6, 4, 7, 5, 3, 8, 9, 1])


