import numpy as np
import matplotlib.pyplot as plt

m=1 # mass (using kg)
k=10 # spring constant
b=1 # damping coefficient
x0=1 # initial displacement
v0=0 # initial velocity
dt=.001 # timestep s
t_max=20 # total t

t=np.arange(0, t_max, dt) # aranges a t array from 0 to t_max, dt is how many points u want)
x=np.zeros_like(t) # sets zeros from t to be the same for x
v = np.zeros_like(t) # sets zeros from t to be the same for y
x[0] = x0
v[0] = v0

omega0=np.sqrt(k/m)
gamma=b/m

print(f"w0 = {omega0 : .2f} rad/s, y = {gamma: .2f} s^-1")

# underdamped oscillation time (gamma < 2w0)
b=1

x=np.zeros_like(t) # we know how these two work
v=np.zeros_like(t)
x[0], v[0] = x0, v0

for i in range(len(t)-1):  # we're looking at a loop that runs for the length of t
    a=(-k*x[i] - b*v[i])/m  # a changes as the index in x and v change with the loop
    v[i+1] = v[i]+a*dt  # v changes so that every index after 0 is different
    x[i+1] = x[i]+v[i]*dt  # x changes so that every index after 0 is different

plt.figure(figsize=(8,5))       # plot that took me to restarting jupyter notebook entirely to work (python loves me)
plt.plot(t,x)
plt.title("Oscillation with Restoring Force f=-kx")
plt.xlabel("Time s")
plt.ylabel("Displacement m")
plt.grid(True)
plt.savefig("Oscillation Restoring Force")
plt.close()