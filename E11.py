import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np 

df = pd.read_csv("/home/hunter/Downloads/Electrical Data/Diode_IV_Temperature.csv")

plt.figure(1, figsize=(10, 6))

for t, group in df.groupby('T (C)'):
    plt.plot(
    group['V (V)'], 
    group['I (mA)'],
    marker='o', 
    linewidth=2,
    label=f'$T$ = {t} '
)

plt.title('Diode Output Characteristics ($I$ vs $V$)',
    fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Voltage, $V$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Current, $I$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='I-V Characteristics', title_fontsize='11',
    loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() 
plt.savefig('i-v.png', dpi=300)