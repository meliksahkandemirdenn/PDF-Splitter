========================================================
       PDF AYIRICI (SPLITTER) - KURULUM KILAVUZU
========================================================

Bu aracı başka bir bilgisayarda çalıştırmak için aşağıdaki adımları
takip etmeniz yeterlidir.

1. ADIM: PYTHON KURULUMU
--------------------------------------------------------
Eğer bilgisayarınızda Python yüklü değilse:
1. https://www.python.org/downloads/ adresine gidin.
2. "Download Python" butonuna tıklayıp indirin.
3. Kurulumu başlatın.
   ÖNEMLİ: Kurulum ekranının altındaki "Add Python to PATH" 
   kutucuğunu MUTLAKA işaretleyin.
4. "Install Now" diyerek kurulumu tamamlayın.

2. ADIM: GEREKLİ KÜTÜPHANENİN YÜKLENMESİ
--------------------------------------------------------
Bu programın çalışması için 'PyPDF2' kütüphanesi gereklidir.
Bu klasörün içinde yer alan 'YUKLE.bat' (eğer varsa) dosyasına
çift tıklayarak otomatik yükleyebilirsiniz.

Manuel yüklemek isterseniz:
1. Bu klasörün içinde boş bir yere Shift tuşuna basılı tutarak
   Sağ Tık yapın ve "PowerShell penceresini buradan aç" veya
   "Komut penceresini burada aç" seçeneğine tıklayın.
2. Açılan siyah ekrana şu komutu yazıp Enter'a basın:
   
   pip install -r requirements.txt

   (Alternatif olarak: pip install PyPDF2)

3. ADIM: PROGRAMIN KULLANIMI
--------------------------------------------------------
Nasıl Kullanılır?
   1. `BASLAT.bat` dosyasına çift tıklayın.
   2. Açılan siyah ekrana PDF dosyanızı sürükleyip bırakın (veya yolunu yapıştırın) ve Enter'a basın.
   3. Başlangıç ve Bitiş sayfa numaralarını girin (Örn: 1 ve 10).
   4. Mod seçimi yapın:
       * 1'i seçerseniz: Sadece o sayfaları alır (Extract).
       * 2'yi seçerseniz: O sayfaları siler, gerisini alır (Remove).
   5. Son olarak bir pencere açılacak ve yeni dosyanın nereye kaydedileceğini seçmenizi isteyecektir.
