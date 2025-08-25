import numpy as np

# Array tinggi bangunan tertinggi di dunia dalam kaki
tallest_buildings = np.array([2717, 2227, 2073, 1972, 1966, 1819, 1776])

print("Tinggi bangunan tertinggi di dunia:")
print("=" * 40)

print("\nDalam kaki:")
for i, height in enumerate(tallest_buildings, 1):
    print(f"{i}. {height} kaki")

# Konversi dari kaki ke meter menggunakan rumus: M = kaki * 0.3048
tallest_buildings_meters = tallest_buildings * 0.3048

print("\nDalam meter:")
for i, height in enumerate(tallest_buildings_meters, 1):
    print(f"{i}. {height:.1f} meter")

print("\nArray asli (kaki):")
print(tallest_buildings)

print("\nArray baru (meter):")
print(tallest_buildings_meters)

print("\nArray baru (meter) - dibulatkan 1 desimal:")
print(np.round(tallest_buildings_meters, 1))