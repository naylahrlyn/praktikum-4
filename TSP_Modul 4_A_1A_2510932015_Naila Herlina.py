artis = ["One Ok Rock", "Stray Kids", "Feast", "One Direction", "Kendrick Lamar"]
agency = ["United Talent Agency", "JYP Entertainment", "Rusa Record", "Syco Music", "Wasserman Music"]
asal_negara = ["Jepang", "Korea Selatan", "Indonesia", "Inggris", "USA"]
fee = [150000, 400000, 10000, 1500000, 750000]
hit_single = ["Stand Out Fit In", "Maniac", "Peradaban", "What Make You Beautiful", "Humble"]
XY = 15
durasi = [XY+1, XY+2, XY+3, XY+2, XY+1] 

print("daftar awal band Indonesia World Show!: ")
for i in range(len(artis)):
    print(i+1,")", artis[i], "-", agency[i], "-", asal_negara[i], "-", hit_single[i], "- Biaya tampil:", fee[i], "$", "- Durasi tampil:", durasi[i])

while True:
    print(" ")
    print("apakah anda ingin memperbarui data pada program band Indonesia World Show?")
    print("1. tambah artis atau band dari daftar")
    print("2. hapus artis atau band dari daftar")
    print("3. ubah fee atau durasi kontak artis")
    print("4. hitung total estimasi biaya kontak artis")
    print("5. hitung rata-rata fee seluruh artis")
    print("6. hitung pendapatan bersih setelah pajak")
    print("7. tampilkan daftar artis dan band terbaru")
    print("8. keluar")
    pilih = input("masukkan pilihan (1-8): ")

    if pilih == "1":
        a = input("artis baru: ")
        b = input("agency: ")
        c = input("asal negara: ")
        d = input("hit single: ")
        e = int(input("biaya tampil dalam $: "))
        f = XY + int(input("durasi tampil: "))
        artis.append(a)
        agency.append(b)
        asal_negara.append(c)
        hit_single.append(d)
        fee.append(e)
        durasi.append(f)
        print("artis berhasil ditambahkan.")

    elif pilih == "2":
        print("daftar band Indonesia World Show:")
        for i in range(len(artis)):
            print(i+1,")", artis[i], "-", agency[i], "-", asal_negara[i], "-", hit_single[i], "- Biaya tampil:", fee[i], "$", "- Durasi tampil:", durasi[i])
        
        x = int(input("pilih nomor artis atau band yang akan dihapus: ")) - 1
        if x < 0 or x >= len(artis):
            print("nomor artis tidak valid. Coba lagi.")

        del artis[x]
        del agency[x]
        del asal_negara[x]
        del hit_single[x]
        del fee[x]
        del durasi[x]
        print("artis atau band berhasil dihapus.")

    elif pilih == "3":
        print("daftar band Indonesia World Show:")
        for i in range(len(artis)):
            print(i+1,")", artis[i], "-", agency[i], "-", asal_negara[i], "-", hit_single[i], "- Biaya tampil:", fee[i], "$", "- Durasi tampil:", durasi[i])
        
        x = int(input("pilih nomor artis atau band yang akan diubah fee atau durasi: ")) - 1
        if x < 0 or x >= len(artis):
            print("nomor artis tidak valid. Coba lagi.")

        g = int(input("masukkan fee baru dalam $: "))
        h = XY+ int(input("masukkan durasi tampil baru: "))

        fee[x] = g
        durasi[x] = h
        print("fee dan durasi berhasil diubah.")

    elif pilih == "4":
        total = []
        for i in range(len(fee)):
            total.append(fee[i] * durasi[i])

        total_estimasi = sum(total)
        print("total estimasi biaya kontak artis adalah:", total_estimasi,"$")

    elif pilih == "5":
        rata_rata_fee = sum(fee) / len(fee)
        print("rata-rata fee seluruh artis adalah:", rata_rata_fee,"$")

    elif pilih == "6":
        pendapatan_bersih_sebelum_pajak = sum(fee)
        print("pendapatan bersih sebelum pajak adalah:", pendapatan_bersih_sebelum_pajak,"$")
        
        pendapatan_bersih_setelah_pajak = 0
        for i in range(len(asal_negara)):
            if asal_negara[i] == "Indonesia":
                pajak = fee[i] * 8 / 100

            else:
                pajak = fee[i] * 18 / 100

            pendapatan_bersih_setelah_pajak += (fee[i] - pajak)
        print("pendapatan bersih setelah pajak:",pendapatan_bersih_setelah_pajak,"$")

    elif pilih == "7":
        for i in range(len(artis)):
            print(i+1,")", artis[i], "-", agency[i], "-", asal_negara[i], "-", hit_single[i], "- Biaya tampil:", fee[i], "$", "- Durasi tampil:", durasi[i])

    elif pilih == "8":
        print("terima kasih telah menggunakan program ini!")
        print(" ")
        break

    else:
        print("pilihan tidak valid. silakan coba lagi.") 