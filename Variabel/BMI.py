# input berat dan tinggi
massa = float ( input ("Masukkan berat badan (kg): "))
height = float ( input ("Masukkan tinggi badan (m): "))

# hitung BMI
bmi = massa / (height ** 2 )

# cetak hasil BMI
print ("BMI Anda adalah: ", bmi)

# interpretasi BMI
if bmi < 18.5:
    print("Kurus (Kurang Berat Badan)" )
elif bmi < 25:
    print("Normal (Sehat)" )
elif bmi < 30:
    print("Gemuk (Kegemukan)" )
else:
    print("Obesitas (Obesitas)" )