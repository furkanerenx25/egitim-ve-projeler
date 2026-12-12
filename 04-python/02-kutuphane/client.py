import sys

import zmq
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QAbstractItemView, QHeaderView, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSpinBox, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget,
)


class Kutuphane(QWidget):
    def __init__(self, adres="tcp://127.0.0.1:5555"):
        super().__init__()
        self.adres = adres
        self.setWindowTitle("Kütüphane")
        self.resize(960, 550)
        self.setStyleSheet("""
            QWidget {color: #19374b; background: #f3f6f8; font: 10pt 'Segoe UI'}
            QLabel#baslik {font: bold 19pt 'Segoe UI'}
            QLineEdit, QSpinBox, QTableWidget {background: white; padding: 6px;
                border: 1px solid #cad6df; border-radius: 5px}
            QPushButton {background: #11675e; color: white; padding: 8px 15px;
                border-radius: 5px; font-weight: bold}
            QPushButton:hover {background: #084941}
            QHeaderView::section {padding: 6px; background: #e4edf3; border: none}
            QTableWidget::item:selected {background: #c7eae4; color: #153a38}
        """)
        kutu = QVBoxLayout(self)
        kutu.setContentsMargins(22, 18, 22, 18)
        kutu.setSpacing(12)

        def satir(*parcalar):
            yatay = QHBoxLayout()
            for parca in parcalar:
                yatay.addWidget(parca)
            kutu.addLayout(yatay)

        baslik = QLabel("Kitap kataloğu")
        baslik.setObjectName("baslik")
        kutu.addWidget(baslik)
        self.sorgu = QLineEdit(placeholderText="Kitap adı veya yazar")
        self.sorgu.returnPressed.connect(self.ara)
        satir(self.sorgu, QPushButton("Ara", clicked=self.ara),
              QPushButton("Tümünü listele", clicked=self.listele))

        self.tablo = QTableWidget(0, 5)
        self.tablo.setHorizontalHeaderLabels(["Kitap", "Yazar", "ISBN", "Rafta", "Ödünç alanlar"])
        self.tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tablo.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tablo.verticalHeader().hide()
        basliklar = self.tablo.horizontalHeader()
        basliklar.setSectionResizeMode(QHeaderView.Stretch)
        for sutun in (2, 3):
            basliklar.setSectionResizeMode(sutun, QHeaderView.ResizeToContents)
        kutu.addWidget(self.tablo)

        self.uye = QLineEdit(placeholderText="Üye numarası")
        satir(QLabel("Seçili kitap"), self.uye,
              QPushButton("Ödünç ver", clicked=lambda: self.kayit("odunc")),
              QPushButton("İade al", clicked=lambda: self.kayit("iade")))
        kutu.addWidget(QLabel("Yeni kitap"))
        self.ad = QLineEdit(placeholderText="Kitap adı")
        self.yazar = QLineEdit(placeholderText="Yazar")
        self.isbn = QLineEdit(placeholderText="ISBN")
        self.adet = QSpinBox()
        self.adet.setRange(1, 9999)
        self.adet.setSuffix(" adet")
        satir(self.ad, self.yazar, self.isbn, self.adet, QPushButton("Ekle", clicked=self.ekle))
        self.durum = QLabel()
        self.durum.setTextFormat(Qt.PlainText)
        kutu.addWidget(self.durum)
        self.listele()

    def bildir(self, mesaj, hata=False):
        self.durum.setStyleSheet("color: #a12723" if hata else "color: #11675e")
        self.durum.setText(mesaj)

    def gonder(self, islem, **bilgi):
        try:
            with zmq.Context.instance().socket(zmq.REQ) as baglanti:
                baglanti.linger = 0
                baglanti.rcvtimeo = 1500
                baglanti.sndtimeo = 1500
                baglanti.connect(self.adres)
                baglanti.send_json(dict(islem=islem, **bilgi))
                yanit = baglanti.recv_json()
        except (zmq.ZMQError, ValueError):
            self.bildir("Yanıt alınamadı. Sunucuyu kontrol edip listeyi yenileyin.", True)
            return False

        self.bildir(yanit["mesaj"], not yanit["basari"])
        if not yanit["basari"]:
            return False
        if islem != "ara":
            self.sorgu.clear()
        self.tablo.setRowCount(0)
        for i, kitap in enumerate(yanit["kitaplar"]):
            self.tablo.insertRow(i)
            alanlar = [kitap["ad"], kitap["yazar"], kitap["isbn"],
                       str(kitap["adet"]), ", ".join(kitap["odunc"]) or "—"]
            for j, deger in enumerate(alanlar):
                hucre = QTableWidgetItem(deger)
                hucre.setToolTip(deger)
                self.tablo.setItem(i, j, hucre)
        return True

    def listele(self):
        self.gonder("listele")

    def ara(self):
        if self.sorgu.text().strip():
            self.gonder("ara", sorgu=self.sorgu.text())
        else:
            self.listele()

    def ekle(self):
        if self.gonder("ekle", ad=self.ad.text(), yazar=self.yazar.text(),
                       isbn=self.isbn.text(), adet=self.adet.value()):
            for alan in (self.ad, self.yazar, self.isbn):
                alan.clear()
            self.adet.setValue(1)

    def kayit(self, islem):
        satir = self.tablo.currentRow()
        if satir < 0:
            self.bildir("Önce tablodan bir kitap seçin.", True)
            return
        isbn = self.tablo.item(satir, 2).text()
        if self.gonder(islem, isbn=isbn, uye=self.uye.text()):
            self.uye.clear()


if __name__ == "__main__":
    uygulama = QApplication(sys.argv)
    pencere = Kutuphane()
    pencere.show()
    sys.exit(uygulama.exec_())
