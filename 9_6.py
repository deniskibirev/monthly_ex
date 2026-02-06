import math
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

x_0 = 0.1
v_0 = 3000
B_0 = 10
d = 10**-3
l = 10**8
h = 10**8
rho = 8894
niu0 = 4*math.pi*(10**-7)
E_0 = rho*l*h*d*(v_0**2) + (B_0**2)/(2*niu0)*x_0*l*h
dt = 10**-10

t = 0
a = 0
x = x_0
v = v_0
B = B_0
E = E_0

magnind = []
coor = []
velocity = []
accel = []
time = []
energy = []

magnind.append(B)
coor.append(x)
velocity.append(v)
energy.append(E)
accel.append(a)
time.append(t)

for i in range(10**6):
    x -= 2*v*dt + a*(dt**2)
    v = v + a*dt
    a = -(B**2)*l*h/(2*niu0*rho*l*h*d)
    B = B_0*(x_0/x)
    E = rho*l*h*d*(v**2) + (B**2)/(2*niu0)*x*l*h
    t += dt

    magnind.append(B)
    coor.append(x)
    velocity.append(v)
    energy.append(E)
    accel.append(a)
    time.append(t)

fig = plt.figure()
grid = GridSpec(25, 32, fig)
f1 = plt.subplot(grid[0:10, 1:9])
f1.plot(time, magnind)
f1.set_xlabel("магнитная индукция")
f2 = plt.subplot(grid[15:25, 1:9])
f2.plot(time, coor)
f2.set_xlabel("координата")
f3 = plt.subplot(grid[15:25, 13:21])
f3.plot(time, velocity)
f3.set_xlabel("скорость")
f4 = plt.subplot(grid[0:10, 13:21])
f4.plot(time, accel)
f4.set_xlabel("ускорение")
f4 = plt.subplot(grid[10:20, 24:32])
f4.plot(time, energy)
f4.set_xlabel("энергия")
plt.show()