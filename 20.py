nama = list("IHZA")
huruf_dicari = "A"

nama_terurut = sorted(nama)
print("Array terurut :", nama_terurut)

low = 0
high = len(nama_terurut) - 1
ditemukan = False

while low <= high and not ditemukan:
    mid = (low + high) // 2
    if nama_terurut [mid] == huruf_dicari:
        ditemukan = True
        posisi_terurut = mid

    elif nama_terurut [mid] < huruf_dicari:
        low = mid + 1

    else:
        high = mid - 1

if ditemukan:
    print(f"\n HURUF '{huruf_dicari}' DITEMUKAN!")
    print(f"Di array terurut ada di index ke-{posisi_terurut}")

    posisi_asli = nama.index(huruf_dicari)
    print(f"Di nama 'IHZA' ada di index ke-{posisi_asli}")
    print(f"Jadi huruf ke-{posisi_asli + 1}")

else:
    print(f"\n Huruf'{huruf_dicari}' tidak ditemukan")