"""Toko Bunga YENAPUT versi GUI (Tkinter).

Struktur data dan aturan main diambil dari toko_bunga.py.
"""
import math
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from toko_bunga import (HARGA_BELI, beli_stok, SUSUNAN, UKURAN, WARNA, DaftarBunga, Resep, Toko,
                        buat_pesanan, isi_data_awal, maks_tangkai,
                        nilai_buket, pilih_bunga, tambah_custom, tutup_toko,
                        undo_bunga, warna_bunga)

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


def lingkaran(kanvas, x, y, r, warna, tebal=1):
    kanvas.create_oval(x - r, y - r, x + r, y + r,
                       fill=warna, outline=HITAM, width=tebal)


def kelopak(kanvas, x, y, derajat, panjang, lebar, warna):
    """Satu kelopak lancip yang mengarah ke sudut tertentu."""
    a = math.radians(derajat)
    cx, cy = math.cos(a), math.sin(a)
    tx, ty = x + cx * panjang * 0.5, y + cy * panjang * 0.5
    kanvas.create_polygon(
        x, y, tx - cy * lebar, ty + cx * lebar,
        x + cx * panjang, y + cy * panjang,
        tx + cy * lebar, ty - cx * lebar,
        fill=warna, outline=HITAM, smooth=True)


def gambar_bunga(kanvas, x, y, nama, warna):
    """Bentuk bunga mengikuti jenisnya. warna berupa kode warna."""
    nama = nama.lower()
    if nama == "mawar":  # bulat dengan kelopak berlapis
        lingkaran(kanvas, x, y, 13, warna)
        for r, mulai in ((9, 20), (6, 200), (3, 40)):
            kanvas.create_arc(x - r, y - r, x + r, y + r, start=mulai,
                              extent=270, style="arc", outline=HITAM, width=2)
    elif nama == "tulip":  # berbentuk cangkir, tiga ujung
        kanvas.create_polygon(
            x - 11, y - 14, x - 5, y - 6, x, y - 15, x + 5, y - 6,
            x + 11, y - 14, x + 11, y + 2, x + 7, y + 10, x, y + 12,
            x - 7, y + 10, x - 11, y + 2, fill=warna, outline=HITAM, width=2)
    elif nama == "lili":  # enam kelopak lancip dan benang sari
        for i in range(6):
            kelopak(kanvas, x, y, i * 60 - 90, 18, 6, warna)
        for d in (-50, -90, -130):
            u = x + 10 * math.cos(math.radians(d))
            v = y + 10 * math.sin(math.radians(d))
            kanvas.create_line(x, y, u, v, fill="#2b8a3e")
            lingkaran(kanvas, u, v, 2, "#d9480f")
    elif nama == "matahari":  # banyak kelopak kecil, tengah cokelat besar
        for i in range(16):
            kelopak(kanvas, x, y, i * 22.5, 17, 4, warna)
        lingkaran(kanvas, x, y, 8, "#7f4f24", 2)
    elif nama == "baby breath":  # gerombol bintik kecil
        for dx, dy in ((0, -8), (8, -3), (-8, -2), (3, 6), (-5, 7), (0, 0)):
            kanvas.create_line(x, y + 9, x + dx, y + dy, fill="#2b8a3e")
            lingkaran(kanvas, x + dx, y + dy, 3, warna)
    else:  # bunga baru yang dibeli sendiri
        for i in range(5):
            kelopak(kanvas, x, y, i * 72 - 90, 13, 7, warna)
        lingkaran(kanvas, x, y, 4, "#ffd43b")


def buat_judul(jendela):
    kanvas = tk.Canvas(jendela, width=560, height=80, bg=PINK,
                       highlightthickness=0)
    kanvas.pack()
    for x, y, nama, warna in ((32, 40, "mawar", "#e03131"),
                              (78, 56, "lili", "white"),
                              (482, 54, "tulip", "#ff6fa5"),
                              (528, 36, "matahari", "#ffd43b")):
        kanvas.create_line(x, y, x + 4, 80, fill="#2b8a3e", width=4)
        kanvas.create_oval(x + 3, 64, x + 17, 72, fill="#51cf66",
                           outline=HITAM)
        gambar_bunga(kanvas, x, y, nama, warna)
    judul = ("Comic Sans MS", 20, "bold")
    kanvas.create_text(283, 37, text="Toko Bunga YENAPUT", font=judul,
                       fill="white")
    kanvas.create_text(280, 34, text="Toko Bunga YENAPUT", font=judul,
                       fill=PINK_TUA)
    kanvas.create_text(280, 64, text="~ rangkai buket pesananmu ~",
                       font=HURUF)


def warna_kelopak(nama, warna):
    if warna == "Merah":
        return "#e03131"
    if warna == "Pink":
        return "#ff6fa5"
    if warna == "Putih":
        return "white"
    if warna == "Kuning":
        return "#ffd43b"
    if warna == "Ungu":
        return "#9c36b5"
    # buket dari resep tidak punya warna, pakai warna asli bunganya
    nama = nama.lower()
    if nama == "mawar":
        return "#e03131"
    if nama == "tulip":
        return "#ff6fa5"
    if nama == "matahari":
        return "#ffd43b"
    return "white"


def posisi(susunan, i, n):
    """Letak bunga ke-i dari n bunga pada gambar pratinjau."""
    if susunan == "Kipas":
        per_baris = 5
        baris_ke, kolom_ke = i // per_baris, i % per_baris
        x = 130 + (kolom_ke - 2) * 40
        y = 60 + baris_ke * 35 + abs(kolom_ke - 2) * 12
    elif susunan == "Memanjang":
        x = 115 + (i % 2) * 30 + (i // 10) * 40
        y = 30 + (i % 10) * 17
    else:  # Bulat
        if i == 0:
            return 130, 100
        derajat = i * 137  # sebar melingkar
        jarak = 17 * math.sqrt(i) + 8
        x = 130 + jarak * math.cos(math.radians(derajat))
        y = 100 + jarak * math.sin(math.radians(derajat))
    return x, y


def gambar_buket(kanvas, isi, ukuran, susunan):
    kanvas.delete("all")
    if isi.head is None:
        kanvas.create_text(130, 150, text="(belum ada bunga)")
        return
    n = isi.total()
    tampil = min(n, 20)
    p, i = isi.head, 0
    titik = ()
    while p is not None and i < tampil:
        k = 0
        while k < p.jumlah and i < tampil:
            x, y = posisi(susunan, i, tampil)
            titik += ((x, y, p.nama, p.warna),)
            i, k = i + 1, k + 1
        p = p.next
    for x, y, nama, warna in titik:
        kanvas.create_line(x, y, 130, 250, fill="#2b8a3e", width=3)
    lebar = 45
    if ukuran == "Sedang":
        lebar = 65
    elif ukuran == "Besar":
        lebar = 85
    kanvas.create_polygon(130 - lebar, 185, 130 + lebar, 185, 145, 280,
                          115, 280, fill="#ffdeeb", outline=HITAM, width=3)
    # pita bertuliskan nama toko
    kanvas.create_rectangle(90, 218, 170, 240, fill=PINK_TUA, outline=HITAM,
                            width=2)
    kanvas.create_text(130, 229, text="YENAPUT", fill="white",
                       font=("Comic Sans MS", -13, "bold"))
    for x, y, nama, warna in titik:
            gambar_bunga(kanvas, x, y, nama, warna_kelopak(nama, warna))
    keterangan = f"{n} tangkai"
    if n > tampil:
        keterangan += f" (digambar {tampil})"
    kanvas.create_text(130, 293, text=keterangan)


def buat_kanvas(induk, sisi="right"):
    bingkai = tk.LabelFrame(induk, text=" Pratinjau buket ", bd=4,
                            font=HURUF_TEBAL, relief="ridge")
    bingkai.pack(side=sisi, anchor="n", padx=6, pady=3)
    kanvas = tk.Canvas(bingkai, width=260, height=305, bg="white",
                       highlightthickness=0)
    kanvas.pack(padx=6, pady=6)
    return kanvas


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

        bar = tk.Frame(jendela, bg=PINK)
        bar.pack(fill="x", padx=6, pady=(4, 0))
        self.label_status = tk.Label(bar, font=HURUF_TEBAL, bg=PINK)
        self.label_status.pack(side="left", padx=3)
        tombol(bar, "Tutup toko", self.tutup).pack(side="right")

        isi = tk.Frame(jendela, bd=3, relief="raised")
        isi.pack(fill="both", expand=True, padx=6, pady=6)
        layar_pesanan = tk.Frame(isi)
        layar_resep = tk.Frame(isi)
        layar_stok = tk.Frame(isi)
        layar_custom = tk.Frame(isi)

        # tab buatan sendiri dari tombol biasa
        self.layar_aktif = layar_pesanan
        for teks, layar in (("Pesanan", layar_pesanan),
                            ("Custom", layar_custom),
                            ("Resep", layar_resep), ("Stok", layar_stok)):
            tombol(atas, teks, lambda pilih=layar: self.buka(pilih))
        layar_pesanan.pack(fill="both", expand=True)

        self.buat_layar_pesanan(layar_pesanan)
        self.buat_layar_resep(layar_resep)
        self.buat_layar_stok(layar_stok)
        self.buat_layar_custom(layar_custom)
        self.segarkan()

    # ----- Susunan layar -----
    def buka(self, layar):
        self.layar_aktif.pack_forget()
        layar.pack(fill="both", expand=True)
        self.layar_aktif = layar

    def buat_layar_pesanan(self, layar):
        kanan = tk.Frame(layar)
        kanan.pack(side="right", fill="y")
        self.kanvas_rangkai = buat_kanvas(kanan, "top")
        self.list_rak = tk.Listbox(
            kotak(kanan, "Rak siap diambil"), height=5, width=30, bd=3)
        self.list_rak.pack(fill="both", expand=True)
        k = kotak(layar, "Tambah pesanan")
        b = baris(k)
        self.isian_pelanggan = kolom(b, "Pelanggan", tk.Entry(b, bd=3, width=14))
        self.pilih_resep = kolom(
            b, "Buket", ttk.Combobox(b, width=14, state="readonly"))
        b = baris(k)
        self.ambil_resep = kolom(b, "Tanggal ambil", ttk.Combobox(
            b, width=12, state="readonly"))
        tombol(b, "Tambah", self.tambah_pesanan)

        self.list_antrean = daftar(kotak(layar, "Antrean"), 4)

        k = kotak(layar, "Rangkai buket (pesanan terdepan)")
        self.label_pesanan = tk.Label(k, wraplength=480, justify="left")
        self.label_pesanan.pack(anchor="w")
        b = baris(k)
        self.pilih_bunga = kolom(
            b, "Bunga", ttk.Combobox(b, width=14, state="readonly"))
        self.isian_jumlah = kolom(b, "Jumlah", tk.Entry(b, bd=3, width=5))
        self.warna_rangkai = kolom(b, "Warna", ttk.Combobox(
            b, width=8, state="readonly", values=WARNA))
        b = baris(k)
        self.pilih_bunga.bind(
            "<<ComboboxSelected>>",
            lambda e: self.atur_warna(self.pilih_bunga, self.warna_rangkai))
        tombol(b, "Pilih", self.ambil_bunga)
        tombol(b, "Undo", self.undo)
        b = baris(k)
        self.ukuran_rangkai = kolom(b, "Ukuran", ttk.Combobox(
            b, width=10, state="readonly", values=UKURAN))
        self.susunan_rangkai = kolom(b, "Susunan", ttk.Combobox(
            b, width=12, state="readonly", values=SUSUNAN))
        for pilihan in (self.ukuran_rangkai, self.susunan_rangkai):
            pilihan.bind("<<ComboboxSelected>>", self.atur_bentuk)
        self.label_rangkaian = tk.Label(k, wraplength=480, justify="left")
        self.label_rangkaian.pack(anchor="w", pady=3)
        tombol(baris(k), "Serahkan buket", self.serahkan)

    def atur_warna(self, bunga, warna):
        """Isi pilihan warna sesuai bunga yang dipilih."""
        pilihan = warna_bunga(bunga.get())
        warna["values"] = pilihan
        if len(pilihan) == 1:
            warna.set(pilihan[0])
        elif warna.get() not in pilihan:
            warna.set("")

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
        self.label_modal = tk.Label(k)
        self.label_modal.pack(anchor="w")
        b = baris(k)
        self.bunga_beli = kolom(b, "Bunga", ttk.Combobox(b, width=14))
        self.jumlah_beli = kolom(b, "Jumlah", tk.Entry(b, bd=3, width=5))
        tombol(b, "Beli", self.beli)

    def buat_layar_custom(self, layar):
        self.kanvas_custom = buat_kanvas(layar)
        k = kotak(layar, "Permintaan pelanggan")
        b = baris(k)
        self.nama_custom = kolom(b, "Pelanggan", tk.Entry(b, bd=3, width=16))
        b = baris(k)
        self.ukuran_custom = kolom(b, "Ukuran", ttk.Combobox(
            b, width=10, state="readonly", values=UKURAN))
        self.susunan_custom = kolom(b, "Susunan", ttk.Combobox(
            b, width=12, state="readonly", values=SUSUNAN))
        for pilihan in (self.ukuran_custom, self.susunan_custom):
            pilihan.bind("<<ComboboxSelected>>",
                         lambda e: self.gambar_custom())
        self.ukuran_custom.set("Kecil")
        self.susunan_custom.set("Bulat")
        b = baris(k)
        self.ambil_custom = kolom(b, "Tanggal ambil", ttk.Combobox(
            b, width=12, state="readonly"))
        tk.Label(k, text="Kecil maks 5, Sedang 10, Besar 20 tangkai").pack(
            anchor="w")
        b = baris(k)
        self.bunga_custom = kolom(
            b, "Bunga", ttk.Combobox(b, width=14, state="readonly"))
        self.warna_custom = kolom(b, "Warna", ttk.Combobox(
            b, width=8, state="readonly", values=WARNA))
        self.bunga_custom.bind(
            "<<ComboboxSelected>>",
            lambda e: self.atur_warna(self.bunga_custom, self.warna_custom))
        b = baris(k)
        self.jumlah_custom = kolom(b, "Jumlah", tk.Entry(b, bd=3, width=5))
        tombol(b, "Masukkan", self.masukkan_custom)
        tombol(b, "Kosongkan", self.kosongkan_custom)
        self.draf_custom = DaftarBunga()
        self.label_custom = tk.Label(k, wraplength=430, justify="left")
        self.label_custom.pack(anchor="w", pady=3)
        tombol(baris(k), "Buat pesanan custom", self.pesan_custom)

    # ----- Aksi custom -----
    def gambar_custom(self):
        self.label_custom["text"] = f"Isi: {self.draf_custom.teks()}"
        gambar_buket(self.kanvas_custom, self.draf_custom,
                     self.ukuran_custom.get(), self.susunan_custom.get())

    def masukkan_custom(self):
        nama = self.bunga_custom.get()
        warna = self.warna_custom.get()
        if not nama or not warna:
            info("Pilih bunga dan warnanya.")
            return
        jumlah = angka(self.jumlah_custom.get())
        if jumlah is None:
            return
        maks = maks_tangkai(self.ukuran_custom.get())
        if self.draf_custom.total() + jumlah > maks:
            info(f"Ukuran ini maksimal {maks} tangkai.")
            return
        self.draf_custom.tambah(nama, jumlah, warna)
        self.gambar_custom()

    def kosongkan_custom(self):
        self.draf_custom = DaftarBunga()
        self.gambar_custom()

    def pesan_custom(self):
        pelanggan = self.nama_custom.get().strip()
        ukuran = self.ukuran_custom.get()
        if not pelanggan or self.draf_custom.head is None:
            info("Isi nama pelanggan dan minimal satu bunga.")
            return
        if self.draf_custom.total() > maks_tangkai(ukuran):
            info("Bunganya terlalu banyak untuk ukuran ini.")
            return
        pesanan = tambah_custom(self.toko, pelanggan, self.draf_custom,
                                ukuran, self.susunan_custom.get(),
                                self.ambil_custom.current() + 1)
        self.nama_custom.delete(0, "end")
        self.kosongkan_custom()
        self.segarkan()
        info(f"Masuk antrean. Harga Rp{pesanan.resep.harga}")

    def atur_bentuk(self, event=None):
        depan = self.toko.antrean.head
        if depan is not None:
            depan.ukuran_dipilih = self.ukuran_rangkai.get()
            depan.susunan_dipilih = self.susunan_rangkai.get()
        self.segarkan()

    # ----- Tampilan -----
    def segarkan(self):
        self.label_uang["text"] = f"Pendapatan: Rp{self.toko.pendapatan}"
        self.label_status["text"] = self.toko.status()
        self.label_modal["text"] = (
        f"Uang: Rp{self.toko.uang} | Harga beli: Rp{HARGA_BELI}/tangkai")

        # pilihan tanggal ambil ikut maju setiap ganti hari
        hari = self.toko.hari
        tanggal = (self.toko.tanggal(hari), self.toko.tanggal(hari + 1),
                   self.toko.tanggal(hari + 2))
        for pilihan in (self.ambil_resep, self.ambil_custom):
            lama = pilihan.get()
            pilihan["values"] = tanggal
            if lama not in tanggal:
                pilihan.current(0)

        self.list_rak.delete(0, "end")
        r = self.toko.rak.head
        while r is not None:
            self.list_rak.insert(
                "end", f"#{r.nomor} {r.pelanggan} - "
                       f"{self.toko.tanggal(r.hari_ambil)}")
            r = r.next

        self.list_stok.delete(0, "end")
        nama_bunga = ()
        p = self.toko.stok.head
        while p is not None:
            self.list_stok.insert("end", f"{p.nama}: {p.jumlah} tangkai")
            nama_bunga += (p.nama,)
            p = p.next
        for pilihan in (self.pilih_bunga, self.bunga_resep, self.bunga_beli,
                        self.bunga_custom):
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
                       f"(ambil {self.toko.tanggal(q.hari_ambil)}, "
                       f"salah: {q.salah})")
            q = q.next

        depan = self.toko.antrean.head
        if depan is None:
            self.label_pesanan["text"] = "Antrean kosong."
            self.label_rangkaian["text"] = "Rangkaian: (kosong)"
        else:
            self.label_pesanan["text"] = (
                f"{depan.pelanggan} memesan {depan.resep.nama}: "
                f"{depan.permintaan()}")
            self.label_rangkaian["text"] = (
                f"Rangkaian: {depan.rangkaian.teks()}")

        # ukuran, susunan, dan warna hanya dipakai pesanan custom
        custom = depan is not None and depan.custom()
        status = "readonly" if custom else "disabled"
        for pilihan in (self.warna_rangkai, self.ukuran_rangkai,
                        self.susunan_rangkai):
            pilihan["state"] = status
        self.ukuran_rangkai.set(depan.ukuran_dipilih if custom else "")
        self.susunan_rangkai.set(depan.susunan_dipilih if custom else "")
        if depan is None:
            gambar_buket(self.kanvas_rangkai, DaftarBunga(), "", "")
        else:
            gambar_buket(self.kanvas_rangkai, depan.rangkaian,
                         depan.ukuran_dipilih, depan.susunan_dipilih)
        self.gambar_custom()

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
        buat_pesanan(self.toko, pelanggan, resep,
                     self.ambil_resep.current() + 1)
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
        warna = ""
        if depan.custom():
            warna = self.warna_rangkai.get()
            if not warna:
                info("Pilih warna dulu.")
                return
        jumlah = angka(self.isian_jumlah.get())
        if jumlah is None:
            return
        if not pilih_bunga(self.toko, depan, nama, jumlah, warna):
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
        if hasil == "penuh":
            info("Jatah hari ini habis. Klik Tutup toko dulu.")
        elif hasil == "rak":
            info(f"Buket cocok, disimpan di rak. Diambil "
                 f"{self.toko.tanggal(depan.hari_ambil)}.")
        elif hasil == "cocok":
            info(f"Buket cocok! {depan.pelanggan} senang.")
            self.tampil_struk(depan)
        elif hasil == "ulang":
            info(f"{depan.pelanggan}: \"Ini bukan pesanan saya!\" "
                 "Rangkai ulang.")
        else:
            info(f"{depan.pelanggan} pergi. Pesanan dihapus.")

    def tampil_struk(self, pesanan):
        teks, nomor = pesanan.struk, pesanan.nomor
        layar = tk.Toplevel(bg=PINK)
        layar.title(f"Struk #{nomor}")
        kertas = tk.Label(layar, text=teks, justify="left", bg="white",
                          font=("Courier New", 10), bd=4, relief="ridge",
                          padx=12, pady=10)
        kertas.pack(padx=10, pady=10)
        bawah = tk.Frame(layar, bg=PINK)
        bawah.pack(pady=(0, 10))
        tombol(bawah, "Simpan (.txt)",
               lambda: self.simpan_struk(teks, nomor))
        tombol(bawah, "Tutup", layar.destroy)
        return layar

    def simpan_struk(self, teks, nomor):
        lokasi = filedialog.asksaveasfilename(
            defaultextension=".txt", initialfile=f"struk_{nomor}.txt",
            filetypes=(("File teks", "*.txt"),))
        if not lokasi:
            return
        with open(lokasi, "w", encoding="utf-8") as berkas:
            berkas.write(teks)
        info("Struk disimpan.")

    def tutup(self):
        nama, diambil = tutup_toko(self.toko)
        self.segarkan()
        pesan = f"Sekarang hari {self.toko.hari}, {self.toko.tanggal()}."
        if nama:
            pesan += f"\nBatal karena buket belum jadi: {nama}"
        p = diambil.head
        while p is not None:
            pesan += f"\n{p.pelanggan} mengambil buketnya."
            p = p.next
        info(pesan)
        p = diambil.head
        while p is not None:
            self.tampil_struk(p)
            p = p.next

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
        if not beli_stok(self.toko, nama, jumlah):
            info("Uang tidak cukup.")
        self.segarkan()


if __name__ == "__main__":
    jendela = tk.Tk()
    Aplikasi(jendela)
    jendela.mainloop()
