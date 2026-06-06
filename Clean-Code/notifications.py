"""
MODUL ABSTRAKSI (LOGIKA BISNIS) - BRIDGE PATTERN

Peran Arsitektural:
Modul ini bertindak sebagai Abstraction (atau Refined Abstraction) dalam Bridge Pattern.
Fokus utamanya adalah pada domain bisnis (Transaksi, Promo, Keamanan) tanpa perlu 
mengetahui rincian teknis dari media pengiriman.

Kunci Solusi (The Bridge):
Melalui konstruktor `__init__(self, sender: MessageSender)`, kita membangun JEMBATAN 
antara hierarki Logika Pesan dengan hierarki Infrastruktur Pengiriman menggunakan 
Komposisi (Has-A), bukan lagi Pewarisan Bertingkat (Is-A).
"""

from abc import ABC, abstractmethod
from senders import MessageSender

# -----------------------------------------------------------------------------
# 1. Antarmuka Abstraction
# -----------------------------------------------------------------------------
class Notification(ABC):
    """
    [ABSTRACT ABSTRACTION]
    Kelas dasar untuk mendefinisikan logika pesan tingkat tinggi.
    """
    def __init__(self, sender: MessageSender):
        # Inilah letak "Bridge" (Jembatan) tersebut.
        # Dependency Injection: Menerima objek apa saja yang mematuhi antarmuka MessageSender.
        self.sender = sender

    @abstractmethod
    def send(self, message: str) -> None:
        pass

# -----------------------------------------------------------------------------
# 2. Refined Abstractions (Logika Bisnis Spesifik)
# -----------------------------------------------------------------------------
class TransactionNotification(Notification):
    """
    Logika khusus untuk pesan Transaksi.
    """
    def send(self, message: str) -> None:
        # Mendelegasikan eksekusi teknis kepada objek "sender"
        self.sender.send_message(message, prefix="[TRANSAKSI]")

class PromoNotification(Notification):
    """
    Logika khusus untuk pesan Promosi.
    """
    def send(self, message: str) -> None:
        self.sender.send_message(message, prefix="[PROMO]")

class SecurityNotification(Notification):
    """
    Logika khusus untuk pesan Keamanan.
    """
    def send(self, message: str) -> None:
        self.sender.send_message(message, prefix="[SECURITY]")
