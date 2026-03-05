contador_primos = 0
lista_primos = []

for num in range(0, 101):
    if num > 1:
        es_primo = True
        for i in range(2, int(num**0.5) + 1):
            if (num % i) == 0:
                es_primo = False
                break
        
        if es_primo:
            lista_primos.append(num)
            contador_primos += 1

print("Números primos entre 0 y 100:")
print(lista_primos)
print(f"\nTotal de números primos encontrados: {contador_primos}")
