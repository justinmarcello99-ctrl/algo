import random
from datetime import datetime

FILE_STRUK = "struk.txt"
FILE_RIWAYAT = "riwayat.txt"

MENU = {
    "makanan": [
        {"nama": "Nasi Goreng", "label": "Nasi Goreng", "harga": 15000},
        {"nama": "Mie Goreng", "label": "Mie Goreng", "harga": 12000},
        {"nama": "Ayam Bakar", "label": "Ayam Bakar", "harga": 20000},
        {"nama": "Kentang Goreng", "label": "Kentang Goreng", "harga": 18000},
    ],
    "minuman": [
        {"nama": "Teh Manis", "label": "Teh Manis", "harga": 5000},
        {"nama": "Kopi", "label": "Kopi", "harga": 7000},
        {"nama": "Jus Jeruk", "label": "Jus Jeruk", "harga": 10000},
        {"nama": "Air Mineral", "label": "Air Mineral", "harga": 3000},
    ],
    "combo": [
        {
            "nama": "Nasi Goreng + Teh Manis",
            "label": "Kombo Spesial (Nasi Goreng + Teh Manis)",
            "harga": 18000,
        },
        {
            "nama": "Mie Goreng + Kopi",
            "label": "Kombo Panas (Mie Goreng + Kopi)",
            "harga": 17000,
        },
        {
            "nama": "Ayam Bakar + Jus Jeruk",
            "label": "Kombo Manis (Ayam Bakar + Jus Jeruk)",
            "harga": 28000,
        },
        {
            "nama": "Kentang Goreng + Air Mineral",
            "label": "Kombo Hebat (Kentang Goreng + Air Mineral)",
            "harga": 20000,
        },
    ],
}

SEMUA_MENU = MENU["makanan"] + MENU["minuman"] + MENU["combo"]


def format_rupiah(nominal):
    return f"Rp {nominal:,}".replace(",", ".")


def is_angka(teks):
    return teks.isascii() and teks.isdigit()


def ambil_id_riwayat():
    id_terpakai = set()
    try:
        with open(FILE_RIWAYAT, "r", encoding="utf-8") as f:
            for baris in f:
                if baris.startswith("ID Pesanan  : "):
                    id_terpakai.add(baris.split(": ", 1)[1].strip())
    except FileNotFoundError:
        pass
    return id_terpakai


def buat_id_pesanan(lama=None):
    id_terpakai = ambil_id_riwayat()
    if lama:
        id_terpakai.add(lama)

    for _ in range(100):
        baru = f"ORD-{random.randint(1000, 9999)}"
        if baru not in id_terpakai:
            return baru

    return f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}"


def hitung_pesanan(orderan):
    total = sum(data["harga"] * data["qty"] for data in orderan.values())
    # Setiap kelipatan Rp 100.000 diskon 5%, maksimal 20%.
    # Jika aturan harus LEBIH DARI Rp 100.000, ganti ke: (total - 1) // 100000 * 5
    diskon = min((total // 100000) * 5, 20) if total > 0 else 0
    potongan = total * diskon // 100
    bayar = total - potongan
    daftar = list(orderan.keys())
    return daftar, total, diskon, potongan, bayar


def tampilkan_ringkasan(orderan, judul, id_pesanan):
    daftar, total, diskon, potongan, bayar = hitung_pesanan(orderan)

    print(f"\n====={judul}=====")
    print(f"ID Pesanan  : {id_pesanan}")
    print("(Setiap kelipatan Rp 100.000 diskon 5%, maks. 20%)")
    for nomor, nama in enumerate(daftar, start=1):
        data = orderan[nama]
        subtotal_item = data["harga"] * data["qty"]
        print(f"{nomor}. {nama} x{data['qty']} - {format_rupiah(subtotal_item)}")

    print("--------------------------")
    if diskon > 0:
        label_diskon = f"Diskon {diskon}%"
        print(f"Subtotal    : {format_rupiah(total)}")
        print(f"{label_diskon:<12}: -{format_rupiah(potongan)}")
    print(f"Total       : {format_rupiah(bayar)}")
    return daftar


def simpan_struk(orderan, id_pesanan, waktu_checkout=None):
    if not orderan:
        with open(FILE_STRUK, "w", encoding="utf-8") as f:
            f.write("Belum ada pesanan.\n")
        return ""

    daftar, total, diskon, potongan, bayar = hitung_pesanan(orderan)

    baris_struk = [
        "===== STRUK CAFE MINANG =====",
        f"ID Pesanan  : {id_pesanan}",
    ]
    if waktu_checkout:
        baris_struk.append(f"Waktu       : {waktu_checkout}")
    baris_struk.append("-----------------------------")

    for nomor, nama in enumerate(daftar, start=1):
        data = orderan[nama]
        baris_struk.append(
            f"{nomor}. {nama} x{data['qty']} - "
            f"{format_rupiah(data['harga'] * data['qty'])}"
        )

    baris_struk.append("-----------------------------")
    if diskon > 0:
        label_diskon = f"Diskon {diskon}%"
        baris_struk.append(f"Subtotal    : {format_rupiah(total)}")
        baris_struk.append(f"{label_diskon:<12}: -{format_rupiah(potongan)}")
    baris_struk.append(f"Total       : {format_rupiah(bayar)}")
    baris_struk.append("=============================")

    isi_struk = "\n".join(baris_struk) + "\n"
    with open(FILE_STRUK, "w", encoding="utf-8") as f:
        f.write(isi_struk)
    return isi_struk


def simpan_riwayat(isi_struk):
    with open(FILE_RIWAYAT, "a", encoding="utf-8") as f:
        f.write(isi_struk)
        f.write("\n")


def tambah_pesanan(orderan, item, id_pesanan):
    nama = item["nama"]
    if nama in orderan:
        if orderan[nama]["qty"] >= 100:
            print("Maksimal 100 porsi per item.")
            return
        orderan[nama]["qty"] += 1
    else:
        orderan[nama] = {"harga": item["harga"], "qty": 1}

    simpan_struk(orderan, id_pesanan)
    print(f"'{nama}' ditambahkan (disimpan ke {FILE_STRUK}).")


def pilih_menu(judul, daftar_item, orderan, id_pesanan):
    while True:
        print(f"\n====={judul}=====")
        for nomor, item in enumerate(daftar_item, start=1):
            print(f"{nomor}. {item['label']} - {format_rupiah(item['harga'])}")
        kembali = len(daftar_item) + 1
        print(f"{kembali}. Kembali ke menu kategori")

        pilihan = input(f"Pilih menu (1-{kembali}): ").strip()
        if not is_angka(pilihan):
            print("Masukkan angka yang valid.")
            continue

        angka = int(pilihan)
        if angka == kembali:
            break
        if 1 <= angka <= len(daftar_item):
            tambah_pesanan(orderan, daftar_item[angka - 1], id_pesanan)
        else:
            print(f"Masukkan angka 1-{kembali}.")


def menu_list(orderan, id_pesanan):
    while True:
        print("\nSetiap kelipatan Rp 100.000 akan mendapatkan diskon 5% (maks. 20%)")
        print("1. Makanan")
        print("2. Minuman")
        print("3. Combo")
        print("4. Tampilkan semua")
        print("5. Kembali ke menu utama")
        menu1 = input("Pilih (1-5): ").strip()

        if not is_angka(menu1) or menu1 not in ["1", "2", "3", "4", "5"]:
            print("Masukkan angka 1-5.")
            continue

        if menu1 == "1":
            pilih_menu("MENU MAKANAN", MENU["makanan"], orderan, id_pesanan)
        elif menu1 == "2":
            pilih_menu("MENU MINUMAN", MENU["minuman"], orderan, id_pesanan)
        elif menu1 == "3":
            pilih_menu("MENU COMBO", MENU["combo"], orderan, id_pesanan)
        elif menu1 == "4":
            pilih_menu("SEMUA MENU", SEMUA_MENU, orderan, id_pesanan)
        elif menu1 == "5":
            break


def menu_pesanan(orderan, id_pesanan):
    while True:
        if not orderan:
            print("\nBelum ada pesanan.")
            break

        daftar = tampilkan_ringkasan(orderan, "PESANAN SAAT INI", id_pesanan)

        pilih = input("Pilih nomor pesanan untuk diedit (0 = kembali): ").strip()
        if pilih == "0":
            break
        if not is_angka(pilih) or not (1 <= int(pilih) <= len(daftar)):
            print("Nomor tidak ada.")
            continue

        nama_dipilih = daftar[int(pilih) - 1]
        baru = input(
            f"Jumlah baru untuk '{nama_dipilih}' (0 = hapus, maks. 100): "
        ).strip()
        if not is_angka(baru) or int(baru) > 100:
            print("Masukkan angka 0-100.")
            continue

        qty_baru = int(baru)
        if qty_baru == 0:
            del orderan[nama_dipilih]
            print(f"'{nama_dipilih}' dihapus dari pesanan.")
        else:
            orderan[nama_dipilih]["qty"] = qty_baru
            print("Pesanan berhasil diubah.")

        simpan_struk(orderan, id_pesanan)


def menu_checkout(orderan, id_pesanan):
    if not orderan:
        print("\nBelum ada pesanan untuk checkout.")
        return id_pesanan

    tampilkan_ringkasan(orderan, "KONFIRMASI CHECKOUT", id_pesanan)

    while True:
        konfirmasi = input("Selesaikan pesanan dan print struk? (Y/N): ").strip().upper()

        if konfirmasi == "N":
            print("Checkout dibatalkan. Kamu masih bisa menambah atau mengedit pesanan.")
            return id_pesanan

        if konfirmasi == "Y":
            waktu_checkout = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            isi_struk = simpan_struk(orderan, id_pesanan, waktu_checkout)
            simpan_riwayat(isi_struk)

            # Print struk lengkap langsung di output Python
            print("\n" + isi_struk, end="")
            print(
                f"Orderan selesai! Struk sudah ditampilkan di atas, "
                f"disimpan ke {FILE_STRUK}, dan diarsipkan ke {FILE_RIWAYAT}."
            )

            orderan.clear()
            id_pesanan_baru = buat_id_pesanan(id_pesanan)
            print(f"Memulai orderan baru (ID berikutnya: {id_pesanan_baru}).")
            return id_pesanan_baru

        print("Masukkan Y atau N.")


def main():
    orderan = {}
    id_pesanan = buat_id_pesanan()

    while True:
        print("\nSELAMAT DATANG DI SELF ORDER CAFE MINANG")
        print("=====MENU=====")
        print("1. List Menu")
        print("2. Pesanan Saat Ini")
        print("3. Checkout (Print Struk)")
        print("4. Exit")
        menu = input("Pilih (1-4): ").strip()

        if not is_angka(menu) or menu not in ["1", "2", "3", "4"]:
            print("Masukkan angka 1-4.")
            continue

        match menu:
            case "1":
                menu_list(orderan, id_pesanan)
            case "2":
                menu_pesanan(orderan, id_pesanan)
            case "3":
                id_pesanan = menu_checkout(orderan, id_pesanan)
            case "4":
                print("Terima kasih telah menggunakan layanan kami.")
                break


if __name__ == "__main__":
    main()
