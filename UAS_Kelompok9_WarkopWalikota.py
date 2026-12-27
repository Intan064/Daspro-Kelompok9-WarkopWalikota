# SISTEM KASIR WARKOP WALIKOTA
# KELOMPOK 9
# Nurintan Muhidin
# Nurfa Ain Syafitra





# BAGIAN INTAN

daftar_kode = [1, 2, 3, 4]

daftar_nama_menu = [
    "Kopi Susu Gula Aren",
    "Es Teh Tarik",
    "Pisang Epe Cokelat Keju",
    "Jalangkote (isi 3)"
]

daftar_kategori = [
    "Minuman Dingin",
    "Minuman Dingin",
    "Makanan",
    "Makanan"
]

daftar_harga = [15000, 12000, 18000, 10000]

daftar_stok = [10, 8, 5, 12]


def intan_proses_pesanan():
    intan_jumlah_pesanan = [0, 0, 0, 0]
    intan_subtotal = 0
    intan_total_porsi = 0
    intan_ada_es_teh = 0
    intan_selesai_memilih = 0

    print("\n========== MENU WARKOP WALIKOTA ==========")

    for intan_i in range(len(daftar_kode)):
        print(daftar_kode[intan_i], ".", daftar_nama_menu[intan_i],
              "Rp", daftar_harga[intan_i],
              "Stok:", daftar_stok[intan_i])

    print("\nMasukkan kode 0 jika pesanan sudah selesai.")

    while intan_selesai_memilih == 0:
        intan_kode_input = input("\nMasukkan kode menu: ")

        if intan_kode_input.isdecimal():
            intan_kode = int(intan_kode_input)

            if intan_kode == 0:
                intan_selesai_memilih = 1

            elif intan_kode >= 1 and intan_kode <= len(daftar_kode):
                intan_indeks = intan_kode - 1
                intan_sisa_stok = daftar_stok[intan_indeks] - intan_jumlah_pesanan[intan_indeks]

                if intan_sisa_stok > 0:
                    intan_jumlah_input = input("Masukkan jumlah porsi: ")

                    if intan_jumlah_input.isdecimal():
                        intan_jumlah = int(intan_jumlah_input)

                        if intan_jumlah > 0:
                            if intan_jumlah <= intan_sisa_stok:
                                intan_jumlah_pesanan[intan_indeks] = intan_jumlah_pesanan[intan_indeks] + intan_jumlah
                                intan_subtotal = intan_subtotal + (daftar_harga[intan_indeks] * intan_jumlah)
                                intan_total_porsi = intan_total_porsi + intan_jumlah

                                if intan_kode == 2:
                                    intan_ada_es_teh = 1

                                print("Pesanan ditambahkan.")
                                print("Sisa stok yang masih dapat dipesan:",
                                      intan_sisa_stok - intan_jumlah)
                            else:
                                print("Jumlah melebihi stok yang tersedia.")
                        else:
                            print("Jumlah porsi harus lebih dari 0.")
                    else:
                        print("Jumlah harus berupa angka.")
                else:
                    print("Stok menu tersebut sudah habis.")
            else:
                print("Kode menu tidak tersedia.")
        else:
            print("Kode menu harus berupa angka.")

    if intan_total_porsi == 0:
        print("Tidak ada pesanan.")
        return intan_jumlah_pesanan, 0, 0, 0, 0

    print("\n========== RINGKASAN PESANAN ==========")

    for intan_i in range(len(daftar_kode)):
        if intan_jumlah_pesanan[intan_i] > 0:
            print(daftar_nama_menu[intan_i], "x", intan_jumlah_pesanan[intan_i])

     intan_jenis_menu = 0 

    for i in range(len(intan_jumlah_pesanan)):
      if intan_jumlah_pesanan[i] > 0:
        intan_jenis_menu = intan_jenis_menu + 1


    print("Subtotal: Rp", intan_subtotal)
    print("jumlah jenis menu:", intan_jenis_menu)

    intan_konfirmasi = input("Konfirmasi pesanan? (Y/T): ")

    if intan_konfirmasi == "Y" or intan_konfirmasi == "y":
        for intan_i in range(len(daftar_stok)):
            daftar_stok[intan_i] = daftar_stok[intan_i] - intan_jumlah_pesanan[intan_i]

        print("Pesanan dikonfirmasi. Stok berhasil diperbarui.")
        return intan_jumlah_pesanan, intan_subtotal, intan_total_porsi, intan_ada_es_teh, 1

    else:
        print("Pesanan dibatalkan. Stok tidak berubah.")
        return intan_jumlah_pesanan, 0, 0, 0, 0


def intan_cek_voucher(intan_kode_voucher):
    if len(intan_kode_voucher) == 8:
        if intan_kode_voucher[3] in "13579" and intan_kode_voucher[4] in "13579":
            return True

    return False


def intan_cetak_struk(intan_jumlah_pesanan, intan_subtotal,
                      intan_diskon_khusus, intan_diskon_voucher,
                      intan_pajak, intan_total_bayar):

    print("\n========== STRUK WARKOP WALIKOTA ==========")

    for intan_i in range(len(daftar_kode)):
        if intan_jumlah_pesanan[intan_i] > 0:
            print(daftar_nama_menu[intan_i],
                  "x", intan_jumlah_pesanan[intan_i],
                  "= Rp", daftar_harga[intan_i] * intan_jumlah_pesanan[intan_i])

    print("-------------------------------------------")
    print("Subtotal          : Rp", intan_subtotal)
    print("Diskon khusus     : Rp", intan_diskon_khusus)
    print("Diskon voucher    : Rp", intan_diskon_voucher)
    print("Pajak             : Rp", intan_pajak)
    print("-------------------------------------------")
    print("TOTAL BAYAR       : Rp", intan_total_bayar)
    print("===========================================")

    with open("laporan_warkop_walikota.txt", "a") as intan_file:
        intan_file.write("========== TRANSAKSI WARKOP ==========\n")

        for intan_i in range(len(daftar_kode)):
            if intan_jumlah_pesanan[intan_i] > 0:
                intan_file.write(
                    daftar_nama_menu[intan_i] +
                    " x " + str(intan_jumlah_pesanan[intan_i]) +
                    " = Rp " +
                    str(daftar_harga[intan_i] * intan_jumlah_pesanan[intan_i]) +
                    "\n"
                )

        intan_file.write("Subtotal: Rp " + str(intan_subtotal) + "\n")
        intan_file.write("Diskon khusus: Rp " + str(intan_diskon_khusus) + "\n")
        intan_file.write("Diskon voucher: Rp " + str(intan_diskon_voucher) + "\n")
        intan_file.write("Pajak: Rp " + str(intan_pajak) + "\n")
        intan_file.write("TOTAL_ANGKA: " + str(intan_total_bayar) + "\n")
        intan_file.write("=====================================\n\n")

    print("Transaksi berhasil disimpan ke laporan.")



# BAGIAN NONA

def nona_hitung_diskon_pajak(nona_subtotal, nona_voucher_valid, nona_ada_es_teh):
    nona_diskon_khusus = (nona_subtotal // 35000) * 5000
    if nona_voucher_valid:
        nona_diskon_voucher = 5000
    else:
        nona_diskon_voucher = 0

    nona_dasar_pajak = nona_subtotal - nona_diskon_khusus - nona_diskon_voucher

    if nona_dasar_pajak < 0:
        nona_dasar_pajak = 0

    nona_pajak_awal = int(nona_dasar_pajak * 8 / 100)
    if nona_ada_es_teh == 1:
        nona_pajak = int(nona_pajak_awal * 50 / 100)
    else:
        nona_pajak = nona_pajak_awal
    nona_total_bayar = nona_dasar_pajak + nona_pajak

    return (
        nona_diskon_khusus,
        nona_diskon_voucher,
        nona_pajak,
        nona_total_bayar
    )
    

def nona_tutup_kasir():
    print("\n========== LAPORAN PENDAPATAN ==========")

    nona_total_pendapatan = 0
    nona_jumlah_transaksi = 0

    with open("laporan_warkop_walikota.txt", "a") as nona_file:
        pass

    with open("laporan_warkop_walikota.txt", "r") as nona_file:
        nona_baris = nona_file.readlines()

    for nona_teks in nona_baris:
        if nona_teks.startswith("TOTAL_ANGKA:"):
            nona_angka = nona_teks.split(":")
            nona_nilai = nona_angka[1].strip()

            if nona_nilai.isdecimal():
                nona_total_pendapatan += int(nona_nilai)
                nona_jumlah_transaksi += 1

    print("Jumlah transaksi  :", nona_jumlah_transaksi)
    print("Total pendapatan  : Rp", nona_total_pendapatan)
    print("========================================")


def nona_program_kasir():
    nona_pilihan = ""

    print("========================================")
    print("       SISTEM KASIR WARKOP WALIKOTA")
    print("              KELOMPOK 9")
    print("========================================")

    while nona_pilihan != "2":
        print("\n========== MENU UTAMA ==========")
        print("1. Transaksi Baru")
        print("2. Tutup Kasir")
        print("3. lihat daftar menu")

        nona_pilihan = input("Pilih menu: ")

        if nona_pilihan == "1":
            (nona_jumlah_pesanan, nona_subtotal, nona_total_porsi,
             nona_ada_es_teh, nona_status) = intan_proses_pesanan()

            if nona_status == 1:
                nona_kode_voucher = input(
                    "Masukkan kode voucher (kosongkan jika tidak ada): "
                )
                nona_voucher_valid = intan_cek_voucher(nona_kode_voucher)

                if nona_voucher_valid == True:
                    print("Voucher berhasil digunakan.")
                else:
                    print("Voucher tidak valid atau tidak digunakan.")

                (nona_diskon_khusus, nona_diskon_voucher,
                 nona_pajak, nona_total_bayar) = nona_hitung_diskon_pajak(
                    nona_subtotal,
                    nona_voucher_valid,
                    nona_ada_es_teh
                )

                intan_cetak_struk(
                    nona_jumlah_pesanan,
                    nona_subtotal,
                    nona_diskon_khusus,
                    nona_diskon_voucher,
                    nona_pajak,
                    nona_total_bayar
                )

        elif nona_pilihan == "2":
            nona_tutup_kasir()
            print("Kasir berhasil ditutup.")

        elif nona_pilihan == "3":
          print("\n========== DAFTAR MENU ==========")
          for i in range(len(daftar_kode)):
            print(daftar_kode[i],daftar_nama_menu[i],
                  "Rp", daftar_harga[i],
                  "Stok:",daftar_stok[i])

        else:
            print("Pilihan tidak tersedia.")


nona_program_kasir()
