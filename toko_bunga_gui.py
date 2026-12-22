"""Toko Bunga YENAPUT versi GUI (Tkinter).

Struktur data dan aturan main diambil dari toko_bunga.py.
"""
import tkinter as tk
from tkinter import messagebox, ttk

from toko_bunga import (DaftarBunga, Pesanan, Resep, Toko, isi_data_awal,
                        nilai_buket, pilih_bunga, undo_bunga)

JUDUL = "Toko Bunga YENAPUT"


def info(pesan):
    messagebox.showinfo(JUDUL, pesan)


def angka(teks):
    teks = teks.strip()
    if teks.isdecimal() and int(teks) > 0:
        return int(teks)
    info("Masukkan angka lebih dari 0.")
    return None


PINK = "#ffc0d9"
PINK_MUDA = "#ffe4ef"
PINK_TUA = "#d6336c"
HITAM = "#3a1020"
HURUF = ("Comic Sans MS", 10)
HURUF_TEBAL = ("Comic Sans MS", 10, "bold")


def atur_tema(jendela):
    jendela.configure(bg=PINK)
    jendela.option_add("*Font", HURUF)
    jendela.option_add("*Background", PINK_MUDA)
    jendela.option_add("*Foreground", HITAM)
    jendela.option_add("*Entry.Background", "white")
    jendela.option_add("*Listbox.Background", "white")
    jendela.option_add("*Listbox.selectBackground", PINK_TUA)
    jendela.option_add("*Listbox.selectForeground", "white")


def gambar_bunga(kanvas, x, y, warna, r):
    # lima kelopak, posisinya sengaja tidak terlalu rapi
    for dx, dy in ((0, -10), (10, -2), (6, 9), (-7, 8), (-10, -3)):
        kanvas.create_oval(x + dx - r, y + dy - r, x + dx + r, y + dy + r,
                           fill=warna, outline=HITAM, width=2)
    kanvas.create_oval(x - 6, y - 6, x + 6, y + 6,
                       fill="#ffd43b", outline=HITAM, width=2)


def buat_judul(jendela):
    kanvas = tk.Canvas(jendela, width=560, height=80, bg=PINK,
                       highlightthickness=0)
    kanvas.pack()
    for x, y, warna in ((32, 40, "#ff6fa5"), (78, 56, "white"),
                        (482, 54, "white"), (528, 36, "#ff6fa5")):
        kanvas.create_line(x, y, x + 4, 80, fill="#2b8a3e", width=4)
        kanvas.create_oval(x + 3, 64, x + 17, 72, fill="#51cf66",
                           outline=HITAM)
        gambar_bunga(kanvas, x, y, warna, 9)
    judul = ("Comic Sans MS", 20, "bold")
    kanvas.create_text(283, 37, text="Toko Bunga YENAPUT", font=judul,
                       fill="white")
    kanvas.create_text(280, 34, text="Toko Bunga YENAPUT", font=judul,
                       fill=PINK_TUA)
    kanvas.create_text(280, 64, text="~ rangkai buket pesananmu ~",
                       font=HURUF)


def kotak(induk, judul):
    bingkai = tk.LabelFrame(induk, text=" " + judul + " ", font=HURUF_TEBAL,
                            bd=4, relief="ridge", padx=8, pady=6)
    bingkai.pack(fill="both", expand=True, padx=6, pady=3)
    return bingkai


def daftar(induk, tinggi):
    isi = tk.Listbox(induk, height=tinggi, width=60, exportselection=False,
                     bd=3, relief="sunken")
    isi.pack(fill="both", expand=True)
    return isi


def baris(induk):
    b = tk.Frame(induk)
    b.pack(fill="x", pady=3)
    return b


def kolom(induk, label, widget):
    tk.Label(induk, text=label).pack(side="left", padx=(0, 3))
    widget.pack(side="left", padx=(0, 8))
    return widget


def tombol(induk, teks, aksi):
    b = tk.Button(induk, text=teks, command=aksi, font=HURUF_TEBAL,
                  bg="#ff8fbb", activebackground=PINK_TUA,
                  activeforeground="white", bd=4, relief="raised")
    b.pack(side="left", padx=3)
    return b


class Aplikasi:
    def __init__(self, jendela):
        self.toko = Toko()
        isi_data_awal(self.toko)
        jendela.title(JUDUL)

        atur_tema(jendela)
        buat_judul(jendela)

        atas = tk.Frame(jendela, bg=PINK)
        atas.pack(fill="x", padx=6)
        self.label_uang = tk.Label(atas, font=HURUF_TEBAL, bg="white",
                                   bd=3, relief="groove", padx=8)
        self.label_uang.pack(side="right")

        isi = tk.Frame(jendela, bd=3, relief="raised")
        isi.pack(fill="both", expand=True, padx=6, pady=6)
        layar_pesanan = tk.Frame(isi)
        layar_resep = tk.Frame(isi)
        layar_stok = tk.Frame(isi)

        # tab buatan sendiri dari tombol biasa
        self.layar_aktif = layar_pesanan
        for teks, layar in (("Pesanan", layar_pesanan),
                            ("Resep", layar_resep), ("Stok", layar_stok)):
            tombol(atas, teks, lambda pilih=layar: self.buka(pilih))
        layar_pesanan.pack(fill="both", expand=True)

        self.buat_layar_pesanan(layar_pesanan)
        self.buat_layar_resep(layar_resep)
        self.buat_layar_stok(layar_stok)
        self.segarkan()

    # ----- Susunan layar -----
    def buka(self, layar):
        self.layar_aktif.pack_forget()
        layar.pack(fill="both", expand=True)
        self.layar_aktif = layar

    def buat_layar_pesanan(self, layar):
        k = kotak(layar, "Tambah pesanan")
        b = baris(k)
        self.isian_pelanggan = kolom(b, "Pelanggan", tk.Entry(b, bd=3, width=14))
        self.pilih_resep = kolom(
            b, "Buket", ttk.Combobox(b, width=14, state="readonly"))
        tombol(b, "Tambah", self.tambah_pesanan)

        self.list_antrean = daftar(kotak(layar, "Antrean"), 5)

        k = kotak(layar, "Rangkai buket (pesanan terdepan)")
        self.label_pesanan = tk.Label(k, wraplength=480)
        self.label_pesanan.pack(anchor="w")
        b = baris(k)
        self.pilih_bunga = kolom(
            b, "Bunga", ttk.Combobox(b, width=14, state="readonly"))
        self.isian_jumlah = kolom(b, "Jumlah", tk.Entry(b, bd=3, width=5))
        tombol(b, "Pilih", self.ambil_bunga)
        tombol(b, "Undo", self.undo)
        self.label_rangkaian = tk.Label(k, wraplength=480)
        self.label_rangkaian.pack(anchor="w", pady=3)
        tombol(baris(k), "Serahkan buket", self.serahkan)

    def buat_layar_resep(self, layar):
        k = kotak(layar, "Cari")
        b = baris(k)
        self.isian_cari = kolom(b, "Kata", tk.Entry(b, bd=3, width=16))
        tombol(b, "Cari buket", self.cari_nama)
        tombol(b, "Cari via bunga", self.cari_bunga)
        tombol(b, "Semua", self.segarkan)

        k = kotak(layar, "Daftar resep")
        self.list_resep = daftar(k, 7)
        tombol(baris(k), "Hapus yang dipilih", self.hapus_resep)

        k = kotak(layar, "Tambah resep")
        b = baris(k)
        self.isian_nama = kolom(b, "Nama", tk.Entry(b, bd=3, width=16))
        self.isian_harga = kolom(b, "Harga", tk.Entry(b, bd=3, width=10))
        b = baris(k)
        self.bunga_resep = kolom(
            b, "Bunga", ttk.Combobox(b, width=14, state="readonly"))
        self.jumlah_resep = kolom(b, "Jumlah", tk.Entry(b, bd=3, width=5))
        tombol(b, "Masukkan bunga", self.masukkan_bunga)
        self.draf = DaftarBunga()
        self.label_draf = tk.Label(k, text="Isi: (kosong)", wraplength=480)
        self.label_draf.pack(anchor="w")
        b = baris(k)
        tombol(b, "Simpan resep", self.simpan_resep)
        tombol(b, "Kosongkan isi", self.kosongkan_draf)

    def buat_layar_stok(self, layar):
        self.list_stok = daftar(kotak(layar, "Stok bunga"), 12)
        k = kotak(layar, "Beli stok")
        b = baris(k)
        self.bunga_beli = kolom(b, "Bunga", ttk.Combobox(b, width=14))
        self.jumlah_beli = kolom(b, "Jumlah", tk.Entry(b, bd=3, width=5))
        tombol(b, "Beli", self.beli)

    # ----- Tampilan -----
    def segarkan(self):
        self.label_uang["text"] = f"Pendapatan: Rp{self.toko.pendapatan}"

        self.list_stok.delete(0, "end")
        nama_bunga = ()
        p = self.toko.stok.head
        while p is not None:
            self.list_stok.insert("end", f"{p.nama}: {p.jumlah} tangkai")
            nama_bunga += (p.nama,)
            p = p.next
        for pilihan in (self.pilih_bunga, self.bunga_resep, self.bunga_beli):
            pilihan["values"] = nama_bunga

        self.list_resep.delete(0, "end")
        nama_resep = ()
        r = self.toko.resep.head
        while r is not None:
            self.tulis_resep(r)
            nama_resep += (r.nama,)
            r = r.next
        self.pilih_resep["values"] = nama_resep
        if self.pilih_resep.get() not in nama_resep:
            self.pilih_resep.set("")

        self.list_antrean.delete(0, "end")
        q = self.toko.antrean.head
        while q is not None:
            self.list_antrean.insert(
                "end", f"#{q.nomor} {q.pelanggan} - {q.resep.nama} "
                       f"(salah: {q.salah})")
            q = q.next

        depan = self.toko.antrean.head
        if depan is None:
            self.label_pesanan["text"] = "Antrean kosong."
            self.label_rangkaian["text"] = "Rangkaian: (kosong)"
        else:
            self.label_pesanan["text"] = (
                f"{depan.pelanggan} memesan {depan.resep.nama}: "
                f"{depan.resep.isi.teks()}")
            self.label_rangkaian["text"] = (
                f"Rangkaian: {depan.rangkaian.teks()}")

    def tulis_resep(self, r):
        self.list_resep.insert(
            "end", f"{r.nama} (Rp{r.harga}): {r.isi.teks()}")

    # ----- Aksi pesanan -----
    def tambah_pesanan(self):
        pelanggan = self.isian_pelanggan.get().strip()
        resep = self.toko.resep.cari(self.pilih_resep.get())
        if not pelanggan or resep is None:
            info("Isi nama pelanggan dan pilih buket.")
            return
        self.toko.antrean.enqueue(
            Pesanan(self.toko.nomor_berikut, pelanggan, resep))
        self.toko.nomor_berikut += 1
        self.isian_pelanggan.delete(0, "end")
        self.segarkan()

    def ambil_bunga(self):
        depan = self.toko.antrean.head
        if depan is None:
            info("Antrean kosong.")
            return
        nama = self.pilih_bunga.get()
        if not nama:
            info("Pilih bunga dulu.")
            return
        jumlah = angka(self.isian_jumlah.get())
        if jumlah is None:
            return
        if not pilih_bunga(self.toko, depan, nama, jumlah):
            info("Stok tidak cukup.")
        self.segarkan()

    def undo(self):
        depan = self.toko.antrean.head
        if depan is None or undo_bunga(depan) is None:
            info("Tidak ada yang bisa di-undo.")
        self.segarkan()

    def serahkan(self):
        depan = self.toko.antrean.head
        if depan is None or depan.rangkaian.head is None:
            info("Belum ada buket yang dirangkai.")
            return
        hasil = nilai_buket(self.toko)
        self.segarkan()
        if hasil == "cocok":
            info(f"Buket cocok! {depan.pelanggan} senang.")
        elif hasil == "ulang":
            info(f"{depan.pelanggan}: \"Ini bukan pesanan saya!\" "
                 "Rangkai ulang.")
        else:
            info(f"{depan.pelanggan} pergi. Pesanan dihapus.")

    # ----- Aksi resep -----
    def cari_nama(self):
        resep = self.toko.resep.cari(self.isian_cari.get().strip())
        if resep is None:
            info("Buket tidak ditemukan.")
            return
        self.list_resep.delete(0, "end")
        self.tulis_resep(resep)

    def cari_bunga(self):
        nama = self.isian_cari.get().strip()
        self.list_resep.delete(0, "end")
        r = self.toko.resep.head
        while r is not None:
            if r.isi.cari(nama) is not None:
                self.tulis_resep(r)
            r = r.next
        if self.list_resep.size() == 0:
            info("Tidak ada buket yang memakai bunga itu.")
            self.segarkan()

    def hapus_resep(self):
        dipilih = self.list_resep.curselection()
        if not dipilih:
            info("Pilih resep di daftar.")
            return
        # Nama resep adalah teks sebelum " (Rp".
        nama = self.list_resep.get(dipilih[0]).rsplit(" (Rp", 1)[0]
        resep = self.toko.resep.cari(nama)
        if self.toko.antrean.memakai(resep):
            info("Tidak bisa dihapus, buket sedang dipesan.")
            return
        self.toko.resep.hapus(resep)
        self.segarkan()

    def masukkan_bunga(self):
        nama = self.bunga_resep.get()
        if not nama:
            info("Pilih bunga dulu.")
            return
        jumlah = angka(self.jumlah_resep.get())
        if jumlah is None:
            return
        self.draf.tambah(nama, jumlah)
        self.label_draf["text"] = f"Isi: {self.draf.teks()}"

    def kosongkan_draf(self):
        self.draf = DaftarBunga()
        self.label_draf["text"] = "Isi: (kosong)"

    def simpan_resep(self):
        nama = self.isian_nama.get().strip()
        if not nama or self.draf.head is None:
            info("Isi nama resep dan minimal satu bunga.")
            return
        if self.toko.resep.cari(nama) is not None:
            info("Buket sudah ada.")
            return
        harga = angka(self.isian_harga.get())
        if harga is None:
            return
        resep = Resep(nama, harga)
        resep.isi = self.draf
        self.toko.resep.tambah(resep)
        self.kosongkan_draf()
        self.isian_nama.delete(0, "end")
        self.isian_harga.delete(0, "end")
        self.segarkan()

    # ----- Aksi stok -----
    def beli(self):
        nama = self.bunga_beli.get().strip()
        if not nama:
            info("Isi nama bunga.")
            return
        jumlah = angka(self.jumlah_beli.get())
        if jumlah is None:
            return
        stok = self.toko.stok.cari(nama)
        if stok is None:
            self.toko.stok.tambah(nama, jumlah)
        else:
            stok.jumlah += jumlah
        self.segarkan()


if __name__ == "__main__":
    jendela = tk.Tk()
    Aplikasi(jendela)
    jendela.mainloop()
