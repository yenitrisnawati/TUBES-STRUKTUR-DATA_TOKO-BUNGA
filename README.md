# Toko Bunga YENAPUT

Simulasi pesanan buket dengan sistem PO (pre-order). Pemain berperan sebagai florist: menerima pesanan, merangkai buket, dan menjaga stok agar pelanggan tidak kecewa.

Tugas Besar Struktur Data, Semester Ganjil 2026/2027.

## Identitas

|No| Nama | NIM | Kelas |
|---|---|---|---|
|1.| Yeni Trisnawati | 108102530001 | DS-05-01 |
|2.| Naura Alifa Hernawan | 108102500013 | DS-05-01 |
|3.| Putu Wijiati | 108102500019 | DS-05-01 |

## Game Sumber

Mekanik terinspirasi dari Happy Petals Flower Shop (https://samivonne.itch.io/happy-petals-flower-shop): menerima pesanan pelanggan lalu merangkai bunga. Pengecekan rangkaian, stok, uang toko, sistem PO, batas jatah harian, undo, dan pesanan custom adalah tambahan pada simulasi ini.

## Fitur

- Kelola resep buket: lihat, tambah, cari, hapus
- Cari buket berdasarkan bunga
- Pesanan dari resep, dengan pilihan tanggal ambil (hari ini sampai 2 hari lagi)
- Pesanan custom: bunga, warna, ukuran, dan susunan
- Rangkai buket dengan undo
- Rak buket siap diambil, diambil otomatis saat tanggalnya tiba
- Stok bunga: lihat dan beli memakai uang toko
- Struk pesanan yang bisa disimpan ke file `.txt`
- Pendapatan dan jumlah pelanggan kecewa

## Aturan Main

- Buket cocok dan tanggal ambilnya hari ini: stok berkurang, pendapatan bertambah, struk muncul.
- Buket cocok untuk hari lain: stok berkurang, buket masuk rak. Pendapatan bertambah saat diambil.
- Salah pertama: pelanggan memberi peringatan, buket boleh dirangkai ulang.
- Salah kedua: pelanggan pergi dan pesanan dihapus.
- Buket belum jadi sampai tanggal ambil lewat: pesanan batal.
- Maksimal 3 buket jadi per hari. Tombol **Tutup toko** memindahkan ke hari berikutnya.
- Modal awal Rp100.000. Membeli stok Rp3.000 per tangkai; pembayaran pelanggan menambah uang.
- Hari 1 mengikuti tanggal komputer.
- Warna mengikuti jenis bunga: Mawar (Merah, Pink, Putih, Kuning), Tulip (semua warna), Lili (Putih, Pink, Kuning), Matahari (Kuning), Baby Breath (Putih, Pink).
- Pesanan custom: Kecil maksimal 5 tangkai, Sedang 10, Besar 20. Harga Rp7.000 per tangkai ditambah bungkus Rp10.000 / Rp20.000 / Rp30.000.

## Struktur Data

| Struktur data | Dipakai untuk | Operasi utama |
|---|---|---|
| Queue | Antrean pesanan | enqueue, dequeue, hapus pesanan yang telat |
| Stack | Undo pilihan bunga | push, pop |
| Multi linked list | Resep buket (parent) dan bunga beserta jumlahnya (child) | tambah, cari, hapus resep, telusur bunga |
| Singly linked list | Stok bunga | tambah, cari, ubah jumlah |
| Singly linked list | Rak buket siap diambil | tambah, telusur, hapus yang jatuh tempo |

Semua struktur data dibuat sendiri memakai node dan referensi, tanpa `list`, `dict`, atau `deque` sebagai pengganti.

## Cara Menjalankan

Kebutuhan: Python 3.8 atau lebih baru. Tidak perlu memasang library tambahan (versi GUI memakai Tkinter bawaan Python).

Letakkan `toko_bunga.py` dan `toko_bunga_gui.py` di folder yang sama, lalu jalankan dari folder tersebut.

Versi console:

```
python toko_bunga.py
```

Versi GUI:

```
python toko_bunga_gui.py
```

## Cara Menggunakan (contoh)

1. Tambah pesanan dan pilih tanggal ambil.
2. Rangkai buket pesanan terdepan sesuai resep. Gunakan undo jika salah pilih.
3. Serahkan buket.
4. Cek stok dan pendapatan.
5. Tutup toko untuk pindah hari.

Data hanya disimpan selama program berjalan.

## Penggunaan AI

Pada tahap perencanaan, kami sempat berdiskusi dengan AI (Claude) untuk mencari gambaran awal dan alternatif ide fitur. Adapun penerapan ide, aturan main, hingga penyelesaian kendala seperti sistem PO dan rak siap diambil, menu Tutup toko untuk pindah hari, serta perbedaan bentuk bunga di GUI sepenuhnya berasal dari pemikiran kelompok kami.