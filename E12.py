import numpy as np
import matplotlib.pyplot as plt

Vth = 1.2          
mu = 400e-4        
Cox = 1e-2         
W = 4e-6           
L = 0.18e-6        

# Constant
k = mu * Cox * (W / L)

# Gate voltages
VGS_values = [2, 3, 4, 5]

# Drain voltage sweep
VDS = np.linspace(0, 4, 100)

plt.figure(figsize=(8,6))

for VGS in VGS_values:
    ID = []

    for V in VDS:

        if VGS <= Vth:
            current = 0

        elif V < (VGS - Vth):
            # Triode region
            current = k * ((VGS - Vth) * V - (V**2) / 2)

        else:
            # Saturation region
            current = 0.5 * k * (VGS - Vth)**2

        ID.append(current * 1000)   # Convert A to mA

    plt.plot(VDS, ID, linewidth=2, label=f"VGS = {VGS} V")

plt.title("MOSFET ID-VDS Characteristics (Equation)")
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("MOSFET_Equation.png", dpi=300)
plt.show()