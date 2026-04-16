# ============================================================
# SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER/LAPTOP
# ============================================================

knowledge_base = {
    "RAM Rusak": {
        "gejala": [
            "blue_screen",
            "komputer_restart_sendiri",
            "aplikasi_crash",
            "muncul_pesan_memori_tidak_cukup",
            "bunyi_beep_saat_booting"
        ],
        "min_cocok": 2,
        "solusi": (
            "Lepas dan pasang kembali RAM, bersihkan pin dengan penghapus karet.\n"
            "Coba tes RAM satu per satu (jika ada lebih dari 1 keping).\n"
            "Jika masih bermasalah, ganti RAM dengan yang baru."
        )
    },
    "Overheat (Prosesor)": {
        "gejala": [
            "komputer_terasa_sangat_panas",
            "komputer_restart_sendiri",
            "kipas_berputar_sangat_kencang",
            "komputer_sangat_lemot_atau_hang",
            "blue_screen"
        ],
        "min_cocok": 2,
        "solusi": (
            "Bersihkan debu di heatsink dan kipas CPU menggunakan kuas atau blower.\n"
            "Ganti thermal paste pada prosesor.\n"
            "Pastikan ventilasi casing tidak terhalang.\n"
            "Tambahkan kipas casing (case fan) jika perlu."
        )
    },
    "Hardisk Corrupt": {
        "gejala": [
            "komputer_sangat_lemot_atau_hang",
            "file_tiba_tiba_hilang_atau_korup",
            "bunyi_beep_saat_booting",
            "blue_screen",
            "booting_sangat_lama"
        ],
        "min_cocok": 2,
        "solusi": (
            "Jalankan perintah: chkdsk /f /r di Command Prompt (sebagai Administrator).\n"
            "Segera backup data penting ke media lain.\n"
            "Jika banyak bad sector, ganti hardisk — pertimbangkan beralih ke SSD."
        )
    },
    "VGA / GPU Bermasalah": {
        "gejala": [
            "layar_berkedip_atau_ada_artefak_visual",
            "layar_blank_tidak_ada_tampilan",
            "blue_screen",
            "game_sering_crash_atau_grafis_buruk",
            "resolusi_berubah_sendiri"
        ],
        "min_cocok": 2,
        "solusi": (
            "Update atau reinstall driver VGA dari situs resmi produsen.\n"
            "Lepas dan pasang ulang kartu VGA, bersihkan pin dengan penghapus.\n"
            "Pastikan konektor daya PCIe (6-pin/8-pin) terpasang dengan benar.\n"
            "Jika VGA onboard, coba gunakan slot PCIe eksternal."
        )
    },
    "Power Supply (PSU) Lemah": {
        "gejala": [
            "komputer_mati_tiba_tiba_tanpa_peringatan",
            "komputer_restart_sendiri",
            "perangkat_usb_tidak_terdeteksi",
            "komputer_terasa_sangat_panas",
            "bunyi_beep_saat_booting"
        ],
        "min_cocok": 2,
        "solusi": (
            "Periksa semua kabel power dan konektor dari PSU ke komponen.\n"
            "Hitung total watt kebutuhan komponen dan bandingkan dengan kapasitas PSU.\n"
            "Jika PSU sudah tua (>5 tahun) atau underpower, segera ganti dengan PSU baru."
        )
    },
    "Motherboard Rusak": {
        "gejala": [
            "bunyi_beep_saat_booting",
            "komputer_tidak_menyala_sama_sekali",
            "perangkat_usb_tidak_terdeteksi",
            "blue_screen",
            "komputer_restart_sendiri"
        ],
        "min_cocok": 3,
        "solusi": (
            "Reset BIOS dengan melepas baterai CMOS selama 10 menit lalu pasang kembali.\n"
            "Periksa kapasitor di motherboard — jika ada yang menggembung/bocor, perlu diganti.\n"
            "Jika kerusakan parah, bawa ke teknisi berpengalaman atau pertimbangkan ganti motherboard."
        )
    }
}

daftar_pertanyaan = {
    "blue_screen":                      "Apakah layar sering menampilkan layar biru (Blue Screen / BSOD)?",
    "komputer_restart_sendiri":         "Apakah komputer/laptop sering restart sendiri tiba-tiba?",
    "aplikasi_crash":                   "Apakah aplikasi sering crash atau 'Not Responding'?",
    "muncul_pesan_memori_tidak_cukup":  "Apakah muncul pesan error 'memori tidak cukup' atau 'out of memory'?",
    "bunyi_beep_saat_booting":          "Apakah terdengar bunyi beep (bip) saat komputer dinyalakan?",
    "komputer_terasa_sangat_panas":     "Apakah komputer/laptop terasa sangat panas saat digunakan?",
    "kipas_berputar_sangat_kencang":    "Apakah kipas berputar sangat kencang dan berisik?",
    "komputer_sangat_lemot_atau_hang":  "Apakah komputer sangat lemot atau sering hang (macet)?",
    "file_tiba_tiba_hilang_atau_korup": "Apakah ada file yang tiba-tiba hilang atau tidak bisa dibuka (corrupt)?",
    "booting_sangat_lama":              "Apakah proses booting (menyala) membutuhkan waktu sangat lama?",
    "layar_berkedip_atau_ada_artefak_visual": "Apakah layar berkedip atau muncul kotak/garis aneh (artefak visual)?",
    "layar_blank_tidak_ada_tampilan":   "Apakah layar menjadi blank/hitam dan tidak ada tampilan?",
    "game_sering_crash_atau_grafis_buruk": "Apakah game sering crash atau kualitas grafis menurun drastis?",
    "resolusi_berubah_sendiri":         "Apakah resolusi layar berubah sendiri atau tidak bisa diatur normal?",
    "komputer_mati_tiba_tiba_tanpa_peringatan": "Apakah komputer mati tiba-tiba tanpa peringatan apapun?",
    "perangkat_usb_tidak_terdeteksi":   "Apakah perangkat USB (flashdisk, mouse, dll.) sering tidak terdeteksi?",
    "komputer_tidak_menyala_sama_sekali": "Apakah komputer sama sekali tidak menyala walau sudah ditekan tombol power?",
}

def jalankan_mesin_inferensi(gejala_user: set) -> list:
    """
    Mencocokkan gejala user dengan setiap kerusakan di knowledge base.
    Mengembalikan list kerusakan yang cocok, diurutkan dari paling banyak cocok.
    """
    hasil = []

    for nama_kerusakan, data in knowledge_base.items():
        gejala_cocok = [g for g in data["gejala"] if g in gejala_user]
        jumlah_cocok = len(gejala_cocok)

        if jumlah_cocok >= data["min_cocok"]:
            persentase = round((jumlah_cocok / len(data["gejala"])) * 100)
            hasil.append({
                "nama":       nama_kerusakan,
                "cocok":      jumlah_cocok,
                "total":      len(data["gejala"]),
                "persen":     persentase,
                "solusi":     data["solusi"],
                "gejala_cocok": gejala_cocok
            })

    hasil.sort(key=lambda x: x["cocok"], reverse=True)
    return hasil


def tanya_gejala(kode: str, pertanyaan: str, gejala_user: set):
    """Menampilkan pertanyaan dan menambahkan gejala ke set jika user menjawab 'y'."""
    while True:
        jawaban = input(f"  {pertanyaan} (y/t): ").strip().lower()
        if jawaban == 'y':
            gejala_user.add(kode)
            break
        elif jawaban == 't':
            break
        else:
            print("  -> Masukkan 'y' untuk Ya atau 't' untuk Tidak.")


def tampil_hasil(hasil: list):
    """Menampilkan hasil diagnosa ke layar."""
    print("\n" + "=" * 30)
    print("  HASIL DIAGNOSA")
    print("=" * 30)

    if not hasil:
        print("\n  [!] Tidak terdeteksi kerusakan yang sesuai.")
        print("      Kemungkinan gejala yang dipilih belum cukup,")
        print("      atau kerusakan belum ada di knowledge base.")
        print("      Disarankan untuk membawa ke teknisi komputer.")
        return

    for i, item in enumerate(hasil):
        label = ">>> DIAGNOSA UTAMA" if i == 0 else f"    Kemungkinan #{i + 1}"
        print(f"\n  {label} ({item['persen']}% cocok)")
        print(f"  Kerusakan  : {item['nama']}")
        print(f"  Cocok      : {item['cocok']} dari {item['total']} gejala")
        print(f"  Gejala     :")
        for g in item["gejala_cocok"]:
            print(f"               - {daftar_pertanyaan.get(g, g)}")
        print(f"\n  Solusi Singkat:")
        for baris in item["solusi"].split("\n"):
            print(f"    -> {baris}")
        print()

    print("=" * 60)


def main():
    print("\n" + "=" * 60)
    print("   SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER/LAPTOP")
    print("=" * 60)
    print("\n  Jawab setiap pertanyaan berikut dengan:")
    print("  'y' untuk Ya  |  't' untuk Tidak\n")

    gejala_user = set()

    for kode, pertanyaan in daftar_pertanyaan.items():
        tanya_gejala(kode, pertanyaan, gejala_user)

    print("\n  Menganalisis gejala...")
    hasil = jalankan_mesin_inferensi(gejala_user)

    tampil_hasil(hasil)

if __name__ == "__main__":
    main()