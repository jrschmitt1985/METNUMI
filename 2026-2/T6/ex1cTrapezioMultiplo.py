
def f(x):
    return 1 + x + 2*x**2 + x**4

a = -1
b = 1
Iexato = 56/15

for n in [2, 4]:

    h = (b-a)/n
    soma = 0

    for i in range(1, n):
        x = a + i*h
        soma += f(x)

    I = (h/2) * (f(a) + 2*soma + f(b))

    Ept = abs((Iexato-I)/Iexato)*100

    print("Numero de subintervalos:", n)
    print("Integral pelo Trapezio Multiplo:", I)
    print("Valor analitico:", Iexato)
    print("Erro percentual:", Ept, "%")
    print()
