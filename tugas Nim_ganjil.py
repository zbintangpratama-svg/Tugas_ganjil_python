while True:
    print("\n=== MENU NIM GANJIL ===")
    print("1. A pangkat B")
    print("2. Hitung daret (1 - 2/3 + 5/8 - 13/21 + ...)")
    print("0. Keluar")

    pilih = int(input("Masukkan pilihan:"))

    # 1. A angkat B

    if pilih == 1:
        a = int(input("Masukkan bilangan:"))
        b = int(input("Masukkan pangkat:"))
        hasil = 1
        for i in range(b):
            hasil *= a

            print(f"Hasil {a} pangkat {b} adalah {hasil}")

    # 2. daret pecahan

    elif pilih == 2:
        n = int(input("Masukkan jumlah N:"))
        a, b = 1, 2
        c, d = 1, 3
        hasil = 0

        for i in range(n):
            nilai = a / c

            if i% 2 == 0:
                hasil += nilai
            else:
                hasil -= nilai

            #update finabocci
            a, b = b, a + b
            c, d = d, c + d

        print("Hasil daret:", hasil)

        #keluar

    elif pilih == 0:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")