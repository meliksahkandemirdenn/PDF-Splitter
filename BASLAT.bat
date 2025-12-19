@echo off
chcp 65001 > nul
cls
color 0A
echo ========================================================
echo           PDF AYIRICI / SPLITTER (NotebookLM icin)
echo ========================================================
echo.
echo Bu arac, secilen PDF dosyasini belirli sayfa araliklarina
echo gore bolmenizi veya o araligi cikarmanizi saglar.
echo.

:ask_file
set /p input_file="[1] PDF Dosyasini Surukle ve Birak (veya yolunu yaz): "
:: Tirnak isaretlerini temizle
set input_file=%input_file:"=%
if "%input_file%"=="" goto ask_file

echo.
echo [2] Sayfa Araligi (Ornek: Ilk 10 sayfa icin 1 ve 10 girin)
set /p start_page="    Baslangic Sayfasi: "
set /p end_page="    Bitis Sayfasi: "

echo.
echo [3] Islem Modu
echo     [1] Sadece bu araligi KAYDET (Extract)
echo     [2] Bu araligi SIL, kalanlari kaydet (Remove)
set /p mode_choice="    Seciminiz (1 veya 2): "

if "%mode_choice%"=="1" (
    set extract_mode=True
) else (
    set extract_mode=False
)

echo.
echo --------------------------------------------------------
echo Ayarlar dogrulaniyor ve islem baslatiliyor...
echo Acilan pencereden dosyanin nereye kaydedilecegini secin.
echo --------------------------------------------------------
echo.

python "%~dp0pdf_splitter.py" "%input_file%" %start_page% %end_page% %extract_mode%

echo.
echo Islem tamamlandi.
echo.
pause
