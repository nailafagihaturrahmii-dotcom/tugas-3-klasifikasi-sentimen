### Tugas 3 – Klasifikasi Sentimen Ulasan E-Commerce Bahasa Indonesia

**Nama :** Naila Fagihaturrahmi
**NIM  :** 25146019

## Ini tugas tentang apa?
Di tugas ini saya membuat program yang bisa menebak sentimen (misalnya positif atau negatif) dari ulasan produk e-commerce berbahasa Indonesia.
Datanya sama dengan Tugas 2, jadi hasil preprocessing dari Tugas 2 langsung saya pakai lagi.

Yang dikerjakan:
1. Membagi data: 80% training dan 20% testing
2. Mengubah teks jadi angka dengan TF-IDF
3. Membuat 3 model: Naive Bayes (MultinomialNB), Logistic Regression, dan SVM
4. Menilai tiap model dengan Accuracy, Precision, Recall, dan F1-Score
5. Menampilkan Confusion Matrix tiap model
6. Membandingkan ketiganya dan memilih model terbaik

## Isi repository
| File | Fungsinya |
|------|-----------|
| `Tugas3_Klasifikasi_Sentimen.ipynb` | Notebook utama berisi seluruh kode dan hasilnya |
| `hasil_preprocessing.csv` | Dataset hasil preprocessing Tugas 2 |
| `Laporan_Tugas3_Naila_Fagihaturrahmi_25146019.pdf` | Laporan dalam bentuk PDF |
| `make_report.py` | Script untuk membuat laporan PDF otomatis dari hasil notebook |
| `requirements.txt` | Daftar library yang dibutuhkan |

## Cara menjalankan
```bash
pip install -r requirements.txt
jupyter notebook Tugas3_Klasifikasi_Sentimen.ipynb
```
Lalu klik **Run All** supaya semua sel berjalan dari atas sampai bawah.
