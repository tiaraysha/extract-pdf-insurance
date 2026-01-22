import os
import google.generativeai as genai
import json
from docling import document_converter
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
PDF_FILE_PATH = os.getenv("PDF_FILE_PATH")

genai.configure(api_key=API_KEY)

def extract_insurance_data(pdf_path):
    print("1. Docling sedang membaca dan merapikan struktur PDF...")
    converter = document_converter.DocumentConverter()
    docling_result = converter.convert(pdf_path)
    clean_text = docling_result.document.export_to_markdown()

    print("2. Gemini sedang memetakan data ke format JSON...")
    model = genai.GenerativeModel(
        model_name='gemini-2.5-flash',
        generation_config={"response_mime_type": "application/json"}
    )

    prompt = f"""
    Tugas: Analisis seluruh gambar yang diberikan sebagai satu kesatuan dokumen dokumen asuransi.
    Ekstrak semua informasi yang relevan ke dalam SATU objek JSON tunggal.
    Jangan membuat list per halaman, gabungkan semua data ke struktur ini:

    {{
      "General_Information": {{"Ceding": "", "Treaty_Reas": "", "Addendum_Reas": "" "Tgl_Efektif_Perjanjian_Reas": "",
      "Nama_Product": "", "Kode_Product": "", "Basic/Rider": "", "Rider_Attached_to": "", "Keterangan": "",
      "Administrasi": "", "SOA": "", "Borderaux": ""}},

      "Product": {{"1.a: LOB": "", "1.b: Coverage": "", "1.c: Usia_Masuk_Min": "", "1.d: Usia_Masuk_Max": "", "1.e: Maksimum_Usia_Pertanggungan": "",
      "1.f: Uang_Pertanggungan_Min":"", "1.g: Uang_Pertanggungan_Max": "", "1.h: Mata_Uang": "","2.a: Ketentuan_Underwriting": "",
      "2.b: Batal_Otomatis_Usia": "". "2.c: Batal_Otomatis_UP": "", "2.d: Akumulasi_ABL_UP": "", "2.e: Alokasi_Retro_Or_Pool": "",
      "2.f: Waiting_Periode": "", "2.g: Survival_Period": "", "3.a: Kadaluwarsa_Pelaporan_Klaim": "", "3.b: Kadaluwarsa_Pelaporan_Dokum_Klaim": "",
      "3.c: Kadaluwarsa_Pelaporan_Dokumen_Klaim_Sejak": "", "3.d: Claim_Authority_Limit": ""}},

      "Premium_Calculation": {{"1.a: Metode_Perhitungan_Usia": "", "1.b: Usia_Dihitung_Setiap": "", "2.a: Skema_Reas": "", "2.b: Share_Ceding": "", "2.c: Retensi_Ceding": "", "2.d: Share_IndoRe": "",
      "2.e: Retensi_Indore": "", "2.f: Nama_2nd_Reas": "", "2.g: Share_2nd_Reas":"", "2.h: Retensi_2nd_Reas": "", "2.i: Nama_Retro": "", "2.j: Share_Retro": "", "2.k: Retensi_Retro", "2.l: Akumulasi_UP": "",
      "3.a: Jenis_Kelamin", "3.b: Smoking_Or_Non_Smoking": "", "3.c: Bentuk_Rate": "". "3.d: Satuan_Rate": "", "3.e: Periode_Rate": "", "4.a: Cara_Pembayaran":"", "4.b: Modal_Factor":"", "4.c: Jumlah_Risiko_Awal": "",
      "4.d: NAAR": "", "5.a: Komisi_Reas":"", "5.b: Profit_Share": ""}}
    }}
    Jika informasi tersebar di beberapa halaman, gabungkan. Jika tidak ada, isi "N/A".


    DATA MENTAH DARI DOCLING:
    {clean_text}
    """

    try:
        response = model.generate_content(prompt)

        final_data = json.loads(response.text)

        with open("ekstraksi_docling.json", "w") as f:
            json.dump(final_data, f, indent=4)

        print("\nBERHASIL! Data telah diekstrak dengan akurasi tinggi.")
        print("File tersimpan sebagai: ekstraksi_docling.json")
        return final_data

    except Exception as e:
        print(f"Terjadi kesalahan saat pemrosesan Gemini: {e}")

pdf_file = PDF_FILE_PATH
extract_insurance_data(pdf_file)