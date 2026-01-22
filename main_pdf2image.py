import os
import google.generativeai as genai
import PIL.Image
import json
from pdf2image import convert_from_path
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
PDF_FILE_PATH = os.getenv("PDF_FILE_PATH")

genai.configure(api_key=API_KEY)

def extract_text_from_pdf(pdf_path):
    images = convert_from_path(pdf_path)

    model = genai.GenerativeModel(
        model_name='gemini-2.5-flash',
        generation_config={"response_mime_type": "application/json"}
        )

    prompt = """
    Tugas: Analisis seluruh gambar yang diberikan sebagai satu kesatuan dokumen dokumen asuransi.
    Ekstrak semua informasi yang relevan ke dalam SATU objek JSON tunggal.
    Jangan membuat list per halaman, gabungkan semua data ke struktur ini:

    {
      "General_Information": {"Ceding": "", "Treaty_Reas": "", "Addendum_Reas": "" "Tgl_Efektif_Perjanjian_Reas": "",
      "Nama_Product": "", "Kode_Product": "", "Basic/Rider": "", "Rider_Attached_to": "", "Keterangan": "",
      "Administrasi": "", "SOA": "", "Borderaux": ""},

      "Product": {"1.a: LOB": "", "1.b: Coverage": "", "1.c: Usia_Masuk_Min": "", "1.d: Usia_Masuk_Max": "", "1.e: Maksimum_Usia_Pertanggungan": "",
      "1.f: Uang_Pertanggungan_Min":"", "1.g: Uang_Pertanggungan_Max": "", "1.h: Mata_Uang": "","2.a: Ketentuan_Underwriting": "",
      "2.b: Batal_Otomatis_Usia": "". "2.c: Batal_Otomatis_UP": "", "2.d: Akumulasi_ABL_UP": "", "2.e: Alokasi_Retro_Or_Pool": "",
      "2.f: Waiting_Periode": "", "2.g: Survival_Period": "", "3.a: Kadaluwarsa_Pelaporan_Klaim": "", "3.b: Kadaluwarsa_Pelaporan_Dokum_Klaim": "",
      "3.c: Kadaluwarsa_Pelaporan_Dokumen_Klaim_Sejak": "", "3.d: Claim_Authority_Limit": ""},

      "Premium_Calculation": {"1.a: Metode_Perhitungan_Usia": "", "1.b: Usia_Dihitung_Setiap": "", "2.a: Skema_Reas": "", "2.b: Share_Ceding": "", "2.c: Retensi_Ceding": "", "2.d: Share_IndoRe": "",
      "2.e: Retensi_Indore": "", "2.f: Nama_2nd_Reas": "", "2.g: Share_2nd_Reas":"", "2.h: Retensi_2nd_Reas": "", "2.i: Nama_Retro": "", "2.j: Share_Retro": "", "2.k: Retensi_Retro", "2.l: Akumulasi_UP": "",
      "3.a: Jenis_Kelamin", "3.b: Smoking_Or_Non_Smoking": "", "3.c: Bentuk_Rate": "". "3.d: Satuan_Rate": "", "3.e: Periode_Rate": "", "4.a: Cara_Pembayaran":"", "4.b: Modal_Factor":"", "4.c: Jumlah_Risiko_Awal": "",
      "4.d: NAAR": "", "5.a: Komisi_Reas":"", "5.b: Profit_Share": ""}
    }
    Jika informasi tersebar di beberapa halaman, gabungkan. Jika tidak ada, isi "N/A".
    """

    print("Sedang mengekstrak seluruh informasi (ini mungkin memakan waktu)...")

    content = [prompt] + images

    try:
        response = model.generate_content(content)

        data_akhir = json.loads(response.text)

        with open("ekstraksi_tanpa_docling.json", "w") as f:
            json.dump(data_akhir, f, indent=4)

        print("Berhasil! Seluruh dokumen telah dirangkum dalam 'ekstraksi_tanpa_docling.json'")
        return data_akhir

    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

extract_text_from_pdf(PDF_FILE_PATH)