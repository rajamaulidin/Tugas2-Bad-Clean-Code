"""
MODUL IMPLEMENTOR (INFRASTRUKTUR TEKNIS) - BRIDGE PATTERN

Peran Arsitektural:
Modul ini bertindak sebagai antarmuka Implementor dalam Bridge Pattern.
Tanggung jawabnya murni menangani *bagaimana* pesan dikirimkan melalui I/O jaringan 
(Email, SMS, WhatsApp), tanpa perlu tahu *apa* jenis atau logika bisnis pesan tersebut.

Kepatuhan SOLID:
- Single Responsibility Principle (SRP): Kelas-kelas di sini hanya fokus pada koneksi jaringan.
- Open/Closed Principle (OCP): Jika kita ingin menambah layanan Telegram, kita cukup
  membuat kelas `TelegramSender` baru tanpa menyentuh modul abstraksi pesan.
"""

from abc import ABC, abstractmethod

# -----------------------------------------------------------------------------
# 1. Antarmuka Implementor
# -----------------------------------------------------------------------------
class MessageSender(ABC):
    """
    [ABSTRACT IMPLEMENTOR]
    Antarmuka standar yang harus dipatuhi oleh semua media pengiriman.
    """
    @abstractmethod
    def send_message(self, message: str, prefix: str) -> None:
        """
        Metode abstrak untuk mengirimkan pesan.
        :param message: Isi konten pesan.
        :param prefix: Penanda jenis pesan yang disuplai oleh sisi Abstraction.
        """
        pass

# -----------------------------------------------------------------------------
# 2. Concrete Implementors (Media Pengiriman Spesifik)
# -----------------------------------------------------------------------------
class EmailSender(MessageSender):
    def send_message(self, message: str, prefix: str) -> None:
        print(f"Mengkoneksikan SMTP Email... Mengirim: {prefix} {message}")

class SMSSender(MessageSender):
    def send_message(self, message: str, prefix: str) -> None:
        print(f"Memanggil API SMS Gateway... Mengirim: {prefix} {message}")

class WhatsAppSender(MessageSender):
    def send_message(self, message: str, prefix: str) -> None:
        print(f"Membuka Sesi WhatsApp API... Mengirim: {prefix} {message}")
