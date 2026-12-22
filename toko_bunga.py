"""Toko Bunga YENAPUT - simulasi pesanan buket.

Semua struktur data dibuat sendiri dengan node dan pointer
(tanpa list, dict, atau deque bawaan Python).
"""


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
    def __init__(self, nama, jumlah):
        self.nama = nama
        self.jumlah = jumlah
        self.next = None


class DaftarBunga:
    """Dipakai untuk isi resep dan isi rangkaian."""

    def __init__(self):
        self.head = None

    def cari(self, nama):
        p = self.head
        while p is not None and p.nama.lower() != nama.lower():
            p = p.next
        return p

    def tambah(self, nama, jumlah):
        ada = self.cari(nama)
        if ada is not None:
            ada.jumlah += jumlah
            return
        baru = Bunga(nama, jumlah)
        if self.head is None:
            self.head = baru
            return
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = baru

    def kurangi(self, nama, jumlah):
        """Kurangi jumlah bunga; node dihapus jika habis."""
        sebelum, p = None, self.head
        while p is not None and p.nama.lower() != nama.lower():
            sebelum, p = p, p.next
        if p is None:
            return
        p.jumlah -= jumlah
        if p.jumlah <= 0:
            if sebelum is None:
                self.head = p.next
            else:
                sebelum.next = p.next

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
            q = lain.cari(p.nama)
            if q is None or q.jumlah != p.jumlah:
                return False
            p = p.next
        return True

    def teks(self):
        if self.head is None:
            return "(kosong)"
        hasil, p = "", self.head
        while p is not None:
            hasil += f"{p.nama} x{p.jumlah}"
            if p.next is not None:
                hasil += ", "
            p = p.next
        return hasil


# ---------- Stack: riwayat pilihan bunga (untuk undo) ----------
class Pilihan:
    def __init__(self, nama, jumlah):
        self.nama = nama
        self.jumlah = jumlah
        self.next = None


class Riwayat:
    def __init__(self):
        self.top = None

    def push(self, nama, jumlah):
        baru = Pilihan(nama, jumlah)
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
        self.next = None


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

    def memakai(self, resep):
        p = self.head
        while p is not None:
            if p.resep is resep:
                return True
            p = p.next
        return False

    def tampil(self):
        if self.head is None:
            print("Antrean kosong.")
        p = self.head
        while p is not None:
            print(f"  #{p.nomor} {p.pelanggan} - {p.resep.nama} "
                  f"(salah: {p.salah})")
            p = p.next


# ---------- Data toko ----------
class Toko:
    def __init__(self):
        self.stok = DaftarStok()
        self.resep = DaftarResep()
        self.antrean = Antrean()
        self.pendapatan = 0
        self.nomor_berikut = 1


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


def tambah_pesanan(toko):
    toko.resep.tampil()
    if toko.resep.head is None:
        return
    pelanggan = baca_teks("Nama pelanggan: ")
    resep = toko.resep.cari(baca_teks("Pesan buket: "))
    if resep is None:
        print("Buket tidak ditemukan.")
        return
    toko.antrean.enqueue(Pesanan(toko.nomor_berikut, pelanggan, resep))
    toko.nomor_berikut += 1
    print("Pesanan masuk antrean.")


# ---------- Aturan main (dipakai console dan GUI) ----------
def pilih_bunga(toko, pesanan, nama, jumlah):
    """Tambah bunga ke rangkaian. False jika stok tidak cukup."""
    stok = toko.stok.cari(nama)
    if stok is None:
        return False
    dipakai = pesanan.rangkaian.cari(stok.nama)
    sudah = dipakai.jumlah if dipakai is not None else 0
    if sudah + jumlah > stok.jumlah:
        return False
    pesanan.rangkaian.tambah(stok.nama, jumlah)
    pesanan.riwayat.push(stok.nama, jumlah)
    return True


def undo_bunga(pesanan):
    """Batalkan pilihan terakhir. None jika riwayat kosong."""
    terakhir = pesanan.riwayat.pop()
    if terakhir is not None:
        pesanan.rangkaian.kurangi(terakhir.nama, terakhir.jumlah)
    return terakhir


def kurangi_stok(toko, rangkaian):
    p = rangkaian.head
    while p is not None:
        toko.stok.cari(p.nama).jumlah -= p.jumlah
        p = p.next


def nilai_buket(toko):
    """Nilai pesanan terdepan: 'cocok', 'ulang', atau 'pergi'."""
    pesanan = toko.antrean.head
    if pesanan.rangkaian.sama_dengan(pesanan.resep.isi):
        kurangi_stok(toko, pesanan.rangkaian)
        toko.pendapatan += pesanan.resep.harga
        toko.antrean.dequeue()
        return "cocok"
    pesanan.salah += 1
    if pesanan.salah == 1:
        pesanan.rangkaian = DaftarBunga()
        pesanan.riwayat = Riwayat()
        return "ulang"
    toko.antrean.dequeue()
    return "pergi"


# ---------- Fitur console ----------
def rangkai_buket(toko):
    pesanan = toko.antrean.head
    if pesanan is None:
        print("Antrean kosong.")
        return
    print(f"Pesanan #{pesanan.nomor} {pesanan.pelanggan}: "
          f"{pesanan.resep.nama}")
    print(f"Resep: {pesanan.resep.isi.teks()}")
    toko.stok.tampil()
    while True:
        print(f"Rangkaian: {pesanan.rangkaian.teks()}")
        nama = input("Pilih bunga (undo / Enter jika selesai): ").strip()
        if not nama:
            return
        if nama.lower() == "undo":
            terakhir = undo_bunga(pesanan)
            if terakhir is None:
                print("Tidak ada yang bisa di-undo.")
            else:
                print(f"Undo: {terakhir.nama} x{terakhir.jumlah}")
        elif toko.stok.cari(nama) is None:
            print("Bunga tidak ada.")
        elif not pilih_bunga(toko, pesanan, nama, baca_angka("Jumlah: ")):
            print("Stok tidak cukup.")


def serahkan_buket(toko):
    pesanan = toko.antrean.head
    if pesanan is None:
        print("Antrean kosong.")
        return
    if pesanan.rangkaian.head is None:
        print("Buket belum dirangkai.")
        return
    hasil = nilai_buket(toko)
    if hasil == "cocok":
        print(f"Buket cocok! {pesanan.pelanggan} senang.")
        print(f"Pendapatan: Rp{toko.pendapatan}")
        print("Stok sekarang:")
        toko.stok.tampil()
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
    nama = input("Beli bunga apa? (Enter untuk kembali): ").strip()
    if not nama:
        return
    stok = toko.stok.cari(nama)
    jumlah = baca_angka("Jumlah: ")
    if stok is None:
        toko.stok.tambah(nama, jumlah)
        print("Bunga baru ditambahkan ke stok.")
    else:
        stok.jumlah += jumlah
        print(f"Stok {stok.nama} sekarang {stok.jumlah}.")


def main():
    toko = Toko()
    isi_data_awal(toko)
    while True:
        print("\n=== Toko Bunga YENAPUT ===")
        print("1. Kelola resep buket")
        print("2. Cari buket berdasarkan bunga")
        print("3. Tambah pesanan")
        print("4. Lihat antrean")
        print("5. Rangkai buket")
        print("6. Serahkan buket")
        print("7. Lihat dan beli stok")
        print("8. Lihat pendapatan")
        print("0. Keluar")
        pilih = input("Pilihan: ").strip()
        if pilih == "1":
            menu_resep(toko)
        elif pilih == "2":
            cari_berdasarkan_bunga(toko)
        elif pilih == "3":
            tambah_pesanan(toko)
        elif pilih == "4":
            toko.antrean.tampil()
        elif pilih == "5":
            rangkai_buket(toko)
        elif pilih == "6":
            serahkan_buket(toko)
        elif pilih == "7":
            menu_stok(toko)
        elif pilih == "8":
            print(f"Pendapatan: Rp{toko.pendapatan}")
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak ada.")


if __name__ == "__main__":
    main()
