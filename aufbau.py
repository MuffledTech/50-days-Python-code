# Input-based electronic configuration program (up to 20 elements)

# Maximum electrons in each subshell
max_electrons = {
    "s": 2,
    "p": 6,
    "d": 10,
    "f": 14
}

# Orbital filling order (up to first 20 elements)
orbital_order = ["1s", "2s", "2p", "3s", "3p", "4s"]

# Names of first 20 elements
element_names = [
    "Hydrogen", "Helium", "Lithium", "Beryllium", "Boron", "Carbon", "Nitrogen", "Oxygen", "Fluorine", "Neon",
    "Sodium", "Magnesium", "Aluminium", "Silicon", "Phosphorus", "Sulphur", "Chlorine", "Argon",
    "Potassium", "Calcium"
]

# Symbols of first 20 elements
element_symbols = [
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar",
    "K", "Ca"
]

def electronic_configuration(Z):
    """Return electronic configuration for atomic number Z"""
    config = []
    electrons_left = Z
    
    for orbital in orbital_order:
        subshell = orbital[-1]   # s, p, d, f
        capacity = max_electrons[subshell]
        
        if electrons_left > capacity:
            config.append(f"{orbital}{capacity}")
            electrons_left -= capacity
        else:
            config.append(f"{orbital}{electrons_left}")
            break
    return " ".join(config)

# --- Main Program ---
Z = int(input("Enter atomic number (1-20): "))

if 1 <= Z <= 20:
    name = element_names[Z-1]
    symbol = element_symbols[Z-1]
    config = electronic_configuration(Z)
    print(f"{Z}. {name} ({symbol}) → {config}")
else:
    print("Please enter an atomic number between 1 and 20.")
