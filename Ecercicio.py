#Arthur Santos dos Anjos
#As


def mensagem ():
    print("Bem-vindo a aula do Prof. Flávio")

mensagem()

#####################################################
def saudacao(nome):
    print(f"Olá, {nome}!")

saudacao("Arthur")

#####################################################
def dobro(numero):
    return numero * 2

resultado = dobro(8)
print(resultado)

#####################################################
def media (a, b):
    return (a + b) / 2

resultado = media(9, 6)
print(resultado)

#####################################################
def apresentacao(nome="Aluno"):
    print(f"Meu nome é {nome}")

apresentacao("Arthur")

#####################################################
def executar(funcao):
   return funcao()

def bom_dia():
    print("Bom dia!")

def boa_noite():
    print("Boa noite!")

executar(bom_dia)
executar(boa_noite)

######################################################
def calcular (a, b, operacao):
    return operacao (a, b)

def soma (x, y):
    return x + y

def subtracao (x, y):
   return x - y

print(calcular(5, 5, soma))
print(calcular(10, 2, subtracao))
      
#######################################################