# Fungsi untuk mengevaluasi nilai siswa
def evaluasi(nilai):
    if nilai >= 75:
        if 80 <= nilai <= 90:  # comparison chaining
            return "Baik"
        else:
            return "Lulus"
    else:
        return "Tidak Lulus"


# Data siswa dari beberapa kelas
kelas_sekolah = [
    [  # Kelas 9A
        {"nama": "Andi", "nilai": 85},
        {"nama": "Budi", "nilai": 72}
    ],
    [  # Kelas 9B
        {"nama": "Citra", "nilai": 90},
        {"nama": "Dina", "nilai": 78}
    ]
]

# List untuk menyimpan siswa yang lulus
semua_lulus = []

# Loop untuk menampilkan hasil evaluasi
for kelas in kelas_sekolah:  # loop tiap kelas
    for siswa in kelas:      # loop tiap siswa di kelas
        hasil = evaluasi(siswa["nilai"])
        print(f"{siswa['nama']} → {hasil}")
        if hasil != "Tidak Lulus":
            semua_lulus.append(siswa["nama"])

print("\nSiswa yang lulus:", semua_lulus)
