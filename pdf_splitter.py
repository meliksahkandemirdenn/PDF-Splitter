from PyPDF2 import PdfReader, PdfWriter
import sys
import os
import tkinter as tk
from tkinter import filedialog

def split_pdf(input_path, start_page, end_page, isExtract):
    try:
        reader = PdfReader(input_path)
        writer = PdfWriter()
        
        total_pages = len(reader.pages)
        
        # Sınır kontrolü (Boundary checks)
        if start_page < 0: start_page = 0
        if end_page >= total_pages: end_page = total_pages - 1
        
        if start_page > end_page:
            print(f"Hata: Başlangıç sayfası ({start_page+1}) bitiş sayfasından ({end_page+1}) büyük olamaz.")
            return

        # GUI penceresini gizle (Hide root window)
        root = tk.Tk()
        root.withdraw()
        # Pencerenin öne gelmesini sağla
        root.attributes('-topmost', True)

        pages_to_keep = []
        if isExtract:
            # Sadece aralığı al
            for i in range(start_page, end_page + 1):
                pages_to_keep.append(i)
        else:
            # Aralığı çıkar, diğerlerini al
            for i in range(total_pages):
                if i < start_page or i > end_page:
                    pages_to_keep.append(i)

        for p in pages_to_keep:
            writer.add_page(reader.pages[p])

        # Kayıt yeri seçme (Save As dialog)
        output_filename = filedialog.asksaveasfilename(
            title="PDF'i Kaydet",
            defaultextension=".pdf",
            filetypes=[("PDF Dosyaları", "*.pdf")],
            initialdir=os.path.dirname(input_path) if input_path else ".",
            initialfile=os.path.splitext(os.path.basename(input_path))[0] + "_split.pdf" if input_path else "output.pdf"
        )

        if output_filename:
            with open(output_filename, "wb") as f:
                writer.write(f)
            print(f"Başarılı! Dosya kaydedildi: {output_filename}")
        else:
            print("İşlem iptal edildi (Dosya kaydedilmedi).")
            
        root.destroy()

    except Exception as e:
        print(f"Bir hata oluştu: {e}")

if __name__=='__main__':
    # Argüman kontrolü
    if len(sys.argv) < 5:
        print("Kullanım: python pdf_splitter.py <pdf_yolu> <baslangic_sayfasi> <bitis_sayfasi> <True/False>")
        # Hata vermemesi için dummy değerler veya çıkış
        sys.exit(1)

    path=sys.argv[1] #kendisi
    s=sys.argv[2] #start, kaçıncı sayfadan başladığı
    e=sys.argv[3] #kaçıncı sayfada bittiği
    i=sys.argv[4]=="True" # o kısmı mı kaydetsin o kısım hariç mi 
    
    # Kullanıcı 1 tabanlı giriyor, fonksiyona 0 tabanlı gönderiyoruz
    split_pdf(path,  start_page=int(s)-1, end_page=int(e)-1, isExtract=i)
