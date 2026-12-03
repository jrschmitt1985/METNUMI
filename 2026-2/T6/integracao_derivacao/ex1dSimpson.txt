def f(x):
    return 1 + x + 2*x**2 + x**4

a = -1
b = 1
Iexato = 56/15

# Regra 1/3 de Simpson
h = (b-a)/2

x0 = a
x1 = a + h
x2 = b

I = (h/3) * (f(x0) + 4*f(x1) + f(x2))

Ept = abs((Iexato-I)/Iexato)*100

print("Integral por Simpson 1/3:", I)
print("Valor analitico:", Iexato)
print("Erro percentual:", Ept, "%")
