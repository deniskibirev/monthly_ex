import math

w = 8.29E14
m = 1.670E-27
r = 0.740E-10
R = 8.31
T = 300
V = 0.001
Na = 6.02E23
niu = 1
n0 = (niu * Na) / V
D = 7.170E-19
k = 1.380E-23
A = (w * math.sqrt(m)) / (4 * math.pow(math.pi, 3/2) * (r**2))


def exp_arg(x):
    return -D / (k * math.log(((6*R*T*n0+2*(n0**2)*V*D - 7*R*n0*x)**2) * math.sqrt(k*x) / (3*A*R*n0*(x-T)*(2*n0*V*D-R*x)), math.exp(1)))


def iterative_method(x0, tol=1e-10, iterations=100):
    arr = []
    arr.append(x0)
    b = False
    x = x0
    for _ in range(iterations):
        arr.append(exp_arg(x))
        if abs(arr[-1] - arr[-2]) < tol:
            b = True
            break
        x = arr[-1]

    if b:
        return arr
    else:
        raise ValueError("Метод не сошелся за заданное число итераций")

try:
    print(*iterative_method(1000), sep="\n")
except ValueError as e:
    print(f"{e}")