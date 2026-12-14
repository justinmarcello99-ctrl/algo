orderan = [] #menyimpan pesanan



while True:
    # menunjukan screen pertama
    print("SELAMAT DATANG DI SELF ORDER CAFE MINANG")
    print("=====MENU=====")
    print("1. List Menu")
    print("2. Pesanan Saat Ini")
    print("3. Checkout")
    print("4. Exit")
    menu=input("Pilih (1-4): ")

    if(menu.isnumeric() == False):
        print("Masukkan Angka: ")
        continue
    if menu not in ["1", "2", "3", "4"]:
        print("Masukkan Angka 1-4: ")
        continue

    match menu:
        case "1":
            menu1 = input("Setiap kelipatan 100.000 pelanggan akan mendapatkan diskon 5% dengan maksimal diskon 20%\n1. Makanan\n2. Minuman\n3. combo\n4. Tampilkan semua\nPilih (1-4): ")
            if(menu1.isnumeric() == False):
                print("Masukkan Angka: ")
                continue
            # makanan
            if menu1 == "1":
                while True:
                    print("=====MENU MAKANAN=====")
                    print("1. Nasi Goreng - Rp 15.000")
                    print("2. Mie Goreng - Rp 12.000")
                    print("3. Ayam Bakar - Rp 20.000")
                    print("4. Kentang goreng - Rp 18.000")
                    print("5. Kembali ke menu utama ")
                    menu_makanan = input("Pilih menu makanan (1-5): ")
                    if(menu_makanan.isnumeric() == False):
                        print("Masukkan Angka: ")
                        continue
                    if menu_makanan == "1":
                        orderan.append("Nasi Goreng - Rp 15.000")
                    elif menu_makanan == "2":
                        orderan.append("Mie Goreng - Rp 12.000")
                    elif menu_makanan == "3":
                        orderan.append("Ayam Bakar - Rp 20.000")
                    elif menu_makanan == "4":
                        orderan.append("Kentang goreng - Rp 18.000")
                    elif menu_makanan == "5":
                        break
                

            # minuman
            if menu1 == "2":
                while True:
                    print("=====MENU MINUMAN=====")
                    print("1. Teh Manis - Rp 5.000")
                    print("2. Kopi - Rp 7.000")
                    print("3. Jus Jeruk - Rp 10.000")
                    print("4. Air Mineral - Rp 3.000")
                    print("5. Kembali ke menu utama ")
                    menu_minuman = input("Pilih menu minuman (1-5): ")
                    if(menu_minuman.isnumeric() == False):
                        print("Masukkan Angka: ")
                        continue
                    if menu_minuman == "1":
                        orderan.append("Teh Manis - Rp 5.000")
                    elif menu_minuman == "2":
                        orderan.append("Kopi - Rp 7.000")
                    elif menu_minuman == "3":
                        orderan.append("Jus Jeruk - Rp 10.000")
                    elif menu_minuman == "4":
                        orderan.append("Air Mineral - Rp 3.000")
                    elif menu_minuman == "5":
                        break

            # combo
            if menu1 == "3":
                while True:
                    print("=====MENU COMBO=====")
                    print("1. Kombo spesial (Nasi Goreng + Teh Manis) - Rp 18.000")
                    print("2. Kombo panas (Mie Goreng + Kopi) - Rp 17.000")
                    print("3. Kombo manis (Ayam Bakar + Jus Jeruk) - Rp 28.000")
                    print("4. kombo hebat (Kentang Goreng + Air Mineral) - Rp 20.000")
                    print("5. Kembali ke menu utama ")
                    menu_combo = input("Pilih menu combo (1-5): ")
                    if(menu_combo.isnumeric() == False):
                        print("Masukkan Angka: ")
                        continue
                    if menu_combo == "1":
                        orderan.append("Nasi Goreng + Teh Manis - Rp 18.000")
                    elif menu_combo == "2":
                        orderan.append("Mie Goreng + Kopi - Rp 17.000")
                    elif menu_combo == "3":
                        orderan.append("Ayam Bakar + Jus Jeruk - Rp 28.000")
                    elif menu_combo == "4":
                        orderan.append("Kentang Goreng + Air Mineral - Rp 20.000")
                    elif menu_combo == "5":
                        break

                # tampilkan semua menu
            if menu1 == "4":
                while True:
                    print("=====SEMUA MENU=====")
                    print("1. Nasi Goreng - Rp 15.000")
                    print("2. Mie Goreng - Rp 12.000")
                    print("3. Ayam Bakar - Rp 20.000")
                    print("4. Kentang goreng - Rp 18.000")
                    print("5. Teh Manis - Rp 5.000")
                    print("6. Kopi - Rp 7.000")
                    print("7. Jus Jeruk - Rp 10.000")
                    print("8. Air Mineral - Rp 3.000")
                    print("9. Nasi Goreng + Teh Manis - Rp 18.000")
                    print("10. Mie Goreng + Kopi - Rp 17.000")
                    print("11. Ayam Bakar + Jus Jeruk - Rp 28.000")
                    print("12. Kentang Goreng + Air Mineral - Rp 20.000")
                    print("13. Kembali ke menu utama ")
                    menu_semua = input("Pilih menu (1-13): ")
                    if(menu_semua.isnumeric() == False):
                        print("Masukkan Angka: ")
                        continue
                    if menu_semua == "1":
                        orderan.append("Nasi Goreng - Rp 15.000")
                    elif menu_semua == "2":
                        orderan.append("Mie Goreng - Rp 12.000")
                    elif menu_semua == "3":
                        orderan.append("Ayam Bakar - Rp 20.000")
                    elif menu_semua == "4":
                        orderan.append("Kentang goreng - Rp 18.000")
                    elif menu_semua == "5":
                        orderan.append("Teh Manis - Rp 5.000")
                    elif menu_semua == "6":
                        orderan.append("Kopi - Rp 7.000")
                    elif menu_semua == "7":
                        orderan.append("Jus Jeruk - Rp 10.000")
                    elif menu_semua == "8":
                        orderan.append("Air Mineral - Rp 3.000")
                    elif menu_semua == "9":
                        orderan.append("Nasi Goreng + Teh Manis - Rp 18.000")
                    elif menu_semua == "10":
                        orderan.append("Mie Goreng + Kopi - Rp 17.000")
                    elif menu_semua == "11":
                        orderan.append("Ayam Bakar + Jus Jeruk - Rp 28.000")
                    elif menu_semua == "12":
                        orderan.append("Kentang Goreng + Air Mineral - Rp 20.000")
                    elif menu_semua == "13":
                        break

        case "2":
            while True:
                if len(orderan) == 0:
                    print("Belum ada pesanan.")
                    break

                jumlah = {} #menyimpan jumlah pesanan per item
                total = 0
                for item in orderan:
                    harga = item.split(" - Rp ")[1]
                    total += int(harga.replace(".", ""))
                    jumlah[item] = jumlah.get(item, 0) + 1

                diskon = min((total - 1) // 100000 * 5, 20)
                potongan = total * diskon // 100
                bayar = total - potongan

                print("=====PESANAN SAAT INI=====")
                print("(lebih dari 100rb diskon 5%, lebih dari 200rb diskon 10%, maks. 20%)")
                daftar = list(jumlah)   # daftar menu tanpa duplikat
                for nomor, item in enumerate(daftar, start=1):
                    nama = item.split(" - Rp ")[0]
                    print(f"{nomor}. {nama} - {jumlah[item]}")

                print("--------------------------")
                if diskon > 0:
                    print(f"Subtotal: Rp {total:,}".replace(",", "."))
                    print(f"Diskon {diskon}%: -Rp {potongan:,}".replace(",", "."))
                print(f"Total: Rp {bayar:,}".replace(",", "."))

                # edit pesanan
                pilih = input("Pilih nomor pesanan untuk diedit (0 = kembali): ")
                if pilih == "0":
                    break
                if not pilih.isdecimal() or not 1 <= int(pilih) <= len(daftar):
                    print("Nomor tidak ada.")
                    continue

                dipilih = daftar[int(pilih) - 1]
                baru = input("Jumlah baru (0 = hapus, maks. 100): ")
                if not baru.isdecimal() or int(baru) > 100:
                    print("Masukkan angka 0-100.")
                    continue

                # susun ulang isi orderan sesuai jumlah baru
                jumlah[dipilih] = int(baru)
                orderan.clear()
                for item, qty in jumlah.items():
                    orderan += [item] * qty

                print("Pesanan berhasil diubah.")

        # case "3":


        case "4":
            print("Terima kasih telah menggunakan layanan kami.")
            break
