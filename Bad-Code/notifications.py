"""
MODUL LOGIKA NOTIFIKASI (VERSI BAD CODE - CLASS EXPLOSION)

Peringatan Arsitektural:
Modul ini secara eksplisit mendemonstrasikan antipola desain perangkat lunak yang dikenal 
sebagai "Class Explosion" (Ledakan Kelas). Pendekatan ini menggunakan pewarisan (inheritance) 
bertingkat secara kaku untuk mengakomodasi dua dimensi perubahan yang berbeda: 
"Jenis Pesan" dan "Media Pengiriman".

Pelanggaran Prinsip SOLID:
1. Single Responsibility Principle (SRP): Setiap kelas konkret (misal: EmailTransactionNotification)
   memiliki lebih dari satu alasan untuk berubah. Kelas ini harus dimodifikasi jika ada perubahan pada:
   a. Format/logika pesan jenis transaksi.
   b. Implementasi API pengiriman via Email.
2. Open/Closed Principle (OCP): Sistem ini SANGAT TERTUTUP terhadap ekstensi. Jika kita ingin
   menambahkan media pengiriman baru (misalnya Telegram), kita tidak bisa hanya menambahkan 
   satu kelas fungsionalitas Telegram. Kita TERPAKSA harus memodifikasi hierarki dengan membuat
   3 kelas baru sekaligus: TelegramTransactionNotification, TelegramPromoNotification, dan 
   TelegramSecurityNotification. Ini menciptakan technical debt yang sangat parah.
"""

class Notification:
    """
    [BASE CLASS]
    Fondasi utama hierarki. Sayangnya, abstraksi ini terlalu dangkal. 
    Semua sub-kelas dipaksa untuk menurunkan kerangka yang sama tanpa adanya 
    pemisahan tanggung jawab (separation of concerns) antara "apa yang dikirim" 
    dan "bagaimana cara mengirimnya".
    """
    def send(self, message: str) -> None:
        raise NotImplementedError("Sub-kelas wajib mengimplementasikan metode send()")


# =================================================================================
# LEVEL 1: ABSTRAKSI JENIS PESAN
# =================================================================================

class TransactionNotification(Notification):
    """
    Cabang hierarki untuk pesan Transaksi.
    Masalah: Kita mulai mengunci konsep "jenis pesan" ke dalam pohon pewarisan.
    Ini membuat jenis pesan menjadi terikat (tight coupling) dengan proses pengiriman.
    """
    def get_prefix(self) -> str:
        return "[TRANSAKSI]"

class PromoNotification(Notification):
    """
    Cabang hierarki untuk pesan Promosi.
    """
    def get_prefix(self) -> str:
        return "[PROMO]"

class SecurityNotification(Notification):
    """
    Cabang hierarki untuk pesan Keamanan.
    """
    def get_prefix(self) -> str:
        return "[SECURITY]"


# =================================================================================
# LEVEL 2: IMPLEMENTASI KONKRET (TITIK TERJADINYA CLASS EXPLOSION)
# Total Saat Ini: 3 Jenis Pesan x 3 Media = 9 Kelas Konkret yang Kaku.
# =================================================================================

# --- KELOMPOK 1: TRANSAKSI ---

class EmailTransactionNotification(TransactionNotification):
    """
    Mengirim Transaksi via Email.
    Pelanggaran OCP & SRP: Kelas ini mencampuradukkan logika Transaksi dan logika SMTP Email.
    Jika parameter server SMTP berubah, developer harus memburu kelas ini untuk mengeditnya.
    """
    def send(self, message: str) -> None:
        print(f"Mengkoneksikan SMTP Email... Mengirim: {self.get_prefix()} {message}")

class SMSTransactionNotification(TransactionNotification):
    """
    Mengirim Transaksi via SMS.
    Redundansi/Pelanggaran DRY: Logika inisialisasi koneksi SMS di sini akan diduplikasi 
    secara presis pada SMSPromoNotification dan SMSSecurityNotification. Sangat tidak efisien.
    """
    def send(self, message: str) -> None:
        print(f"Memanggil API SMS Gateway... Mengirim: {self.get_prefix()} {message}")

class WhatsAppTransactionNotification(TransactionNotification):
    """
    Mengirim Transaksi via WhatsApp.
    Mimpi Buruk Pemeliharaan: Bayangkan jika token API WhatsApp kedaluwarsa, developer harus
    memperbarui kode di 3 file/kelas WhatsApp yang berbeda.
    """
    def send(self, message: str) -> None:
        print(f"Membuka Sesi WhatsApp API... Mengirim: {self.get_prefix()} {message}")


# --- KELOMPOK 2: PROMOSI ---

class EmailPromoNotification(PromoNotification):
    """
    Mengirim Promosi via Email.
    Duplikasi Absolut: Kode koneksi SMTP ini hanya copy-paste (secara konseptual) 
    dari EmailTransactionNotification. Tidak ada penggunaan ulang (code reuse) yang cerdas.
    """
    def send(self, message: str) -> None:
        print(f"Mengkoneksikan SMTP Email... Mengirim: {self.get_prefix()} {message}")

class SMSPromoNotification(PromoNotification):
    """
    Mengirim Promosi via SMS.
    Kekakuan Hierarki (Rigidity): Pewarisan yang mati/kaku ini membuat objek tidak bisa 
    beralih mode, misalnya dari SMS ke Email saat runtime jika pulsa SMS habis.
    """
    def send(self, message: str) -> None:
        print(f"Memanggil API SMS Gateway... Mengirim: {self.get_prefix()} {message}")

class WhatsAppPromoNotification(PromoNotification):
    """
    Mengirim Promosi via WhatsApp.
    Memperbanyak jumlah kelas secara membabi buta tanpa faedah arsitektural yang jelas.
    """
    def send(self, message: str) -> None:
        print(f"Membuka Sesi WhatsApp API... Mengirim: {self.get_prefix()} {message}")


# --- KELOMPOK 3: KEAMANAN ---

class EmailSecurityNotification(SecurityNotification):
    """
    Mengirim Keamanan via Email.
    Menciptakan "Technical Debt" yang masif. Menguji fungsionalitas email berarti
    harus membuat Unit Test terpisah untuk 3 kelas Email yang identik perilakunya.
    """
    def send(self, message: str) -> None:
        print(f"Mengkoneksikan SMTP Email... Mengirim: {self.get_prefix()} {message}")

class SMSSecurityNotification(SecurityNotification):
    """
    Mengirim Keamanan via SMS.
    Skalabilitas Buruk: Jika e-commerce bertumbuh menjadi 5 Jenis Pesan (misal +Chat, +System)
    dan 5 Media (misal +Telegram, +PushNotif), jumlah kelas akan MELEDAK menjadi 25 kelas.
    """
    def send(self, message: str) -> None:
        print(f"Memanggil API SMS Gateway... Mengirim: {self.get_prefix()} {message}")

class WhatsAppSecurityNotification(SecurityNotification):
    """
    Mengirim Keamanan via WhatsApp.
    Mengunci antarmuka klien pada implementasi statis yang tidak bisa diganti di tengah jalan.
    """
    def send(self, message: str) -> None:
        print(f"Membuka Sesi WhatsApp API... Mengirim: {self.get_prefix()} {message}")
