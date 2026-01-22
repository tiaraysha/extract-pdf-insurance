# Ekstraksi PDF to JSON
Proyek ini bertujuan untuk mengotomatisasi ekstraksi informasi dari dokumen polis atau perjanjian asuransi yang kompleks ke dalam format terstruktur (JSON) yang siap dipetakan ke template Excel.

## 🛠️ Konfigurasi 
python3 -m venv venv
**Linux:** source venv/bin/activate
**Windows:** venv\Scripts\activate

pip install -r requirements.txt

## 🔗 Setup Environment
1. Buat file `.env` di root direktori.
2. Tambahkan konfigurasi berikut:
   ```env
   GEMINI_API_KEY=your_api_key_here
   PDF_FILE_PATH=your_file_name.pdf

## ⏳ Alur Kerja
**1. Metode Docling (Default)**
Menggunakan library Docling untuk mengenali struktur dokumen (tabel, heading, paragraph) secara lebih cerdas sebelum dikirim ke LLM.
- Kelebihan: Sangat baik dalam menjaga struktur tabel yang kompleks di dalam PDF.
- Output: Markdown yang bersih untuk konteks Gemini.

**2. Metode pdf2image (Alternative)**
Mengonversi setiap halaman PDF menjadi gambar (OCR-based approach).
- Kelebihan: Berguna jika PDF berupa hasil scan atau memiliki format visual yang sangat kaku.
- Persyaratan tambahan: Memerlukan poppler terinstal di sistem.

## 🔥 Cara Mendapatkan Google Gemini API Key
- Kunjungi Google AI Studio.
- **Link:** https://aistudio.google.com/
- Login dengan akun Google Anda.
- Klik tombol "Get API Key".
- Klik "Create API key in new project".
- Salin API Key tersebut ke dalam skrip pada bagian **genai.configure(api_key="ISI_DISINI").**

## 📝 Catatan
- Model: Menggunakan gemini-2.5-flash (atau versi terbaru) untuk kecepatan pemrosesan dan akurasi tinggi.
- Handling N/A: Jika informasi tidak ditemukan dalam PDF, sistem secara otomatis akan mengisi nilai dengan "N/A".

## ▶️ Menjalankan
1. Masukkan file PDF asuransi ke dalam folder yang sama.
2. Update `PDF_FILE_PATH` sesuai nama file yang akan di esktrak.
3. Jalankan perintah:
    **With docling:** python main_docling.py

    **Without docling:** python main_pdf2image.py
