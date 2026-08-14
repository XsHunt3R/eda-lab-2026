import pandas as pd
import numpy as np
import math
import matplotlib.pyplot as plt

Is = 1e-12
Vt = 0.02585

VD = np.arange(0,0.81,0.01).tolist()

n_values=[1,1.5,2]

Idn1={}
for V in VD:
    current = Is * ((math.exp(V/(Vt)))-1)
    Idn1[V]=current
print(Idn1)
    
Idn2={}
for V in VD:
    current = Is * ((math.exp(V/(1.5*Vt)))-1)
    Idn2[V]=current
print(Idn2)

Idn3={}
for V in VD:
    current = Is * ((math.exp(V/(2*Vt)))-1)
    Idn3[V]=current
print(Idn3)

for n in n_values:
    Id=[]

    for V in VD:
        current = Is * ((math.exp(V/(n*Vt)))-1)
        Id.append(current)

    plt.plot(VD,Id, label=n)

plt.title("Id-VD")
plt.xlabel(r"$Vd$ (V)")
plt.ylabel(r"$Id$ (A)")
plt.yscale('log')
plt.grid()
plt.legend(title="Ideality factor")
plt.tight_layout()
plt.savefig("Id_Vd_SD_log")
plt.show()

for n in n_values:
    Id=[]

    for V in VD:
        current = Is * ((math.exp(V/(n*Vt)))-1)
        Id.append(current)

    gd=np.gradient(Id,VD)
    plt.plot(VD,gd, label=n)

plt.title("gd-VD")
plt.xlabel(r"$Vd$ (V)")
plt.ylabel(r"$gd$")
plt.yscale('log')
plt.grid()
plt.legend(title="Ideality factor")
plt.tight_layout()
plt.savefig("gd_Vd_SD_log")
plt.show()