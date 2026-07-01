import math

K_E = 8.9875517923e9     # Coulomb constant, N m^2 C^-2
EPS0 = 8.8541878128e-12  # vacuum permittivity, F/m

def coulomb_force(q1, q2, r):
    return K_E * q1 * q2 / r ** 2

def electric_field(q, r):
    return K_E * q / r ** 2

def parallel_plate_capacitance(eps_r, area, d):
    return eps_r * EPS0 * area / d

def capacitor_energy(c, v):
    return 0.5 * c * v * v

def inductor_energy(l, i):
    return 0.5 * l * i * i

def resonant_frequency(l, c):
    return 1.0 / (2 * math.pi * math.sqrt(l * c))
