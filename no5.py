siswa =  []

for i in range (1,6):
    nama = input("Masukkan nama siswa : ")
    nilai = int(input(f"Masukkan nilai {nama} : "))
    siswa .append((nama, nilai))

lulus=[]
tidaklulus=[]

for nama, nilai in siswa:
    if (nilai>=70):
        lulus .append(nama)
    else :
        tidaklulus .append(nama)

print("siswa lulus :", ", ".join(lulus))
print("siswa tidak lulus :", ",".join(tidaklulus))


