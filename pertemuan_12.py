#FUNGSI, kegunaan fungsi adalah untuk mempermudah dalam menulis program, karena kita tidak perlu menulis kode yang sama berulang-ulang. 
# Fungsi dapat dipanggil berkali-kali sesuai kebutuhan.
#ATURAN PENULISAN FUNGSI
# 1. Fungsi harus diawali dengan kata kunci def diikuti dengan nama fungsi
# 2. Nama fungsi harus unik dan menggambarkan tujuan fungsi tersebut
# 3. Fungsi dapat menerima parameter (input) dan mengembalikan nilai (output)
# BADAN FUNGSI
# 1. Badan fungsi adalah kode yang akan dijalankan ketika fungsi dipanggil
# 2. Badan fungsi harus diindentasi (diberi jarak) ke dalam dari kata kunci def
# 3. Badan fungsi dapat berisi pernyataan, ekspresi, dan perintah lainnya
# RETURN (OPTIONAL
# 1. Fungsi dapat mengembalikan nilai menggunakan kata kunci return)

#Fungsi harus didefinisikan sebelum dipanggil, jika tidak maka akan terjadi error.
#namaFungsi(parameter)
#Fungsi tanpa parameter
def welcome():
    print("Selamat datang!")

welcome()

#Fungsi menggunakan parameter/argumen
def welcome(nama):
    print(f"Selamat datang, {nama}!")

welcome("John")
welcome("Jane")

#Membuat fungsi
def helloWorld():
    print("Hello World!")
    print("Kepada Fauzan Zein")
    print("Juga, kepada Faza Biri Biri")

helloWorld()

#Fungsi dengan parameter
def helloWorld(nama):
    print(f"Selamat datang di dunia, {nama}!")

helloWorld("Ucup Gemink")

def tambah(angka1, angka2):
    hasil = angka1 + angka2
    print(f"{angka1} + {angka2} = {hasil}")

tambah(1,8)

def sayHI(list_peserta):
    data_peserta = list_peserta.copy()
    for peserta in data_peserta:
        print(f"Selamat datang, {peserta}!")

kumpulan_mahasiswa = ["Budi", "Tono", "Joko"]

sayHI(kumpulan_mahasiswa)

#Fungsi dengan return
# template fungsi kembalian 
# def nama_fungsi(argumen): 
#     badan fungsi 
#     return output  
#fungsi kuadrat  
def kuadrat(input_angka):   
    output_kuadrat = input_angka ** 2   
    return output_kuadrat  
y = kuadrat(5) 
print(y)  
print(kuadrat(6))  
z = 10 + kuadrat(7) 
print(z)  

def fungsi_tambah(angka_1, angka_2):  
     # fungsi return dengan multi input   
     return angka_1 + angka_2 
 
a = fungsi_tambah(10, 8) 
print(a)

def operasi_matematika(angka_1, angka_2): 
    tambah = angka_1 + angka_2   
    kurang = angka_1 - angka_2   
    kali = angka_1 * angka_2   
    bagi = angka_1 / angka_2    
    
    return tambah,kurang,kali,bagi  

k,l,m,n = operasi_matematika(9,5)  
print(f"Hasil tambah = {k}") 
print(f"Hasil kurang = {l}") 
print(f"Hasil kali = {m}") 
print(f"Hasil bagi = {n}") 

#contoh fungsi dengan return
#variabel lokal adalah variabel yang hanya dapat diakses di dalam fungsi, sedangkan variabel global adalah variabel yang dapat diakses di luar fungsi.
#variabel global dapat diakses di dalam fungsi, tetapi variabel lokal tidak dapat diakses di luar fungsi.

def luasLingkaran(jari_jari):
    phi = 3.14
    luas = phi * jari_jari ** 2
    print(f"Luas lingkaran: {luas}")
    return luas

luas = luasLingkaran(10)
luasAkhir = luas * 2
print(f"Luas akhir: {luasAkhir}")

#default parameter adalah parameter yang memiliki nilai default jika tidak diberikan nilai saat pemanggilan fungsi. 
# Jika nilai diberikan, maka nilai tersebut akan menggantikan nilai default.


