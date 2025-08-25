import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

print("💌 DEAR DATA - TRACKING AKTIVITAS HARIAN 💌")
print("=" * 60)
print("Terinspirasi dari buku 'Dear Data' - Mari kita analisis kehidupan sehari-hari!")
print()

# ==========================================
# 1. MOOD TRACKING (1D Array)
# ==========================================
print("🎭 TRACKING #1: MOOD HARIAN")
print("-" * 40)

# Data mood dari skala 1-10 untuk setiap jam bangun (7 AM - 11 PM = 17 jam)
# 1 = sangat buruk, 10 = sangat bahagia
daily_mood = np.array([6, 7, 8, 7, 6, 9, 8, 7, 6, 5, 7, 8, 9, 8, 7, 6, 7])
wake_hours = np.array([7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])

print(f"📊 Data mood per jam (7 AM - 11 PM):")
for hour, mood in zip(wake_hours, daily_mood):
    mood_emoji = "😢" if mood <= 3 else "😐" if mood <= 5 else "🙂" if mood <= 7 else "😊" if mood <= 9 else "🤩"
    print(f"   {hour:2d}:00 → {mood}/10 {mood_emoji}")

print(f"\n📈 Analisis Mood:")
print(f"   Rata-rata mood: {np.mean(daily_mood):.1f}/10")
print(f"   Mood terbaik: {np.max(daily_mood)}/10 (jam {wake_hours[np.argmax(daily_mood)]}:00)")
print(f"   Mood terburuk: {np.min(daily_mood)}/10 (jam {wake_hours[np.argmin(daily_mood)]}:00)")
print(f"   Selisih mood (akhir - awal): {daily_mood[-1] - daily_mood[0]:+d} poin")

# Analisis pola mood
morning_mood = np.mean(daily_mood[:5])  # 7-11 AM
afternoon_mood = np.mean(daily_mood[5:11])  # 12-5 PM  
evening_mood = np.mean(daily_mood[11:])  # 6-11 PM

print(f"\n🕐 Pola mood sepanjang hari:")
print(f"   Pagi (7-11 AM): {morning_mood:.1f}/10")
print(f"   Siang (12-5 PM): {afternoon_mood:.1f}/10")
print(f"   Malam (6-11 PM): {evening_mood:.1f}/10")

best_time = ["Pagi", "Siang", "Malam"][np.argmax([morning_mood, afternoon_mood, evening_mood])]
print(f"   Waktu terbaik: {best_time}")
print()

# ==========================================
# 2. KONSUMSI AIR MINGGUAN (1D Array)
# ==========================================
print("💧 TRACKING #2: KONSUMSI AIR MINGGUAN")
print("-" * 40)

# Data gelas air per hari (Senin - Minggu)
daily_water = np.array([8, 6, 7, 9, 5, 4, 6])
days_of_week = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

print("📊 Data konsumsi air (gelas per hari):")
for day, glasses in zip(days_of_week, daily_water):
    hydration_status = "🏜️" if glasses < 6 else "💧" if glasses < 8 else "🌊"
    print(f"   {day:<8}: {glasses} gelas {hydration_status}")

print(f"\n📈 Analisis Konsumsi Air:")
print(f"   Total air seminggu: {np.sum(daily_water)} gelas")
print(f"   Rata-rata per hari: {np.mean(daily_water):.1f} gelas")
print(f"   Hari terhidrasi: {days_of_week[np.argmax(daily_water)]} ({np.max(daily_water)} gelas)")
print(f"   Hari kurang air: {days_of_week[np.argmin(daily_water)]} ({np.min(daily_water)} gelas)")

# Target 8 gelas per hari
target_glasses = 8
days_meeting_target = np.sum(daily_water >= target_glasses)
print(f"   Hari mencapai target (≥8 gelas): {days_meeting_target}/7 hari")
print(f"   Persentase target tercapai: {(days_meeting_target/7)*100:.1f}%")
print()

# ==========================================
# 3. AKTIVITAS DIGITAL MINGGUAN (2D Array)
# ==========================================
print("📱 TRACKING #3: WAKTU LAYAR HARIAN (2D Array)")
print("-" * 40)

# Data waktu layar dalam menit untuk 4 kategori selama 7 hari
# Baris: [Social Media, Work, Entertainment, Others]
# Kolom: [Sen, Sel, Rab, Kam, Jum, Sab, Min]
screen_time = np.array([
    [45, 60, 30, 50, 80, 120, 90],  # Social Media
    [480, 510, 450, 470, 400, 60, 120],  # Work  
    [30, 45, 60, 40, 90, 180, 150],  # Entertainment
    [20, 25, 15, 30, 40, 50, 45]   # Others
])

activity_categories = ['Social Media', 'Work', 'Entertainment', 'Others']

print("📊 Data waktu layar (menit per hari):")
print("Kategori        ", "  ".join(f"{day[:3]:>6}" for day in days_of_week))
print("-" * 65)
for i, category in enumerate(activity_categories):
    print(f"{category:<15}", "  ".join(f"{screen_time[i,j]:>6}" for j in range(7)))

print(f"\n📈 Analisis Waktu Layar:")

# Total per kategori
total_per_category = np.sum(screen_time, axis=1)
print(f"Total waktu per kategori (menit):")
for category, total in zip(activity_categories, total_per_category):
    hours = total // 60
    minutes = total % 60
    print(f"   {category:<15}: {total:4d} menit ({hours}h {minutes}m)")

# Total per hari
daily_total = np.sum(screen_time, axis=0)
print(f"\nTotal waktu layar per hari:")
for day, total in zip(days_of_week, daily_total):
    hours = total // 60
    minutes = total % 60
    workday_status = "🏢" if day in ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat'] else "🏠"
    print(f"   {day:<8}: {total:4d} menit ({hours}h {minutes}m) {workday_status}")

# Rata-rata dan analisis pola
weekday_avg = np.mean(daily_total[:5])  # Senin-Jumat
weekend_avg = np.mean(daily_total[5:])  # Sabtu-Minggu

print(f"\n📊 Pola penggunaan:")
print(f"   Rata-rata weekday: {weekday_avg:.0f} menit ({weekday_avg//60:.0f}h {weekday_avg%60:.0f}m)")
print(f"   Rata-rata weekend: {weekend_avg:.0f} menit ({weekend_avg//60:.0f}h {weekend_avg%60:.0f}m)")
print(f"   Selisih weekend vs weekday: {weekend_avg - weekday_avg:+.0f} menit")

# Kategori dominan
dominant_category = np.argmax(total_per_category)
print(f"   Aktivitas dominan: {activity_categories[dominant_category]}")
print()

# ==========================================
# 4. TRACKING TIDUR (1D Array)
# ==========================================
print("😴 TRACKING #4: POLA TIDUR MINGGUAN")
print("-" * 40)

# Data jam tidur per malam (dalam jam)
sleep_hours = np.array([7.5, 6.2, 7.8, 6.5, 5.8, 8.5, 9.2])

print("📊 Data jam tidur per malam:")
for day, hours in zip(days_of_week, sleep_hours):
    sleep_quality = "😴" if hours >= 8 else "😪" if hours >= 7 else "🥱" if hours >= 6 else "😵"
    print(f"   {day:<8}: {hours:.1f} jam {sleep_quality}")

print(f"\n📈 Analisis Pola Tidur:")
print(f"   Rata-rata tidur: {np.mean(sleep_hours):.1f} jam/malam")
print(f"   Total tidur seminggu: {np.sum(sleep_hours):.1f} jam")
print(f"   Tidur terlama: {np.max(sleep_hours):.1f} jam ({days_of_week[np.argmax(sleep_hours)]})")
print(f"   Tidur terpendek: {np.min(sleep_hours):.1f} jam ({days_of_week[np.argmin(sleep_hours)]})")

# Rekomendasi tidur 7-9 jam
optimal_nights = np.sum((sleep_hours >= 7) & (sleep_hours <= 9))
print(f"   Malam dengan tidur optimal (7-9 jam): {optimal_nights}/7 malam")

weekday_sleep = np.mean(sleep_hours[:5])
weekend_sleep = np.mean(sleep_hours[5:])
print(f"   Rata-rata tidur weekday: {weekday_sleep:.1f} jam")
print(f"   Rata-rata tidur weekend: {weekend_sleep:.1f} jam")
print(f"   Sleep debt recovery weekend: {weekend_sleep - weekday_sleep:+.1f} jam")
print()

# ==========================================
# VISUALISASI
# ==========================================
print("🎨 MEMBUAT VISUALISASI DATA...")
plt.figure(figsize=(16, 12))

# Plot 1: Mood sepanjang hari
plt.subplot(2, 3, 1)
plt.plot(wake_hours, daily_mood, 'o-', linewidth=2, markersize=8, color='purple')
plt.fill_between(wake_hours, daily_mood, alpha=0.3, color='purple')
plt.title('🎭 Mood Sepanjang Hari')
plt.xlabel('Jam')
plt.ylabel('Mood (1-10)')
plt.grid(True, alpha=0.3)
plt.ylim(0, 10)
plt.xticks(range(7, 24, 2))

# Plot 2: Konsumsi air mingguan
plt.subplot(2, 3, 2)
colors = ['lightcoral' if x < 6 else 'lightblue' if x < 8 else 'lightgreen' for x in daily_water]
bars = plt.bar(days_of_week, daily_water, color=colors, alpha=0.8, edgecolor='black')
plt.axhline(y=8, color='red', linestyle='--', label='Target (8 gelas)')
plt.title('💧 Konsumsi Air Mingguan')
plt.ylabel('Gelas Air')
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3, axis='y')

# Plot 3: Heatmap waktu layar
plt.subplot(2, 3, 3)
im = plt.imshow(screen_time, cmap='YlOrRd', aspect='auto')
plt.colorbar(im, label='Menit')
plt.title('📱 Heatmap Waktu Layar')
plt.xlabel('Hari')
plt.ylabel('Kategori')
plt.xticks(range(7), [day[:3] for day in days_of_week])
plt.yticks(range(4), activity_categories)

# Plot 4: Pola tidur
plt.subplot(2, 3, 4)
colors_sleep = ['red' if x < 6 else 'orange' if x < 7 else 'lightgreen' if x <= 9 else 'blue' 
                for x in sleep_hours]
plt.bar(days_of_week, sleep_hours, color=colors_sleep, alpha=0.8, edgecolor='black')
plt.axhline(y=7, color='green', linestyle='--', alpha=0.7, label='Minimum (7h)')
plt.axhline(y=9, color='blue', linestyle='--', alpha=0.7, label='Maximum (9h)')
plt.title('😴 Pola Tidur Mingguan')
plt.ylabel('Jam Tidur')
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3, axis='y')

# Plot 5: Distribusi aktivitas layar
plt.subplot(2, 3, 5)
plt.pie(total_per_category, labels=activity_categories, autopct='%1.1f%%', 
        colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
plt.title('📊 Distribusi Waktu Layar')

# Plot 6: Korelasi mood vs aktivitas
plt.subplot(2, 3, 6)
# Ambil mood rata-rata per hari (simulasi)
daily_mood_avg = np.array([7.2, 6.8, 7.5, 6.3, 6.9, 7.8, 8.1])  # Simulasi rata-rata mood harian
plt.scatter(daily_total/60, daily_mood_avg, s=100, alpha=0.7, c=range(7), cmap='viridis')
plt.xlabel('Total Screen Time (hours)')
plt.ylabel('Average Mood')
plt.title('🔗 Screen Time vs Mood')
plt.grid(True, alpha=0.3)

# Add day labels
for i, day in enumerate(days_of_week):
    plt.annotate(day[:3], (daily_total[i]/60, daily_mood_avg[i]), 
                xytext=(5, 5), textcoords='offset points', fontsize=8)

plt.tight_layout()
plt.show()

# ==========================================
# KESIMPULAN DAN INSIGHT
# ==========================================
print("💡 INSIGHTS DARI DATA PRIBADI:")
print("=" * 60)

print("🎯 Key Findings:")
print(f"• Mood terbaik terjadi pada jam {wake_hours[np.argmax(daily_mood)]}:00 ({np.max(daily_mood)}/10)")
print(f"• Hidrasi tercapai {(days_meeting_target/7)*100:.0f}% dari target mingguan")
print(f"• Weekend screen time {(weekend_avg - weekday_avg)/60:.1f} jam lebih tinggi dari weekday")
print(f"• Sleep recovery di weekend: +{weekend_sleep - weekday_sleep:.1f} jam")

print(f"\n📈 Rekomendasi:")
if np.mean(daily_water) < 8:
    print("• Tingkatkan konsumsi air, terutama di hari kerja")
if weekend_avg > weekday_avg * 1.2:
    print("• Pertimbangkan digital detox di weekend")
if np.mean(sleep_hours) < 7.5:
    print("• Usahakan tidur 7-9 jam per malam untuk kesehatan optimal")
if afternoon_mood < morning_mood:
    print("• Mood menurun di siang hari - mungkin perlu break lebih sering")

print(f"\n📝 Dear Data Summary:")
print(f"Array 1D cocok untuk: mood per jam, air per hari, tidur per malam")
print(f"Array 2D cocok untuk: screen time (kategori × hari), multi-metric tracking")
print(f"Total data points tracked: {len(daily_mood) + len(daily_water) + screen_time.size + len(sleep_hours)}")

print("\n🌟 Bagikan data Anda dengan #CodedexDearData! 🌟")