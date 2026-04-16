# Sistem Pakar Diagnosa Kerusakan Komputer/Laptop

Nama    : Amalia Maharani Andessy
NIM     : H1D024032

## Deskripsi

Program ini merupakan sistem pakar berbasis Python yang digunakan untuk mendiagnosa kerusakan pada komputer atau laptop berdasarkan gejala yang dialami oleh pengguna. Sistem akan menanyakan beberapa pertanyaan, kemudian mencocokkan jawaban pengguna dengan basis pengetahuan untuk menentukan kemungkinan kerusakan.

---

## Tujuan

* Mengimplementasikan konsep sistem pakar
* Memahami penggunaan knowledge base dan inference engine
* Membantu pengguna mengidentifikasi kerusakan komputer secara sederhana

---

## Konsep yang Digunakan

### Knowledge Base

Berisi data kerusakan, gejala, batas minimum kecocokan, dan solusi. Data disimpan dalam bentuk dictionary sehingga mudah dikembangkan.

### Inference Engine

Program menggunakan metode forward chaining dengan langkah:

1. Mengumpulkan gejala dari pengguna
2. Mencocokkan dengan knowledge base
3. Menghitung jumlah kecocokan
4. Menentukan hasil diagnosa berdasarkan batas minimum
5. Mengurutkan hasil dari kecocokan tertinggi

---

## Fitur

* Diagnosa berdasarkan gejala
* Menampilkan lebih dari satu kemungkinan kerusakan
* Menggunakan persentase kecocokan
* Menampilkan solusi untuk setiap kerusakan
* Menangani kondisi jika tidak ada hasil

---

## Daftar Kerusakan

* RAM Rusak
* Overheat (Prosesor)
* Hardisk Corrupt
* VGA / GPU Bermasalah
* Power Supply (PSU) Lemah
* Motherboard Rusak

---

## Cara Kerja Program

Program akan menampilkan pertanyaan satu per satu. Pengguna menjawab dengan:

* y untuk Ya
* t untuk Tidak

Setelah semua pertanyaan dijawab, sistem akan menampilkan hasil diagnosa beserta solusi.

---

## Penanganan Jika Tidak Ada Hasil

Jika gejala yang dipilih tidak memenuhi kriteria, sistem akan menampilkan bahwa kerusakan tidak terdeteksi dan menyarankan untuk memeriksa lebih lanjut ke teknisi.

---