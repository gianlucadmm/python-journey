frase = input("Frase: ").lower()
vocales = 0
for letra in frase:
    if letra in "aeiou":
        vocales += 1

print(f"La frase tiene {vocales} vocales")