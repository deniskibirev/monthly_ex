import matplotlib.pyplot as plt
import numpy as np
import openpyxl

i = 3
x = 0.5
S = 0.05
N = 1
M = 1
g = 9.8
R = 8.31
Pa = 0
niu = 0.1
A = 0
v = 0
a = 0
V = x*S
P = (M*g + Pa*S)/S
T = (P*V)/(niu*R)
E = (i*niu*R*T)/2

period = 0
w = 0
dt = 0.01
t = 0
Time = 25

wb = openpyxl.load_workbook("9 задача.xlsx")
sheet = wb.active
c = 2
xx = []
yy = []
print("time:", "   coordinate:", "    velocity:", "     acceleration:", "     period:")
while t <= Time:
    xx.append(t)
    yy.append(v)
    E += N*dt
    T = 2*(E-A)/(i*niu*R)
    P = (niu*R*T)/(S*x)
    F = P*S
    a = (F-M*g-Pa*S)/M
    x += v*dt + (a*pow(dt, 2))/2
    w = np.sqrt((((i + 2) / i) * g) / x)
    period = (2*np.pi)/w
    v += a*dt
    A += P*S*(v*dt + (a*pow(dt, 2))/2)+Pa*S*(v*dt + (a*pow(dt, 2))/2)
    V = S*x
    t += dt
    print(round(t, 5), "    ", round(x, 5), "       ", round(v, 5), "         ", round(a, 5), '     ', round(period, 5))
    #sheet.cell(row=c, column=6).value = t
    #sheet.cell(row=c, column=2).value = x
    #sheet.cell(row=c, column=3).value = v
    #sheet.cell(row=c, column=7).value = a
    c += 1

wb.save("C:\\Users\\kuu76\\Desktop\\python code\\9 задача\\9 задача.xlsx")
plt.plot(xx, yy)
plt.show()