#Buatlah program dengan input dan fungsi untuk menghitung: 
# a. Luas persegi panjang b. Volume persegi panjang c. Luas lingkaran d. Volume bola


import math


def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

print("Luas Persegi Panjang:", luas_persegi_panjang(10, 5))

def volume_persegi_panjang(panjang, lebar, tinggi):
    return panjang * lebar * tinggi

print("Volume Persegi Panjang:", volume_persegi_panjang(10, 5, 3))

def luas_lingkaran(jari_jari):
    return math.pi * jari_jari**2

print("Luas Lingkaran:", luas_lingkaran(7))

def volume_bola(jari_jari):
    return (4/3) * math.pi * jari_jari**3

print("Volume Bola:", volume_bola(7))
