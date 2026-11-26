from math import sqrt

def f(x):
    return 1 + x + 2*x**2 + x**4

Iexato = 56/15

# Quadratura de Gauss com 2 pontos
x1 = -1/sqrt(3)
x2 = 1/sqrt(3)

I2 = f(x1) + f(x2)

# Quadratura de Gauss com 3 pontos
x1 = -sqrt(3/5)
x2 = 0
x3 = sqrt(3/5)

I3 = (5/9)*f(x1) + (8/9)*f(x2) + (5/9)*f(x3)

# Erros percentuais
Ept2 = abs((Iexato-I2)/Iexato)*100
Ept3 = abs((Iexato-I3)/Iexato)*100

print("Quadratura de Gauss - 2 pontos")
print("Integral:", I2)
print("Valor analitico:", Iexato)
print("Erro percentual:", Ept2, "%")
print()

print("Quadratura de Gauss - 3 pontos")
print("Integral:", I3)
print("Valor analitico:", Iexato)
print("Erro percentual:", Ept3, "%")
