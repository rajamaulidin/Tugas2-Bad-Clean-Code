"""
MODUL CLIENT CODE (VERSI CLEAN CODE - BRIDGE PATTERN)

Analisis Kebersihan Kode Klien:
1. Terhindar dari Namespace Pollution: Klien tidak perlu lagi mengimpor 9 nama kelas 
   kombinasi (seperti `EmailTransactionNotification`). Klien hanya mengimpor komponen dasar: 
   3 kelas Sender dan 3 kelas Logika. Kombinasinya dilakukan secara dinamis (3 + 3 = 6 kelas, 
   bukan 3 x 3 = 9 kelas).
2. Penegakan Dependency Inversion Principle (DIP): Modul tingkat tinggi (Notification) bergantung
   pada abstraksi (MessageSender), dan klien menyuntikkan (inject) implementasi riil ke dalamnya.
3. Kepatuhan Open-Closed Principle (OCP): Jika kita ingin menambah "TelegramSender", kita
   HANYA perlu membuat satu kelas baru di `senders.py`. Kita tidak perlu memodifikasi satupun
   kode di `notifications.py` maupun mengubah struktur pewarisannya.
4. Fleksibilitas Runtime yang Luar Biasa: Kita bisa menukar strategi pengiriman di tengah jalan
   (fallback mechanism) hanya dengan mengganti properti objek, bukan menginstansiasi kelas baru
   dari nol.
"""

from senders import EmailSender, SMSSender, WhatsAppSender
from notifications import TransactionNotification, PromoNotification, SecurityNotification

if __name__ == "__main__":
    print("=== SIMULASI SISTEM NOTIFIKASI DINAMIS (BRIDGE PATTERN) ===\n")

    # 1. Inisialisasi Objek Implementor (Media Pengiriman)
    email_service = EmailSender()
    sms_service = SMSSender()
    wa_service = WhatsAppSender()

    print("--- Skenario 1: Notifikasi Transaksi Dinamis ---")
    # Instansiasi objek transaksi. Secara default kita ingin pakai Email.
    # [Komposisi Dijalankan]
    txn = TransactionNotification(sender=email_service)
    txn.send("Pembayaran #INV-123 berhasil dikonfirmasi.")

    # [Kehebatan Runtime] Ganti media ke WhatsApp secara dinamis (tanpa bikin objek txn baru!)
    print("\n   [Fallback Mechanism Triggered] Email lambat, beralih ke WhatsApp...")
    txn.sender = wa_service
    txn.send("Resi pengiriman #INV-123: JNT-998877.")


    print("\n--- Skenario 2: Notifikasi Promosi Multi-Channel ---")
    # Instansiasi 1 jenis pesan, kirim ke berbagai media tanpa kelas spesifik.
    promo = PromoNotification(sender=sms_service)
    promo.send("Flash sale mulai jam 12! Siapkan dompetmu.")
    
    # Switch channel ke Email
    promo.sender = email_service
    promo.send("Dapatkan poin tambahan untuk transaksi hari ini.")


    print("\n--- Skenario 3: Notifikasi Keamanan Darurat ---")
    # Jika keamanan bocor, kita blast ke semua channel
    alert = SecurityNotification(sender=wa_service)
    alert.send("Terdeteksi login mencurigakan dari IP tidak dikenal.")

    alert.sender = sms_service
    alert.send("KODE OTP: 123456. JANGAN BERIKAN KEPADA SIAPAPUN.")

    print("\n======================================================================")
    print("KESIMPULAN ARSITEKTUR CLEAN CODE:")
    print("Bridge Pattern sukses memutus 'Class Explosion'. Klien kini merakit")
    print("kombinasi secara dinamis (Composition over Inheritance). Jika kita ")
    print("menambah jenis media pengiriman 'Telegram', kita hanya menambah ")
    print("1 kelas di senders.py tanpa menyentuh abstraksi bisnis sama sekali!")
    print("======================================================================")
