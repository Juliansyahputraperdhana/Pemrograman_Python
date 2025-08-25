import random

# Daftar kemungkinan jawaban
answers = [
    "Yes, definitely.",
    "It is certain.",
    "Most likely.",
    "Reply hazy, try again.",
    "Ask again later.",
    "Better not tell you now.",
    "Don't count on it.",
    "My reply is no.",
    "Very doubtful."
]

# Input pertanyaan dari user
question = input("Tanyakan sesuatu pada Magic 8 Ball: ")

# Pilih jawaban acak
num = random.randint(0, 8)
response = answers[num]

# Tampilkan hasil
print("🎱 Magic 8 Ball menjawab:", response)
