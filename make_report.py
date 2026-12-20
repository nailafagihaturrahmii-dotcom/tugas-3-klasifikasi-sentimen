"""
Membuat laporan PDF otomatis dari hasil notebook.

Cara pakai (setelah notebook dijalankan sampai selesai):
    python make_report.py --github "https://github.com/nailafagihaturrahmii-dotcom/tugas-3-klasifikasi-sentimen" \
                          --matkul "Natural Language Processing" --dosen "Teuku Rizky Noviandy, S.Kom., M.Kom"
"""
import argparse, json, os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader

ap = argparse.ArgumentParser()
ap.add_argument("--github", default="(isi link GitHub)")
ap.add_argument("--matkul", default="(isi mata kuliah)")
ap.add_argument("--dosen", default="(isi nama dosen)")
ap.add_argument("--out", default="Laporan_Tugas3_Naila_Fagihaturrahmi_25146019.pdf")
a = ap.parse_args()

NAMA, NIM = "Naila Fagihaturrahmi", "25146019"
HAS = os.path.exists("hasil_evaluasi.csv") and os.path.exists("info_data.json")

ss = getSampleStyleSheet()
body = ParagraphStyle("b", parent=ss["Normal"], fontSize=11, leading=17, alignment=4, spaceAfter=6)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=15, spaceBefore=12, spaceAfter=6)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=12.5, spaceBefore=8, spaceAfter=4)
title = ParagraphStyle("t", parent=ss["Title"], fontSize=19, leading=25)
center = ParagraphStyle("c", parent=ss["Normal"], alignment=1, fontSize=11.5, leading=18)
RED = "<font color='#B00020'>%s</font>"

def P(t, st=body): return Paragraph(t, st)

def img(path, width=15.5*cm):
    iw, ih = ImageReader(path).getSize()
    return Image(path, width=width, height=width*ih/iw)

def tbl(data, widths):
    t = Table(data, colWidths=widths, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1F3A5F")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("GRID",(0,0),(-1,-1),0.5,colors.grey),
        ("ALIGN",(1,0),(-1,-1),"CENTER"), ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("FONTSIZE",(0,0),(-1,-1),10),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),
    ]))
    return t

# ---------- data hasil ----------
if HAS:
    import pandas as pd
    res = pd.read_csv("hasil_evaluasi.csv", index_col=0)
    info = json.load(open("info_data.json"))
    best = res["F1-Score"].idxmax(); worst = res["F1-Score"].idxmin()
    fmt = lambda v: f"{v:.4f}"
    n_data, n_tr, n_te = info["n_data"], info["n_train"], info["n_test"]
    lab_txt = ", ".join(f"{k} ({v} data)" for k, v in info["label_counts"].items())
    rows = [["Model","Accuracy","Precision","Recall","F1-Score"]] + \
           [[m]+[fmt(r[c]) for c in ["Accuracy","Precision","Recall","F1-Score"]] for m, r in res.iterrows()]
    gap = res.loc[best,"F1-Score"] - res.loc[worst,"F1-Score"]
else:
    n_data = n_tr = n_te = lab_txt = None
    best = None
    rows = [["Model","Accuracy","Precision","Recall","F1-Score"]] + \
           [[m,"...","...","...","..."] for m in ["Naive Bayes (MultinomialNB)","Logistic Regression","SVM (Linear)"]]

explain = {
 "Naive Bayes (MultinomialNB)": "Naive Bayes menghitung peluang sebuah ulasan masuk ke suatu kelas dari kata-kata yang muncul. Modelnya sederhana dan cepat, tetapi menganggap setiap kata berdiri sendiri, padahal dalam kalimat kata-kata saling berkaitan.",
 "Logistic Regression": "Logistic Regression mencari batas pemisah antar kelas dan menghasilkan peluang untuk tiap kelas. Model ini stabil dan cukup cocok untuk data teks hasil TF-IDF.",
 "SVM (Linear)": "SVM mencari batas pemisah dengan jarak (margin) terbesar antar kelas. Pada data teks yang fiturnya sangat banyak seperti TF-IDF, SVM linear biasanya bekerja dengan baik.",
}

# ---------- isi dokumen ----------
s = []
s += [Spacer(1,3*cm), P("LAPORAN TUGAS 3", title),
      P("Klasifikasi Sentimen Ulasan E-Commerce Berbahasa Indonesia<br/>"
        "dengan TF-IDF, Naive Bayes, Logistic Regression, dan SVM", center),
      Spacer(1,2*cm),
      P(f"<b>Nama</b> : {NAMA}<br/><b>NIM</b> : {NIM}<br/><b>Mata Kuliah</b> : {a.matkul}<br/><b>Dosen Pengampu</b> : {a.dosen}", center),
      Spacer(1,1.5*cm),
      P(f"<b>Link GitHub</b><br/>{a.github}", center), PageBreak()]

s += [P("1. Pendahuluan", h1),
      P("Di tugas ini saya membuat program yang bisa menebak sentimen sebuah ulasan produk e-commerce berbahasa Indonesia, "
        "misalnya apakah ulasan itu bernada positif atau negatif. Untuk itu saya membandingkan tiga model, yaitu "
        "Naive Bayes (MultinomialNB), Logistic Regression, dan Support Vector Machine (SVM). "
        "Datanya sama dengan Tugas 2, jadi hasil preprocessing dari Tugas 2 langsung saya pakai lagi."),
      P("2. Dataset dan Preprocessing", h1)]
if HAS:
    s += [P(f"Dataset yang dipakai berisi <b>{n_data} ulasan</b> dengan label: {lab_txt}. "
            "Teks ulasan sudah melewati tahap preprocessing di Tugas 2 (misalnya membersihkan teks, mengubah ke huruf kecil, "
            "menghapus kata yang kurang bermakna, dan sejenisnya), jadi pada tugas ini teks langsung dipakai tanpa diproses ulang.")]
else:
    s += [P("Dataset yang dipakai berisi " + RED % "[jumlah data]" + " ulasan dengan label " + RED % "[daftar label]" + ". "
            "Teks sudah melewati preprocessing di Tugas 2, jadi langsung dipakai tanpa diproses ulang.")]

s += [P("3. Langkah Pengerjaan", h1),
      P("<b>a. Membagi data.</b> Data dibagi 80% untuk training (bahan belajar model) dan 20% untuk testing (bahan ujian). "
        "Saya memakai <i>stratify</i> supaya perbandingan jumlah tiap label tetap seimbang di kedua bagian." +
        (f" Hasilnya: {n_tr} data training dan {n_te} data testing." if HAS else "")),
      P("<b>b. Ekstraksi fitur TF-IDF.</b> Karena komputer hanya mengerti angka, teks diubah jadi angka dengan TF-IDF. "
        "TF-IDF memberi bobot lebih besar pada kata yang penting dalam sebuah ulasan. Pengaturan yang dipakai: "
        "maksimal 5000 fitur, unigram dan bigram. TF-IDF hanya dilatih dari data training agar data testing tidak 'bocor' ke model."),
      P("<b>c. Membangun tiga model.</b> Naive Bayes (MultinomialNB), Logistic Regression, dan SVM linear (LinearSVC)."),
      P("<b>d. Evaluasi.</b> Memakai Accuracy (berapa persen tebakan yang benar), Precision (seberapa tepat tebakan suatu kelas), "
        "Recall (seberapa banyak data suatu kelas yang berhasil ditemukan), dan F1-Score (gabungan Precision dan Recall), "
        "serta Confusion Matrix. Precision, Recall, dan F1 memakai rata-rata weighted."),
      PageBreak(), P("4. Hasil dan Pembahasan", h1), P("4.1 Hasil Evaluasi Ketiga Model", h2)]
if not HAS:
    s += [P(RED % "[Angka belum terisi. Jalankan notebook sampai selesai, lalu jalankan make_report.py lagi.]")]
s += [tbl(rows, [5.6*cm,2.4*cm,2.4*cm,2.4*cm,2.4*cm]), Spacer(1,10), P("4.2 Confusion Matrix", h2)]
if HAS and os.path.exists("confusion_matrix.png"):
    s += [img("confusion_matrix.png"),
          P("Angka di diagonal adalah tebakan yang benar, sedangkan angka di luar diagonal adalah tebakan yang salah. "
            "Semakin besar angka di diagonal, semakin bagus modelnya.")]
else:
    s += [P(RED % "[Gambar confusion matrix akan muncul otomatis setelah notebook dijalankan.]")]
s += [PageBreak(), P("4.3 Perbandingan Performa", h2)]
if HAS and os.path.exists("perbandingan_model.png"):
    s += [img("perbandingan_model.png", 13.5*cm)]
if HAS:
    ranking = res["F1-Score"].sort_values(ascending=False)
    urut = ", ".join(f"{m} ({v:.4f})" for m, v in ranking.items())
    s += [P(f"Kalau diurutkan dari F1-Score tertinggi: {urut}. "
            f"Selisih antara model terbaik dan terendah adalah {gap:.4f}" +
            (", jadi performa ketiganya cukup mirip." if gap < 0.02 else ", jadi ada perbedaan yang cukup terlihat antar model.")),
          P("4.4 Model Terbaik", h2),
          P(f"Model terbaik adalah <b>{best}</b> dengan Accuracy {res.loc[best,'Accuracy']:.4f}, Precision {res.loc[best,'Precision']:.4f}, "
            f"Recall {res.loc[best,'Recall']:.4f}, dan F1-Score {res.loc[best,'F1-Score']:.4f}. " + explain[best]),
          P(f"Sebagai pembanding, model dengan F1-Score paling rendah adalah {worst} ({res.loc[worst,'F1-Score']:.4f}). " + explain[worst]),
          P("5. Kesimpulan", h1),
          P(f"Ketiga model berhasil dibangun dan diuji pada {n_te} data testing. Berdasarkan F1-Score, <b>{best}</b> adalah model paling baik "
            f"untuk data ulasan e-commerce ini. Ke depannya hasil bisa ditingkatkan dengan menambah data, menyeimbangkan jumlah tiap label, "
            "atau mencoba tuning parameter model.")]
else:
    s += [P(RED % "[Pembahasan dan model terbaik akan terisi otomatis setelah notebook dijalankan.]"), P("5. Kesimpulan", h1),
          P(RED % "[Kesimpulan akan terisi otomatis.]")]
s += [P("6. Link GitHub", h1),
      P(f"Semua kode (file .ipynb) dan README yang berisi nama dan NIM ada di repository berikut:<br/><b>{a.github}</b>")]
SimpleDocTemplate(a.out, pagesize=A4, leftMargin=2.5*cm, rightMargin=2.5*cm, topMargin=2.3*cm, bottomMargin=2.3*cm).build(s)
print("Laporan dibuat:", a.out, "(dengan hasil asli)" if HAS else "(template, hasil belum terisi)")
