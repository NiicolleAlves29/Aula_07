# Funções

# Definindo a função
# def saudacao():
#     print('Olá Mundo!')

# """"
# Código...

# """
# saudacao() # chamando a  função saudação

def linha():
    print(30*"=")


def saudacao(n):
    print(f'Olá, {n}! Seja bem vindo!')


def soma_numeros(n1, n2):
    
    print(n1 + n2)


# linha()
# saudacao('João')
# linha()
# saudacao('Pedro')
# linha()
# saudacao('Tiago')


soma_numeros(2, 15)

for num in range(3):
    n1 = float(input('Informe o número: '))
    n2 = float(input('Informe o número: '))

    soma_numeros(n1, n2)




