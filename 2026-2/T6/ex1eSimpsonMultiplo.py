def f(x):
    return 1 + x + 2*x**2 + x**4

a = -1
b = 1
Iexato = 56/15

for n in [2, 4]:

    h = (b-a)/n
    soma = f(a) + f(b)

    for i in range(1, n):
        x = a + i*h

        if i % 2 == 0:
            soma += 2*f(x)
        else:
            soma += 4*f(x)

    I = (h/3)*soma

    Ept = abs((Iexato-I)/Iexato)*100

    print("Numero de subintervalos:", n)
    print("Integral por Simpson 1/3 Multipla:", I)
    print("Valor analitico:", Iexato)
    print("Erro percentual:", Ept, "%")
    print()
