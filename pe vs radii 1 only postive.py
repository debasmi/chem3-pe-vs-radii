import numpy as np
import matplotlib.pyplot as plt

# Parameters (from your images / defaults)
Rg = 1.2  # Å (equilibrium bond length of ground state)
Re = 1.5  # Å (equilibrium bond length of excited state)
kg = 1.0  # force constant for ground state
ke = 1.0  # force constant for excited state
Ee = 3.0  # vertical energy shift of the excited state

# Define potential energy functions
def V_ground(R):
    return 0.5 * kg * (R - Rg)**2

def V_excited(R):
    return Ee + 0.5 * ke * (R - Re)**2

# Range of R values
R = np.arange(0, 4.0, 0.01)

# Calculate energies
Vg = V_ground(R)
Ve = V_excited(R)

# Plot
plt.figure(figsize=(8,6))
plt.plot(R, Vg, label=r'$V_{ground}(R)$', color='blue')
plt.plot(R, Ve, label=r'$V_{excited}(R)$', color='red')
plt.axvline(Rg, color='blue', linestyle='--', alpha=0.6, label=r'$R_g$')
plt.axvline(Re, color='red', linestyle='--', alpha=0.6, label=r'$R_e$')

# Add text labels for Rg and Re
plt.text(Rg+0.05, max(Vg)*0.8, f'Rg = {Rg} Å', color='blue')
plt.text(Re+0.05, max(Ve)*0.6, f'Re = {Re} Å', color='red')

# Labels and formatting
plt.title("Ground and Excited State Potential Curves")
plt.xlabel("Bond Length R (Å)")
plt.ylabel("Potential Energy (arb. units)")
plt.legend()
plt.grid(True)
plt.show()
