import sys
import getpass
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes

def pkcs7_pad(data: bytes, block_size: int = 16) -> bytes:
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len]) * pad_len

def pkcs7_unpad(data: bytes) -> bytes:
    try:
        pad_len = data[-1]
        if pad_len < 1 or pad_len > 16:
            raise ValueError("Invalid padding length")
        if data[-pad_len:] != bytes([pad_len]) * pad_len:
            raise ValueError("Invalid PKCS7 padding bytes")
        return data[:-pad_len]
    except (IndexError, TypeError):
        raise ValueError("Invalid padding or data format")

def derive_key(password: str, salt: bytes, iterations: int = 100_000) -> bytes:
    return PBKDF2(password.encode('utf-8'), salt, dkLen=32, count=iterations)

def encrypt_bytes(plaintext: bytes, password: str) -> bytes:
    salt = get_random_bytes(16)
    key = derive_key(password, salt)
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded = pkcs7_pad(plaintext, 16)
    ct = cipher.encrypt(padded)
    return salt + iv + ct

def decrypt_bytes(blob: bytes, password: str) -> bytes:
    try:
        salt = blob[:16]
        iv = blob[16:32]
        ct = blob[32:]
        key = derive_key(password, salt)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded = cipher.decrypt(ct)
        return pkcs7_unpad(padded)
    except ValueError as e:
        raise ValueError(f"Dekripsi gagal. Kemungkinan password salah atau data korup. Detail: {e}")
    except Exception as e:
        raise Exception(f"Error saat dekripsi: {e}")

# --- Fungsi Helper untuk Mode Operasi ---
def encrypt_text():
    """Mode 1.1: Enkripsi teks dari input terminal"""
    try:
        plaintext = input("Masukkan teks yang ingin dienkripsi: ")
        password = getpass.getpass("Masukkan password: ")
        
        encrypted_blob = encrypt_bytes(plaintext.encode('utf-8'), password)
        
        print("\n--- HASIL ENKRIPSI ---")
        print("Ciphertext (format Hex):")
        print(encrypted_blob.hex())
        print("------------------------")
        
    except Exception as e:
        print(f"\n[ERROR] Terjadi kesalahan: {e}")

def decrypt_text():
    """Mode 2.1: Dekripsi teks dari input terminal (format Hex)"""
    try:
        hex_ciphertext = input("Masukkan ciphertext (format Hex): ")
        password = getpass.getpass("Masukkan password: ")
        
        encrypted_blob = bytes.fromhex(hex_ciphertext)
        
        decrypted_bytes = decrypt_bytes(encrypted_blob, password)
        
        print("\n--- HASIL DEKRIPSI ---")
        try:
            print(f"Teks terdekripsi: {decrypted_bytes.decode('utf-8')}")
        except UnicodeDecodeError:
            print(f"Data terdekripsi (bukan teks/utf-8): {decrypted_bytes}")
        print("------------------------")
        
    except ValueError as e:
        print(f"\n[ERROR] {e}")
    except Exception as e:
        print(f"\n[ERROR] Terjadi kesalahan: {e}")

def encrypt_file():
    """Mode 1.2: Enkripsi file"""
    try:
        in_file = input("Masukkan path file yang akan dienkripsi (cth: data.txt): ")
        out_file = input(f"Masukkan path file output (cth: data.enc): ")
        password = getpass.getpass("Masukkan password: ")
        
        print(f"\nMembaca {in_file}...")
        with open(in_file, 'rb') as f:
            plaintext_bytes = f.read()
            
        encrypted_blob = encrypt_bytes(plaintext_bytes, password)
        
        print(f"Menulis ke {out_file}...")
        with open(out_file, 'wb') as f:
            f.write(encrypted_blob)
            
        print(f"\n[SUKSES] File '{in_file}' berhasil dienkripsi ke '{out_file}'.")
        
    except FileNotFoundError:
        print(f"\n[ERROR] File tidak ditemukan: {in_file}")
    except Exception as e:
        print(f"\n[ERROR] Terjadi kesalahan: {e}")

def decrypt_file():
    """Mode 2.2: Dekripsi file"""
    try:
        in_file = input("Masukkan path file yang akan didekripsi (cth: data.enc): ")
        out_file = input(f"Masukkan path file output (cth: data_decrypted.txt): ")
        password = getpass.getpass("Masukkan password: ")

        print(f"\nMembaca {in_file}...")
        with open(in_file, 'rb') as f:
            encrypted_blob = f.read()
            
        decrypted_bytes = decrypt_bytes(encrypted_blob, password)
        
        print(f"Menulis ke {out_file}...")
        with open(out_file, 'wb') as f:
            f.write(decrypted_bytes)
            
        print(f"\n[SUKSES] File '{in_file}' berhasil didekripsi ke '{out_file}'.")

    except FileNotFoundError:
        print(f"\n[ERROR] File tidak ditemukan: {in_file}")
    except ValueError as e:
        print(f"\n[ERROR] {e}") # Menangkap password salah / data korup
    except Exception as e:
        print(f"\n[ERROR] Terjadi kesalahan: {e}")

def main_menu():
    """Menampilkan menu utama dan mengatur alur program"""
    while True:
        print("\n--- AES-256 Crypto Tool ---")
        print("Pilih mode operasi:")
        print("  1. Enkripsi")
        print("  2. Dekripsi")
        print("  3. Keluar")
        choice = input("Masukkan pilihan (1/2/3): ")

        if choice == '1':
            # --- Sub-menu Enkripsi ---
            print("\n  Pilih sumber enkripsi:")
            print("    1. Teks (input manual)")
            print("    2. File")
            sub_choice = input("  Masukkan pilihan (1/2): ")
            if sub_choice == '1':
                encrypt_text()
            elif sub_choice == '2':
                encrypt_file()
            else:
                print("Pilihan tidak valid.")
                
        elif choice == '2':
            # --- Sub-menu Dekripsi ---
            print("\n  Pilih sumber dekripsi:")
            print("    1. Teks (input manual format Hex)")
            print("    2. File")
            sub_choice = input("  Masukkan pilihan (1/2): ")
            if sub_choice == '1':
                decrypt_text()
            elif sub_choice == '2':
                decrypt_file()
            else:
                print("Pilihan tidak valid.")

        elif choice == '3':
            print("Keluar dari program...")
            sys.exit(0)
            
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main_menu()
