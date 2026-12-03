def f(x):
    return 1 + x + 2*x**2 + x**4

a = -1
b = 1

# Solucao analitica
Iexato = 56/15

# Regra do Trapezio
I = (b-a) * (f(a)+f(b))/2

# Erro percentual verdadeiro
Ept = abs((Iexato-I)/Iexato)*100

print("Integral pelo Trapezio:", I)
print("Valor analitico:", Iexato)
print("Erro percentual:", Ept, "%")
