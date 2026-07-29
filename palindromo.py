def es_palindromo(texto):
    texto = texto.lower()
    limpio = ""
    for caracter in texto:
        if caracter in texto:
            limpio += caracter
    return limpio == limpio [::-1]

entrada = input("ingrese una frase: ")
resultado, cadena_limpio = es_palindromo(entrada)
if resultado:
    print("Es un palindromo")
else:
    print("No es palindromo")
print("Longuitud de la cadena limpia:", len(cadena_limpia))
