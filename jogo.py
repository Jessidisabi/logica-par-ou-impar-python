# criando variaveis para jogo
jogador1 =int(input("informe um numero: "))
jogador2 =int(input("informe um numero: "))

#operadores matematicos
#somar + ex: 1+1 = 2
#incrementar +=  ex: idade += 1
#subtracao - ex: 3-2 = 1
#descremento -= ex: idade -= 1
#multiplicacao *
#divisao /
#modulo % ex: 3%2 = 1

numero = jogador1 + jogador2

# logica - if e else
if numero % 2 != 0:
    print("o impar ganhou")
else:
    print("o par ganhou")