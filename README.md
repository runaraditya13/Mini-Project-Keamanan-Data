# 🔐 AES-256 Crypto Tool

Ini adalah skrip Python sederhana untuk mengenkripsi dan mendekripsi data menggunakan **AES-256** (mode CBC).

Alat ini memiliki menu interaktif yang memungkinkan Anda memilih untuk mengenkripsi/mendekripsi teks yang diketik langsung di terminal atau mengenkripsi/mendekripsi file secara keseluruhan.

## 🚀 Fitur

* **Enkripsi & Dekripsi**: Mendukung dua mode operasi.
* **Dua Sumber Input**:
    * **Teks**: Input manual langsung dari terminal (Ciphertext dalam format Hex).
    * **File**: Mengenkripsi/mendekripsi file apa saja (contoh: `.txt`, `.jpg`, `.zip`).
* **Keamanan**:
    * Menggunakan **PBKDF2** dengan **Salt** acak untuk membuat kunci yang kuat dari password Anda.
    * Menggunakan **IV** acak untuk setiap proses enkripsi.
    * Menggunakan **PKCS7 Padding** untuk data.

## ⚙️ Kebutuhan

* Python 3.x
* Library `pycryptodome`

## 📦 Instalasi

Sebelum menjalankan skrip, Anda harus menginstal library `pycryptodome` terlebih dahulu. Buka terminal Anda dan jalankan perintah berikut:

```bash
pip install pycryptodome
```

## ▶️ Cara Menjalankan Program

Ini adalah bagian terpenting. Program ini **harus dijalankan dari folder tempat file-filenya disimpan** agar ia bisa menemukan file yang ingin Anda enkripsi/dekripsi.

1.  Buka terminal Anda (Command Prompt, PowerShell, atau terminal bawaan VS Code).
2.  **PENTING:** Pindah direktori (gunakan `cd`) ke folder tempat Anda menyimpan file `crypto_tool.py` dan file data Anda.

    * **Contoh (sesuai path Anda):**
        ```bash
        cd "C:\Users\runar\iCloudDrive\KULIAH\TUGAS TUGAS\Tugas Keamanan Data"
        ```
    * *(Gunakan tanda kutip `"` jika path Anda mengandung spasi).*

3.  Setelah *prompt* terminal Anda menunjukkan bahwa Anda berada di folder yang benar, jalankan skrip dengan perintah:
    ```bash
    python crypto_tool.py
    ```

## 📋 Cara Penggunaan

Setelah program berjalan, Anda akan melihat menu utama:
--- AES-256 Crypto Tool --- Pilih mode operasi:

1. Enkripsi
2. Dekripsi
3. Keluar Masukkan
4. pilihan (1/2/3):


1.  Pilih `1` untuk **Enkripsi** atau `2` untuk **Dekripsi**.
2.  Program akan menanyakan sumber data:
    * `1. Teks`: Anda akan diminta mengetik teks langsung di terminal.
    * `2. File`: Anda akan diminta memasukkan **nama file** yang ada di folder tersebut.
3.  Masukkan password Anda (saat diketik, password tidak akan terlihat).
4.  Program akan memproses data Anda:
    * **Mode Teks**: Akan mencetak hasil (ciphertext/plaintext) ke terminal.
    * **Mode File**: Akan membuat file output baru (misal: `data.enc` atau `data_didekripsi.txt`) di folder yang sama.
