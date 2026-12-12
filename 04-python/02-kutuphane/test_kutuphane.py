import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PyQt5.QtWidgets import QApplication, QPushButton
from client import Kutuphane


class TestKutuphane(unittest.TestCase):
    def test_akisi(self):
        uygulama = QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as klasor:
            kaynak = Path(__file__).parent
            for ad in ("server.py", "ornek.json"):
                shutil.copy(kaynak / ad, klasor)
            dosya = Path(klasor) / "ornek.json"
            komut = "import server; server.calistir('tcp://127.0.0.1:45932')"
            sunucu = subprocess.Popen([sys.executable, "-c", komut], cwd=klasor)
            try:
                p = Kutuphane("tcp://127.0.0.1:45932")
                p.show()
                uygulama.processEvents()
                buton = {b.text(): b.click for b in p.findChildren(QPushButton)}
                n = p.tablo.rowCount()
                self.assertGreater(n, 0, p.durum.text())
                p.ad.setText("İnce Memed")
                p.yazar.setText("Yaşar Kemal")
                p.isbn.setText("9789750807146")
                buton["Ekle"]()
                self.assertEqual(p.tablo.rowCount(), n + 1)
                self.assertFalse(p.gonder("ekle", isbn="9789750807146", adet=1,
                                          ad="A", yazar="B"))
                for sorgu in ("İNCE", "yaşar"):
                    p.sorgu.setText(sorgu)
                    buton["Ara"]()
                    self.assertEqual(p.tablo.rowCount(), 1)
                p.tablo.selectRow(0)
                p.uye.setText("101")
                buton["Ödünç ver"]()
                self.assertEqual(p.tablo.item(n, 3).text(), "0")
                self.assertEqual(json.loads(dosya.read_text(encoding="utf8"))["kitaplar"][-1]["odunc"], ["101"])
                once = dosya.read_bytes()
                for islem, uye in [("odunc", "101"), ("odunc", "102"), ("iade", "102")]:
                    self.assertFalse(p.gonder(islem, isbn="9789750807146", uye=uye))
                    self.assertEqual(once, dosya.read_bytes())
                p.tablo.selectRow(n)
                p.uye.setText("101")
                buton["İade al"]()
                buton["Tümünü listele"]()
                self.assertEqual(p.tablo.item(n, 3).text(), "1")
                self.assertEqual(p.tablo.item(n, 4).text(), "—")
                p.close()
            finally:
                sunucu.terminate()
                sunucu.wait()


if __name__ == "__main__":
    unittest.main()
