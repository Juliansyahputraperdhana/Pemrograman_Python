import numpy as np
import matplotlib.pyplot as plt

# Data kesegaran telur untuk setiap karton (format 2x6 = 12 telur per karton)
egg_carton1 = np.array([
    [0.89, 0.90, 0.83, 0.89, 0.97, 0.98], 
    [0.95, 0.95, 0.89, 0.95, 0.23, 0.99]
])

egg_carton2 = np.array([
    [0.89, 0.95, 0.84, 0.92, 0.94, 0.93], 
    [0.93, 0.95, 0.02, 0.03, 0.23, 0.99]
])

egg_carton3 = np.array([
    [0.83, 0.95, 0.89, 0.54, 0.37, 0.92], 
    [0.98, 0.99, 0.19, 0.23, 0.89, 0.91]
])

print("🥚 ANALISIS KESEGARAN TELUR - PILIH KARTON TERBAIK 🥚")
print("="*60)
print("📊 Skala Kesegaran:")
print("✨ 100% = Telur segar sempurna")
print("🤮 0% = Telur busuk total")
print("⚠️  < 50% = Sebaiknya tidak dibeli")
print()

# Fungsi untuk menganalisis setiap karton
def analyze_carton(carton, carton_num):
    print(f"📦 KARTON {carton_num}")
    print("-" * 30)
    
    # Hitung rata-rata kesegaran
    average_freshness = np.average(carton)
    
    # Tampilkan data telur dengan posisi
    print("🗂️  Data Kesegaran per Telur:")
    print("   Baris 1 (Telur 0-5):", [f"{x:.2f}" for x in carton[0]])
    print("   Baris 2 (Telur 6-11):", [f"{x:.2f}" for x in carton[1]])
    
    # Statistik dasar
    print(f"\n📈 Statistik:")
    print(f"   Rata-rata kesegaran: {average_freshness:.3f} ({average_freshness*100:.1f}%)")
    print(f"   Telur terbaik: {np.max(carton):.3f} ({np.max(carton)*100:.1f}%)")
    print(f"   Telur terburuk: {np.min(carton):.3f} ({np.min(carton)*100:.1f}%)")
    print(f"   Standar deviasi: {np.std(carton):.3f}")
    
    # Hitung telur bermasalah (< 50%)
    bad_eggs = np.sum(carton < 0.5)
    suspicious_eggs = np.sum((carton >= 0.5) & (carton < 0.7))
    good_eggs = np.sum(carton >= 0.7)
    
    print(f"\n🔍 Analisis Kualitas:")
    print(f"   🤮 Telur busuk (< 50%): {bad_eggs} telur")
    print(f"   ⚠️  Telur mencurigakan (50-70%): {suspicious_eggs} telur")
    print(f"   ✅ Telur baik (≥ 70%): {good_eggs} telur")
    
    # Rekomendasi
    if bad_eggs > 0:
        print(f"   🚨 PERINGATAN: {bad_eggs} telur berpotensi busuk!")
    if average_freshness >= 0.8:
        status = "😍 EXCELLENT"
    elif average_freshness >= 0.7:
        status = "👍 GOOD"
    elif average_freshness >= 0.6:
        status = "😐 OKAY"
    else:
        status = "👎 POOR"
    
    print(f"   Status Karton: {status}")
    print()
    
    return average_freshness, bad_eggs, suspicious_eggs, good_eggs

# Analisis setiap karton
print("🔬 ANALISIS DETAIL SETIAP KARTON:")
print("=" * 60)

carton1_avg, carton1_bad, carton1_sus, carton1_good = analyze_carton(egg_carton1, 1)
carton2_avg, carton2_bad, carton2_sus, carton2_good = analyze_carton(egg_carton2, 2)
carton3_avg, carton3_bad, carton3_sus, carton3_good = analyze_carton(egg_carton3, 3)

# Perbandingan dan rekomendasi
print("🏆 PERBANDINGAN DAN REKOMENDASI:")
print("=" * 60)

averages = [carton1_avg, carton2_avg, carton3_avg]
carton_names = ['Karton 1', 'Karton 2', 'Karton 3']

# Urutkan dari terbaik ke terburuk
sorted_indices = np.argsort(averages)[::-1]  # Descending order

print("📊 Ranking Karton (dari terbaik ke terburuk):")
for i, idx in enumerate(sorted_indices, 1):
    avg = averages[idx]
    bad_eggs = [carton1_bad, carton2_bad, carton3_bad][idx]
    
    if i == 1:
        emoji = "🥇"
        recommendation = "PILIH INI!"
    elif i == 2:
        emoji = "🥈"
        recommendation = "Alternatif kedua"
    else:
        emoji = "🥉"
        recommendation = "Hindari jika memungkinkan"
    
    print(f"   {emoji} #{i}: {carton_names[idx]} - Rata-rata: {avg:.3f} ({avg*100:.1f}%) - {recommendation}")
    if bad_eggs > 0:
        print(f"        ⚠️  {bad_eggs} telur berpotensi busuk!")

# Jawaban langsung
best_carton_idx = sorted_indices[0]
worst_carton_idx = sorted_indices[-1]

print()
print("🎯 JAWABAN LANGSUNG:")
print(f"✅ KARTON TERBAIK: {carton_names[best_carton_idx]} (Rata-rata: {averages[best_carton_idx]*100:.1f}%)")
print(f"❌ KARTON TERBURUK: {carton_names[worst_carton_idx]} (Rata-rata: {averages[worst_carton_idx]*100:.1f}%)")

print()
print("💡 ALASAN:")
best_bad_eggs = [carton1_bad, carton2_bad, carton3_bad][best_carton_idx]
worst_bad_eggs = [carton1_bad, carton2_bad, carton3_bad][worst_carton_idx]

if best_bad_eggs == 0:
    print(f"• {carton_names[best_carton_idx]} tidak memiliki telur busuk sama sekali")
else:
    print(f"• {carton_names[best_carton_idx]} memiliki telur busuk paling sedikit ({best_bad_eggs})")

print(f"• {carton_names[worst_carton_idx]} memiliki {worst_bad_eggs} telur berpotensi busuk")
print(f"• Selisih rata-rata: {(averages[best_carton_idx] - averages[worst_carton_idx])*100:.1f}%")

# Visualisasi
plt.figure(figsize=(15, 10))

# Subplot 1: Heatmap untuk setiap karton
for i, (carton, name) in enumerate(zip([egg_carton1, egg_carton2, egg_carton3], carton_names), 1):
    plt.subplot(2, 3, i)
    im = plt.imshow(carton, cmap='RdYlGn', vmin=0, vmax=1, aspect='auto')
    plt.title(f'{name}\nRata-rata: {np.average(carton):.3f}')
    plt.colorbar(im, fraction=0.046, pad=0.04)
    
    # Tambahkan nilai di setiap sel
    for row in range(carton.shape[0]):
        for col in range(carton.shape[1]):
            text = plt.text(col, row, f'{carton[row, col]:.2f}',
                           ha="center", va="center", color="black", fontweight='bold')
    
    plt.xlabel('Posisi Telur (0-5)')
    plt.ylabel('Baris')

# Subplot 4: Perbandingan rata-rata
plt.subplot(2, 3, 4)
colors = ['green' if i == best_carton_idx else 'orange' if averages[i] >= 0.7 else 'red' 
          for i in range(3)]
bars = plt.bar(carton_names, averages, color=colors, alpha=0.7, edgecolor='black')
plt.title('Perbandingan Rata-rata Kesegaran')
plt.ylabel('Rata-rata Kesegaran')
plt.ylim(0, 1)

# Tambahkan garis threshold
plt.axhline(y=0.5, color='red', linestyle='--', alpha=0.7, label='Batas Busuk (50%)')
plt.axhline(y=0.7, color='orange', linestyle='--', alpha=0.7, label='Batas Baik (70%)')
plt.legend()

# Tambahkan label nilai
for bar, avg in zip(bars, averages):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
             f'{avg:.3f}\n({avg*100:.1f}%)', ha='center', va='bottom', fontweight='bold')

# Subplot 5: Distribusi kualitas telur
plt.subplot(2, 3, 5)
bad_counts = [carton1_bad, carton2_bad, carton3_bad]
sus_counts = [carton1_sus, carton2_sus, carton3_sus]
good_counts = [carton1_good, carton2_good, carton3_good]

x = np.arange(len(carton_names))
width = 0.25

plt.bar(x - width, bad_counts, width, label='Busuk (<50%)', color='red', alpha=0.7)
plt.bar(x, sus_counts, width, label='Mencurigakan (50-70%)', color='orange', alpha=0.7)
plt.bar(x + width, good_counts, width, label='Baik (≥70%)', color='green', alpha=0.7)

plt.xlabel('Karton')
plt.ylabel('Jumlah Telur')
plt.title('Distribusi Kualitas Telur')
plt.xticks(x, carton_names)
plt.legend()
plt.grid(True, alpha=0.3, axis='y')

# Subplot 6: Box plot perbandingan
plt.subplot(2, 3, 6)
data_for_boxplot = [egg_carton1.flatten(), egg_carton2.flatten(), egg_carton3.flatten()]
box_plot = plt.boxplot(data_for_boxplot, labels=carton_names, patch_artist=True)

# Warna box plot
colors_box = ['lightgreen' if i == best_carton_idx else 'lightblue' for i in range(3)]
for patch, color in zip(box_plot['boxes'], colors_box):
    patch.set_facecolor(color)

plt.title('Distribusi Kesegaran Telur')
plt.ylabel('Kesegaran')
plt.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.show()

# Ringkasan untuk copy-paste
print()
print("📋 RINGKASAN UNTUK REFERENSI:")
print("=" * 60)
print(f"Karton 1: Rata-rata {carton1_avg:.3f} ({carton1_avg*100:.1f}%) - {carton1_bad} telur busuk")
print(f"Karton 2: Rata-rata {carton2_avg:.3f} ({carton2_avg*100:.1f}%) - {carton2_bad} telur busuk")
print(f"Karton 3: Rata-rata {carton3_avg:.3f} ({carton3_avg*100:.1f}%) - {carton3_bad} telur busuk")
print()
print(f"🏆 REKOMENDASI: Pilih {carton_names[best_carton_idx]}!")