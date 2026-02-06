import math
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

t = 0
tau = 1

I_0 = 1
I_1 = I_0 
I_2 = 0
I = I_2 + I_1

L_1 = 1
L_2 = 2

R_0 = 1
f_t = t/(tau - t)
R = R_0*f_t
U = I_1*R

dt = 10**-6
A = R_0*(L_1 + L_2)/(L_2*L_1)
N = 0
Q = 0

I_1_array = []
I_2_array = []
I_array = []
U_array = []
time = []
energy = []
energy1 = []

I_1_array.append(I_1)
I_2_array.append(I_2)
I_array.append(I)
U_array.append(U)
time.append(t)
energy.append(N)
energy1.append(Q)

while t < tau - 5*dt:
    t += dt
    f_t = t/(tau - t)
    R = R_0*f_t
    delta_I_1 = -I_1*f_t*A*dt
    I_1 = I_1 + delta_I_1
    delta_I_2 = I_1*(R/L_2)*dt
    I_2 = I_2 + delta_I_2
    I = I_2 + I_1
    U = I_1*R
    N = U*I_1
    Q += N*dt

    I_1_array.append(I_1)
    I_2_array.append(I_2)
    I_array.append(I)
    U_array.append(U)
    time.append(t)
    energy.append(N)
    energy1.append(Q)

fig = plt.figure()
grid = GridSpec(25, 32, fig)

f1 = plt.subplot(grid[0:10, 1:9])
f1.plot(time, I_1_array)
f1.set_xlabel("ток резистора")

f2 = plt.subplot(grid[15:25, 1:9])
f2.plot(time, I_2_array)
f2.set_xlabel("ток второй катушки")

f3 = plt.subplot(grid[15:25, 13:21])
f3.plot(time, I_array)
f3.set_xlabel("ток первой катушки")

f4 = plt.subplot(grid[0:10, 13:21])
f4.plot(time, U_array)
f4.set_xlabel("напряжение")

f5 = plt.subplot(grid[0:10, 24:32])
f5.plot(time, energy)
f5.set_xlabel("мощность")

f6 = plt.subplot(grid[15:25, 24:32])
f6.plot(time, energy1)
f6.set_xlabel("теплота")
plt.show()