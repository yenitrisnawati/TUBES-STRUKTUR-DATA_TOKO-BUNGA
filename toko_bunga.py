"""Toko Bunga YENAPUT - simulasi pesanan buket.

Semua struktur data dibuat sendiri dengan node dan pointer
(tanpa list, dict, atau deque bawaan Python).
"""
from datetime import date, timedelta

JATAH_PER_HARI = 3

MODAL_AWAL = 100000
HARGA_BELI = 3000  # harga beli stok per tangkai

# ---------- Pilihan untuk pesanan custom ----------
WARNA = ("Merah", "Pink", "Putih", "Kuning", "Ungu")
UKURAN = ("Kecil", "Sedang", "Besar")
SUSUNAN = ("Bulat", "Kipas", "Memanjang")

def warna_bunga(nama):
    """Pilihan warna yang masuk akal untuk tiap jenis bunga."""
    nama = nama.lower()
    if nama == "matahari":
        return ("Kuning",)
    if nama == "mawar":
        return ("Merah", "Pink", "Putih", "Kuning")
    if nama == "lili":
        return ("Putih", "Pink", "Kuning")
    if nama == "baby breath":
        return ("Putih", "Pink")
    return WARNA

def maks_tangkai(ukuran):
    if ukuran == "Kecil":
        return 5
    if ukuran == "Sedang":
        return 10
    return 20


def harga_custom(isi, ukuran):
    """Rp7.000 per tangkai ditambah biaya bungkus sesuai ukuran."""
    bungkus = 10000
    if ukuran == "Sedang":
        bungkus = 20000
    elif ukuran == "Besar":
        bungkus = 30000
    return isi.total() * 7000 + bungkus


# ---------- Singly linked list: stok bunga ----------
class Stok:
    def __init__(self, nama, jumlah):
        self.nama = nama
        self.jumlah = jumlah
        self.next = None


class DaftarStok:
    def __init__(self):
        self.head = None

    def tambah(self, nama, jumlah):
        baru = Stok(nama, jumlah)
        if self.head is None:
            self.head = baru
            return
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = baru

    def cari(self, nama):
        p = self.head
        while p is not None and p.nama.lower() != nama.lower():
            p = p.next
        return p

    def tampil(self):
        p = self.head
        while p is not None:
            print(f"  - {p.nama}: {p.jumlah} tangkai")
            p = p.next


# ---------- Child list: bunga dan jumlah ----------
class Bunga:
    def __init__(self, nama, jumlah, warna=""):
        self.nama = nama
        self.jumlah = jumlah
        self.warna = warna  # kosong untuk buket dari resep
        self.next = None


class DaftarBunga:
    """Dipakai untuk isi resep dan isi rangkaian."""

    def __init__(self):
        self.head = None

    def cari(self, nama, warna=None):
        """warna=None berarti warna apa saja."""
        p = self.head
        while p is not None:
            if (p.nama.lower() == nama.lower()
                    and (warna is None or p.warna == warna)):
                return p
            p = p.next
        return None

    def tambah(self, nama, jumlah, warna=""):
        ada = self.cari(nama, warna)
        if ada is not None:
            ada.jumlah += jumlah
            return
        baru = Bunga(nama, jumlah, warna)
        if self.head is None:
            self.head = baru
            return
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = baru

    def kurangi(self, nama, jumlah, warna=""):
        """Kurangi jumlah bunga; node dihapus jika habis."""
        sebelum, p = None, self.head
        while p is not None and not (p.nama.lower() == nama.lower()
                                     and p.warna == warna):
            sebelum, p = p, p.next
        if p is None:
            return
        p.jumlah -= jumlah
        if p.jumlah <= 0:
            if sebelum is None:
                self.head = p.next
            else:
                sebelum.next = p.next

    def total(self, nama=None):
        """Jumlah tangkai, semua bunga atau satu jenis saja."""
        n, p = 0, self.head
        while p is not None:
            if nama is None or p.nama.lower() == nama.lower():
                n += p.jumlah
            p = p.next
        return n

    def hitung(self):
        n, p = 0, self.head
        while p is not None:
            n, p = n + 1, p.next
        return n

    def sama_dengan(self, lain):
        if self.hitung() != lain.hitung():
            return False
        p = self.head
        while p is not None:
            q = lain.cari(p.nama, p.warna)
            if q is None or q.jumlah != p.jumlah:
                return False
            p = p.next
        return True

    def teks(self):
        if self.head is None:
            return "(kosong)"
        hasil, p = "", self.head
        while p is not None:
            nama = f"{p.nama} {p.warna}" if p.warna else p.nama
            hasil += f"{nama} x{p.jumlah}"
            if p.next is not None:
                hasil += ", "
            p = p.next
        return hasil


# ---------- Stack: riwayat pilihan bunga (untuk undo) ----------
class Pilihan:
    def __init__(self, nama, jumlah, warna):
        self.nama = nama
        self.jumlah = jumlah
        self.warna = warna
        self.next = None


class Riwayat:
    def __init__(self):
        self.top = None

    def push(self, nama, jumlah, warna):
        baru = Pilihan(nama, jumlah, warna)
        baru.next = self.top
        self.top = baru

    def pop(self):
        keluar = self.top
        if keluar is not None:
            self.top = keluar.next
        return keluar


# ---------- Multi linked list: resep (parent) -> bunga (child) ----------
class Resep:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga
        self.isi = DaftarBunga()
        self.next = None


class DaftarResep:
    def __init__(self):
        self.head = None

    def cari(self, nama):
        p = self.head
        while p is not None and p.nama.lower() != nama.lower():
            p = p.next
        return p

    def tambah(self, resep):
        if self.head is None:
            self.head = resep
            return
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = resep

    def hapus(self, resep):
        if self.head is resep:
            self.head = resep.next
            return
        p = self.head
        while p is not None and p.next is not resep:
            p = p.next
        if p is not None:
            p.next = resep.next

    def tampil(self):
        if self.head is None:
            print("Belum ada resep.")
        p = self.head
        while p is not None:
            print(f"  {p.nama} (Rp{p.harga}): {p.isi.teks()}")
            p = p.next


# ---------- Queue: antrean pesanan ----------
class Pesanan:
    def __init__(self, nomor, pelanggan, resep):
        self.nomor = nomor
        self.pelanggan = pelanggan
        self.resep = resep
        self.rangkaian = DaftarBunga()
        self.riwayat = Riwayat()
        self.salah = 0
        # Permintaan pelanggan (hanya untuk pesanan custom)
        self.ukuran = ""
        self.susunan = ""
        # Pilihan florist saat merangkai
        self.ukuran_dipilih = ""
        self.susunan_dipilih = ""
        # PO: tanggal ambil dan tanggal jadi (nomor hari di toko)
        self.hari_pesan = 1
        self.hari_ambil = 1
        self.hari_jadi = 1
        self.struk = ""
        self.next = None

    def custom(self):
        return self.ukuran != ""

    def permintaan(self):
        teks = self.resep.isi.teks()
        if self.custom():
            teks += f" | ukuran {self.ukuran}, susunan {self.susunan}"
        return teks


class Antrean:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, pesanan):
        if self.head is None:
            self.head = self.tail = pesanan
        else:
            self.tail.next = pesanan
            self.tail = pesanan

    def dequeue(self):
        keluar = self.head
        if keluar is not None:
            self.head = keluar.next
            if self.head is None:
                self.tail = None
            keluar.next = None
        return keluar

    def hapus_telat(self, hari):
        """Hapus pesanan yang belum jadi padahal tanggal ambilnya lewat.

        Mengembalikan jumlah pesanan yang dihapus dan nama pelanggannya.
        """
        jumlah, nama = 0, ""
        sebelum, p = None, self.head
        while p is not None:
            berikut = p.next
            if p.hari_ambil < hari:
                if sebelum is None:
                    self.head = berikut
                else:
                    sebelum.next = berikut
                if p is self.tail:
                    self.tail = sebelum
                p.next = None
                nama += (", " if nama else "") + p.pelanggan
                jumlah += 1
            else:
                sebelum = p
            p = berikut
        return jumlah, nama

    def memakai(self, resep):
        p = self.head
        while p is not None:
            if p.resep is resep:
                return True
            p = p.next
        return False

    def tampil(self, toko):
        if self.head is None:
            print("Antrean kosong.")
        p = self.head
        while p is not None:
            print(f"  #{p.nomor} {p.pelanggan} - {p.resep.nama} "
                  f"(ambil {toko.tanggal(p.hari_ambil)}, salah: {p.salah})")
            p = p.next


# ---------- Singly linked list: rak buket siap diambil ----------
class Rak:
    def __init__(self):
        self.head = None

    def tambah(self, pesanan):
        pesanan.next = None
        if self.head is None:
            self.head = pesanan
            return
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = pesanan

    def ambil_jatuh_tempo(self, hari):
        """Keluarkan pesanan yang tanggal ambilnya sudah tiba."""
        diambil = Rak()
        sebelum, p = None, self.head
        while p is not None:
            berikut = p.next
            if p.hari_ambil <= hari:
                if sebelum is None:
                    self.head = berikut
                else:
                    sebelum.next = berikut
                diambil.tambah(p)
            else:
                sebelum = p
            p = berikut
        return diambil


# ---------- Data toko ----------
class Toko:
    def __init__(self):
        self.stok = DaftarStok()
        self.resep = DaftarResep()
        self.antrean = Antrean()
        self.rak = Rak()
        self.uang = MODAL_AWAL
        self.pendapatan = 0
        self.nomor_berikut = 1
        self.hari = 1
        self.tanggal_awal = date.today()
        self.dilayani = 0  # buket yang sudah jadi hari ini
        self.kecewa = 0

    def tanggal(self, hari=None):
        if hari is None:
            hari = self.hari
        hasil = self.tanggal_awal + timedelta(days=hari - 1)
        return hasil.strftime("%d/%m/%Y")

    def sisa_jatah(self):
        return JATAH_PER_HARI - self.dilayani

    def status(self):
        return (f"Hari {self.hari} - {self.tanggal()} | "
                f"Sisa jatah: {self.sisa_jatah()} | Kecewa: {self.kecewa}")


def isi_data_awal(toko):
    toko.stok.tambah("Mawar", 20)
    toko.stok.tambah("Tulip", 15)
    toko.stok.tambah("Lili", 10)
    toko.stok.tambah("Matahari", 10)
    toko.stok.tambah("Baby Breath", 30)

    romantis = Resep("Romantis", 75000)
    romantis.isi.tambah("Mawar", 5)
    romantis.isi.tambah("Baby Breath", 3)

    ceria = Resep("Ceria", 60000)
    ceria.isi.tambah("Matahari", 3)
    ceria.isi.tambah("Tulip", 2)

    elegan = Resep("Elegan", 90000)
    elegan.isi.tambah("Lili", 3)
    elegan.isi.tambah("Mawar", 2)
    elegan.isi.tambah("Baby Breath", 4)

    toko.resep.tambah(romantis)
    toko.resep.tambah(ceria)
    toko.resep.tambah(elegan)


# ---------- Input ----------
def baca_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("Tidak boleh kosong.")


def baca_angka(pesan):
    while True:
        teks = input(pesan).strip()
        if teks.isdecimal() and int(teks) > 0:
            return int(teks)
        print("Masukkan angka lebih dari 0.")


# ---------- Fitur ----------
def tambah_resep(toko):
    nama = baca_teks("Nama buket: ")
    if toko.resep.cari(nama) is not None:
        print("Buket sudah ada.")
        return
    resep = Resep(nama, baca_angka("Harga: "))
    print("Bunga yang tersedia:")
    toko.stok.tampil()
    while True:
        bunga = input("Nama bunga (Enter jika selesai): ").strip()
        if not bunga:
            break
        stok = toko.stok.cari(bunga)
        if stok is None:
            print("Bunga tidak ada di stok.")
            continue
        resep.isi.tambah(stok.nama, baca_angka("Jumlah: "))
    if resep.isi.head is None:
        print("Resep batal: belum ada bunga.")
        return
    toko.resep.tambah(resep)
    print("Resep ditambahkan.")


def menu_resep(toko):
    print("\n1. Lihat  2. Tambah  3. Cari  4. Hapus  0. Kembali")
    pilih = input("Pilihan: ").strip()
    if pilih == "1":
        toko.resep.tampil()
    elif pilih == "2":
        tambah_resep(toko)
    elif pilih in ("3", "4"):
        resep = toko.resep.cari(baca_teks("Nama buket: "))
        if resep is None:
            print("Buket tidak ditemukan.")
        elif pilih == "3":
            print(f"  {resep.nama} (Rp{resep.harga}): {resep.isi.teks()}")
        elif toko.antrean.memakai(resep):
            print("Tidak bisa dihapus, buket sedang dipesan.")
        else:
            toko.resep.hapus(resep)
            print("Resep dihapus.")


def baca_tanggal_ambil(toko):
    print(f"1. {toko.tanggal(toko.hari)} (hari ini)  "
          f"2. {toko.tanggal(toko.hari + 1)}  "
          f"3. {toko.tanggal(toko.hari + 2)}")
    while True:
        pilih = baca_angka("Tanggal ambil (1-3): ")
        if pilih <= 3:
            return pilih
        print("Pilih 1, 2, atau 3.")


def tambah_pesanan(toko):
    toko.resep.tampil()
    if toko.resep.head is None:
        return
    pelanggan = baca_teks("Nama pelanggan: ")
    resep = toko.resep.cari(baca_teks("Pesan buket: "))
    if resep is None:
        print("Buket tidak ditemukan.")
        return
    buat_pesanan(toko, pelanggan, resep, baca_tanggal_ambil(toko))
    print("Pesanan masuk antrean.")


# ---------- Aturan main (dipakai console dan GUI) ----------
def buat_pesanan(toko, pelanggan, resep, lama_hari):
    """Masukkan PO ke antrean. lama_hari = 1 berarti diambil hari ini."""
    pesanan = Pesanan(toko.nomor_berikut, pelanggan, resep)
    pesanan.hari_pesan = toko.hari
    pesanan.hari_ambil = toko.hari + lama_hari - 1
    toko.antrean.enqueue(pesanan)
    toko.nomor_berikut += 1
    return pesanan


def tambah_custom(toko, pelanggan, isi, ukuran, susunan, lama_hari):
    """Pesanan custom punya resep sendiri, tidak masuk daftar resep."""
    resep = Resep("Custom", harga_custom(isi, ukuran))
    resep.isi = isi
    pesanan = buat_pesanan(toko, pelanggan, resep, lama_hari)
    pesanan.ukuran = ukuran
    pesanan.susunan = susunan
    return pesanan


def pilih_bunga(toko, pesanan, nama, jumlah, warna=""):
    """Tambah bunga ke rangkaian. False jika stok tidak cukup."""
    stok = toko.stok.cari(nama)
    if stok is None:
        return False
    if pesanan.rangkaian.total(stok.nama) + jumlah > stok.jumlah:
        return False
    pesanan.rangkaian.tambah(stok.nama, jumlah, warna)
    pesanan.riwayat.push(stok.nama, jumlah, warna)
    return True


def undo_bunga(pesanan):
    """Batalkan pilihan terakhir. None jika riwayat kosong."""
    terakhir = pesanan.riwayat.pop()
    if terakhir is not None:
        pesanan.rangkaian.kurangi(terakhir.nama, terakhir.jumlah,
                                  terakhir.warna)
    return terakhir


def kurangi_stok(toko, rangkaian):
    p = rangkaian.head
    while p is not None:
        toko.stok.cari(p.nama).jumlah -= p.jumlah
        p = p.next

def beli_stok(toko, nama, jumlah):
    """Beli bunga memakai uang toko. False jika uang tidak cukup."""
    biaya = jumlah * HARGA_BELI
    if biaya > toko.uang:
        return False
    toko.uang -= biaya
    stok = toko.stok.cari(nama)
    if stok is None:
        toko.stok.tambah(nama, jumlah)
    else:
        stok.jumlah += jumlah
    return True

def buat_struk(toko, pesanan):
    garis = "-" * 32 + "\n"
    tebal = "=" * 32 + "\n"
    s = tebal + "TOKO BUNGA YENAPUT".center(32) + "\n" + tebal
    s += f"No. Pesanan : #{pesanan.nomor}\n"
    s += f"Pelanggan   : {pesanan.pelanggan}\n"
    s += f"Buket       : {pesanan.resep.nama}\n"
    if pesanan.custom():
        s += f"Ukuran      : {pesanan.ukuran}\n"
        s += f"Susunan     : {pesanan.susunan}\n"
    s += f"Tgl pesan   : {toko.tanggal(pesanan.hari_pesan)}\n"
    s += f"Tgl jadi    : {toko.tanggal(pesanan.hari_jadi)}\n"
    s += f"Tgl ambil   : {toko.tanggal()}\n" + garis
    p = pesanan.resep.isi.head
    while p is not None:
        nama = f"{p.nama} {p.warna}" if p.warna else p.nama
        s += f"{nama:<26}{'x' + str(p.jumlah):>6}\n"
        p = p.next
    s += garis
    if pesanan.custom():
        bunga = pesanan.resep.isi.total() * 7000
        s += f"{'Biaya bunga':<20}{bunga:>12,}\n".replace(",", ".")
        s += f"{'Bungkus':<20}{pesanan.resep.harga - bunga:>12,}\n".replace(
            ",", ".")
    total = "Rp" + f"{pesanan.resep.harga:,}".replace(",", ".")
    s += f"{'TOTAL':<20}{total:>12}\n" + tebal
    s += "Terima kasih sudah memesan!".center(32) + "\n"
    return s


def ambil_buket(toko, pesanan):
    """Pelanggan mengambil dan membayar."""
    toko.pendapatan += pesanan.resep.harga
    toko.uang += pesanan.resep.harga
    pesanan.struk = buat_struk(toko, pesanan)


def tutup_toko(toko):
    """Pindah hari.

    Mengembalikan nama pelanggan yang batal dan rak berisi pesanan
    yang diambil hari ini.
    """
    toko.hari += 1
    toko.dilayani = 0
    jumlah, nama = toko.antrean.hapus_telat(toko.hari)
    toko.kecewa += jumlah
    diambil = toko.rak.ambil_jatuh_tempo(toko.hari)
    p = diambil.head
    while p is not None:
        ambil_buket(toko, p)
        p = p.next
    return nama, diambil


def nilai_buket(toko):
    """Nilai pesanan terdepan.

    Hasil: 'penuh', 'cocok' (langsung diambil), 'rak', 'ulang', 'pergi'.
    """
    pesanan = toko.antrean.head
    if toko.sisa_jatah() <= 0:
        return "penuh"
    cocok = pesanan.rangkaian.sama_dengan(pesanan.resep.isi)
    if pesanan.custom():
        cocok = (cocok and pesanan.ukuran_dipilih == pesanan.ukuran
                 and pesanan.susunan_dipilih == pesanan.susunan)
    if cocok:
        kurangi_stok(toko, pesanan.rangkaian)
        toko.dilayani += 1
        toko.antrean.dequeue()
        pesanan.hari_jadi = toko.hari
        if pesanan.hari_ambil > toko.hari:
            toko.rak.tambah(pesanan)
            return "rak"
        ambil_buket(toko, pesanan)
        return "cocok"
    pesanan.salah += 1
    if pesanan.salah == 1:
        pesanan.rangkaian = DaftarBunga()
        pesanan.riwayat = Riwayat()
        pesanan.ukuran_dipilih = ""
        pesanan.susunan_dipilih = ""
        return "ulang"
    toko.antrean.dequeue()
    toko.kecewa += 1
    return "pergi"


# ---------- Fitur console ----------
def baca_pilihan(pesan, pilihan):
    while True:
        teks = input(f"{pesan} ({'/'.join(pilihan)}): ").strip().title()
        if teks in pilihan:
            return teks
        print("Pilihan tidak ada.")


def pesanan_custom(toko):
    pelanggan = baca_teks("Nama pelanggan: ")
    ukuran = baca_pilihan("Ukuran", UKURAN)
    susunan = baca_pilihan("Susunan", SUSUNAN)
    toko.stok.tampil()
    isi = DaftarBunga()
    while True:
        nama = input("Bunga yang diminta (Enter jika selesai): ").strip()
        if not nama:
            break
        stok = toko.stok.cari(nama)
        if stok is None:
            print("Bunga tidak ada.")
            continue
        warna = baca_pilihan("Warna", warna_bunga(stok.nama))
        jumlah = baca_angka("Jumlah: ")
        if isi.total() + jumlah > maks_tangkai(ukuran):
            print(f"Ukuran {ukuran} maksimal {maks_tangkai(ukuran)} tangkai.")
            continue
        isi.tambah(stok.nama, jumlah, warna)
    if isi.head is None:
        print("Pesanan batal: belum ada bunga.")
        return
    pesanan = tambah_custom(toko, pelanggan, isi, ukuran, susunan,
                            baca_tanggal_ambil(toko))
    print(f"Pesanan custom masuk antrean. Harga Rp{pesanan.resep.harga}")


def rangkai_buket(toko):
    pesanan = toko.antrean.head
    if pesanan is None:
        print("Antrean kosong.")
        return
    print(f"Pesanan #{pesanan.nomor} {pesanan.pelanggan}: "
          f"{pesanan.resep.nama}")
    print(f"Permintaan: {pesanan.permintaan()}")
    toko.stok.tampil()
    while True:
        print(f"Rangkaian: {pesanan.rangkaian.teks()}")
        nama = input("Pilih bunga (undo / Enter jika selesai): ").strip()
        if not nama:
            if pesanan.custom():
                pesanan.ukuran_dipilih = baca_pilihan("Ukuran", UKURAN)
                pesanan.susunan_dipilih = baca_pilihan("Susunan", SUSUNAN)
            return
        if nama.lower() == "undo":
            terakhir = undo_bunga(pesanan)
            if terakhir is None:
                print("Tidak ada yang bisa di-undo.")
            else:
                print(f"Undo: {terakhir.nama} x{terakhir.jumlah}")
        elif toko.stok.cari(nama) is None:
            print("Bunga tidak ada.")
        else:
            warna = ""
            if pesanan.custom():
                warna = baca_pilihan("Warna", warna_bunga(nama))
            jumlah = baca_angka("Jumlah: ")
            if not pilih_bunga(toko, pesanan, nama, jumlah, warna):
                print("Stok tidak cukup.")


def cetak_struk(pesanan):
    print()
    print(pesanan.struk)
    if input("Simpan struk? (y/n): ").strip().lower() == "y":
        nama_file = f"struk_{pesanan.nomor}.txt"
        with open(nama_file, "w", encoding="utf-8") as berkas:
            berkas.write(pesanan.struk)
        print(f"Struk disimpan ke {nama_file}")


def serahkan_buket(toko):
    pesanan = toko.antrean.head
    if pesanan is None:
        print("Antrean kosong.")
        return
    if pesanan.rangkaian.head is None:
        print("Buket belum dirangkai.")
        return
    hasil = nilai_buket(toko)
    if hasil == "penuh":
        print("Jatah hari ini habis. Tutup toko dulu.")
    elif hasil == "rak":
        print(f"Buket cocok, disimpan di rak. Diambil "
              f"{toko.tanggal(pesanan.hari_ambil)}.")
    elif hasil == "cocok":
        print(f"Buket cocok! {pesanan.pelanggan} senang.")
        print(f"Pendapatan: Rp{toko.pendapatan}")
        print("Stok sekarang:")
        toko.stok.tampil()
        cetak_struk(pesanan)
    elif hasil == "ulang":
        print(f"{pesanan.pelanggan}: \"Ini bukan pesanan saya!\" "
              "Rangkai ulang.")
    else:
        print(f"{pesanan.pelanggan} pergi. Pesanan dihapus.")


def cari_berdasarkan_bunga(toko):
    nama = baca_teks("Nama bunga: ")
    ketemu = False
    p = toko.resep.head
    while p is not None:
        if p.isi.cari(nama) is not None:
            print(f"  {p.nama} (Rp{p.harga}): {p.isi.teks()}")
            ketemu = True
        p = p.next
    if not ketemu:
        print("Tidak ada buket yang memakai bunga itu.")


def menu_stok(toko):
    toko.stok.tampil()
    print(f"Uang: Rp{toko.uang} | Harga beli: Rp{HARGA_BELI}/tangkai")
    nama = input("Beli bunga apa? (Enter untuk kembali): ").strip()
    if not nama:
        return
    
    jumlah = baca_angka("Jumlah: ")
    if not beli_stok(toko, nama, jumlah):
        print("Uang tidak cukup.")
        return
    stok = toko.stok.cari(nama)
    print(f"Stok {stok.nama} sekarang {stok.jumlah}. Sisa uang: Rp{toko.uang}")


def main():
    toko = Toko()
    isi_data_awal(toko)
    while True:
        print("\n=== Toko Bunga YENAPUT ===")
        print(toko.status())
        print("1. Kelola resep buket")
        print("2. Cari buket berdasarkan bunga")
        print("3. Tambah pesanan")
        print("4. Lihat antrean")
        print("5. Rangkai buket")
        print("6. Serahkan buket")
        print("7. Lihat dan beli stok")
        print("8. Lihat pendapatan")
        print("9. Tambah pesanan custom")
        print("10. Tutup toko")
        print("0. Keluar")
        pilih = input("Pilihan: ").strip()
        if pilih == "1":
            menu_resep(toko)
        elif pilih == "2":
            cari_berdasarkan_bunga(toko)
        elif pilih == "3":
            tambah_pesanan(toko)
        elif pilih == "4":
            print(f"Hari ini {toko.tanggal()}")
            toko.antrean.tampil(toko)
            print("Rak siap diambil:")
            p = toko.rak.head
            if p is None:
                print("  (kosong)")
            while p is not None:
                print(f"  #{p.nomor} {p.pelanggan} - {p.resep.nama} "
                      f"(ambil {toko.tanggal(p.hari_ambil)})")
                p = p.next
        elif pilih == "5":
            rangkai_buket(toko)
        elif pilih == "6":
            serahkan_buket(toko)
        elif pilih == "7":
            menu_stok(toko)
        elif pilih == "8":
            print(f"Pendapatan: Rp{toko.pendapatan} | Uang: Rp{toko.uang}")
        elif pilih == "9":
            pesanan_custom(toko)
        elif pilih == "10":
            nama, diambil = tutup_toko(toko)
            print(f"Sekarang hari {toko.hari}, {toko.tanggal()}.")
            if nama:
                print(f"Batal karena buket belum jadi: {nama}")
            p = diambil.head
            while p is not None:
                print(f"{p.pelanggan} mengambil buketnya.")
                cetak_struk(p)
                p = p.next
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak ada.")


if __name__ == "__main__":
    main()
