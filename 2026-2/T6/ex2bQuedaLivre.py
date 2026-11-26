from math import sqrt, tanh, log, cosh

g = 9.8
m = 68.1
cd = 0.25

a = 0
b = 10

# Velocidade em funcao do tempo
def v(t):
    return sqrt(g*m/cd)*tanh(sqrt(g*cd/m)*t)

# Distancia analitica
Iexato = (m/cd)*log(cosh(sqrt(g*cd/m)*b))

# Criterio para 6 algarismos significativos
Eppara = 0.00005

# Regra do Trapezio Multiplo
def trapezio(n):
    h = (b-a)/n
    soma = 0

    for i in range(1, n):
        soma += v(a+i*h)

    return (h/2)*(v(a)+2*soma+v(b))

# Regra 1/3 de Simpson Multipla
def simpson(n):
    h = (b-a)/n
    soma = v(a)+v(b)

    for i in range(1, n):
        if i % 2 == 0:
            soma += 2*v(a+i*h)
        else:
            soma += 4*v(a+i*h)

    return (h/3)*soma

# Buscar n para o Trapezio
n = 1
Ept = 100

while Ept >= Eppara:
    I = trapezio(n)
    Ept = abs((Iexato-I)/Iexato)*100
    n += 1

print("TRAPEZIO MULTIPLO")
print("Subintervalos:", n-1)
print("Distancia:", I, "m")
print("Erro percentual:", Ept, "%")
print()

# Buscar n para Simpson (n deve ser par)
n = 2
Ept = 100

while Ept >= Eppara:
    I = simpson(n)
    Ept = abs((Iexato-I)/Iexato)*100
    n += 2

print("SIMPSON 1/3 MULTIPLO")
print("Subintervalos:", n-2)
print("Distancia:", I, "m")
print("Erro percentual:", Ept, "%")
print()

print("Distancia analitica:", Iexato, "m")
