"""
MODUL CLIENT CODE (VERSI BAD CODE - CLASS EXPLOSION)

Peringatan Arsitektural Sisi Klien:
Skrip ini merepresentasikan bagaimana sistem luar (misalnya modul Checkout, 
modul Admin, atau modul Login) harus berinteraksi dengan arsitektur Notifikasi 
yang mengalami Class Explosion.

Masalah Kritis pada Sisi Klien:
1. Polusi Ruang Nama (Namespace Pollution): Klien terpaksa mengimpor 9 nama kelas 
   secara eksplisit. Klien dituntut untuk mengetahui rincian internal sistem yang 
   seharusnya diabstraksikan dari mereka.
2. Sangat Kaku (Rigidity) dan Gemuk (Bloat): Tidak ada mekanisme dinamis (seperti 
   Dependency Injection) untuk menentukan media pengiriman. Jika klien ingin mengirim 
   transaksi, ia harus memilih kelas secara hard-code antara EmailTransactionNotification, 
   SMSTransactionNotification, dst.
3. Pelanggaran Dependency Inversion Principle (DIP): Klien bergantung sepenuhnya 
   pada implementasi konkret berlevel rendah yang sangat spesifik, alih-alih 
   bergantung pada antarmuka (interface) tingkat tinggi.
"""

# BUKTI POLUSI IMPOR: Klien harus menulis 9 import untuk satu kapabilitas (Notifikasi).
from notifications import (
    EmailTransactionNotification,
    SMSTransactionNotification,
    WhatsAppTransactionNotification,
    EmailPromoNotification,
    SMSPromoNotification,
    WhatsAppPromoNotification,
    EmailSecurityNotification,
    SMSSecurityNotification,
    WhatsAppSecurityNotification
)

if __name__ == "__main__":
    print("=== SIMULASI SISTEM NOTIFIKASI KAKU (CLASS EXPLOSION) ===\n")

    # Klien harus menginstansiasi kelas-kelas ini satu per satu secara hard-code.
    # Pendekatan ini sangat redundan, tidak elegan, dan rentan terhadap kesalahan ketik (typo).
    
    print("--- 1. Skenario Notifikasi Transaksi (Checkout System) ---")
    txn_email = EmailTransactionNotification()
    txn_email.send("Pembayaran atas pesanan #INV-111 berhasil diverifikasi.")

    txn_sms = SMSTransactionNotification()
    txn_sms.send("Barang pesanan #INV-111 sedang diproses oleh penjual.")

    txn_wa = WhatsAppTransactionNotification()
    txn_wa.send("Resi pengiriman pesanan #INV-111: JNT-987654321.")

    print("\n--- 2. Skenario Notifikasi Promosi (Marketing System) ---")
    promo_email = EmailPromoNotification()
    promo_email.send("Diskon 50% khusus untuk pelanggan setia hari ini!")

    promo_sms = SMSPromoNotification()
    promo_sms.send("Flash Sale akan dimulai tepat pukul 12.00 WIB. Jangan sampai lewat!")

    promo_wa = WhatsAppPromoNotification()
    promo_wa.send("Klaim voucher gratis ongkir spesial Anda sekarang juga.")

    print("\n--- 3. Skenario Notifikasi Keamanan (Auth System) ---")
    sec_email = EmailSecurityNotification()
    sec_email.send("Peringatan: Terdeteksi upaya login gagal dari IP/Perangkat tak dikenal.")

    sec_sms = SMSSecurityNotification()
    sec_sms.send("Kode rahasia OTP Anda adalah: 88392. JANGAN DIBAGIKAN KEPADA SIAPAPUN.")

    sec_wa = WhatsAppSecurityNotification()
    sec_wa.send("Password akun e-commerce Anda telah berhasil diperbarui.")

    print("\n=========================================================================")
    print("PERTANYAAN KRITIS UNTUK PEMELIHARAAN (MAINTENANCE NIGHTMARE):")
    print("Apa yang terjadi pada Client Code ini jika tim bisnis meminta tambahan")
    print("fitur pengiriman via aplikasi Telegram?")
    print("Jawaban: Klien harus mengedit file ini, menambah 3 import baru lagi,")
    print("dan mengubah logika hard-code di dalam sistem. Tidak ada fleksibilitas!")
    print("=========================================================================")
