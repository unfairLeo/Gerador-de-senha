import random as r
import string

#Gerador de senhas de segurança a partir de números
digitos_senha = input("Digite em numeros uma senha desejada: ")
leitura_caracter = string.ascii_letters + string.digits + string.punctuation
print('-'*50)
if digitos_senha.isdigit():
    digitos_senha = int(digitos_senha)
    senha_total = ''.join(r.choice(leitura_caracter) for i in range(digitos_senha))
    print("A senha gerada foi:", senha_total)
else:
    print("A senha não pode ser gerada por letras, mas sim somente por numeros. Por favor tente novamente.")