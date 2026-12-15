import json
import os
import sys
import uuid
from datetime import date, datetime

from PySide6.QtCore import QDate, Qt, QTimer
from PySide6.QtGui import QBrush, QColor
from PySide6.QtWidgets import (
    QApplication, QHeaderView, QMessageBox, QTableWidgetItem, QWidget,
    QAbstractItemView,
)

from ui_taskly import Ui_Form

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DATA = os.path.join(BASE_DIR, "tugas.json")

BATAS_HARI_NOTIFIKASI = 3
INTERVAL_CEK_MS = 60 * 1000
STATUS_BELUM = "Belum Selesai"
STATUS_SELESAI = "Selesai"

WARNA_BARIS = {
    "terlewat": ("#ffcdd2", "#b71c1c"),
    "mendekati": ("#ffe0b2", "#e65100"),
    "selesai": ("#e8f5e9", "#2e7d32"),
    "normal": ("#ffffff", "#000000"),
}

def muat_data():
    """Membaca daftar tugas dari file JSON. Jika belum ada / rusak -> list kosong."""
    if not os.path.exists(FILE_DATA):
        return []
    try:
        with open(FILE_DATA, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        QMessageBox.warning(
            None,
            "Data Tidak Terbaca",
            "File tugas.json rusak atau tidak bisa dibaca.\n"
            "Aplikasi akan memulai dengan daftar kosong.",
        )
        return []

    hasil = []
    if isinstance(data, list):
        for item in data:
            try:
                datetime.strptime(item["deadline"], "%Y-%m-%d")
                hasil.append({
                    "id": item.get("id") or uuid.uuid4().hex,
                    "nama": str(item["nama"]),
                    "mapel": str(item.get("mapel", "")),
                    "detail": str(item.get("detail", "")),
                    "deadline": item["deadline"],
                    "selesai": bool(item.get("selesai", False)),
                })
            except (KeyError, ValueError, TypeError):
                continue
    return hasil


def simpan_data(daftar_tugas):
    """Menyimpan daftar tugas ke JSON (ke file sementara dulu agar aman)."""
    sementara = FILE_DATA + ".tmp"
    try:
        with open(sementara, "w", encoding="utf-8") as f:
            json.dump(daftar_tugas, f, indent=4, ensure_ascii=False)
        os.replace(sementara, FILE_DATA)
        return True
    except OSError as e:
        QMessageBox.critical(None, "Gagal Menyimpan",
                             f"Data tidak dapat disimpan:\n{e}")
        return False


def ke_tanggal(teks):
    """'YYYY-MM-DD' -> objek date."""
    return datetime.strptime(teks, "%Y-%m-%d").date()


def format_tanggal(tgl):
    """date -> 'DD-MM-YYYY' untuk tampilan."""
    return tgl.strftime("%d-%m-%Y")


def sisa_hari(teks_deadline):
    """Selisih hari deadline dan hari ini (negatif = sudah lewat)."""
    return (ke_tanggal(teks_deadline) - date.today()).days


def teks_sisa(tugas):
    """Teks keterangan sisa waktu untuk kolom tabel."""
    if tugas["selesai"]:
        return "-"
    s = sisa_hari(tugas["deadline"])
    if s < 0:
        return f"Terlambat {abs(s)} hari"
    if s == 0:
        return "Hari ini!"
    if s == 1:
        return "Besok"
    return f"{s} hari lagi"


class Taskly(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setMinimumSize(1000, 650)

        self.setStyleSheet(
            self.styleSheet()
            + "\nQTableWidget::item:selected { background:#c5cae9; color:#1a237e; }"
        )

        self.tugas = muat_data()
        self.id_dipilih = None
        self.sudah_diberi_notif = set()
        self._sedang_refresh = False

        self._atur_tabel()
        self._hubungkan_tombol()
        self.reset_form()
        self.refresh_tabel()

        QTimer.singleShot(400, self.cek_deadline)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._cek_berkala)
        self.timer.start(INTERVAL_CEK_MS)

    def _atur_tabel(self):
        tbl = self.ui.tblTugas
        tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        tbl.setSelectionMode(QAbstractItemView.SingleSelection)
        tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tbl.verticalHeader().setDefaultSectionSize(36)

        header = tbl.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.Stretch)  # kolom Nama Tugas
        tbl.setColumnWidth(0, 40)

    def _hubungkan_tombol(self):
        ui = self.ui
        ui.btnTambah.clicked.connect(self.tambah_tugas)
        ui.btnSimpan.clicked.connect(self.simpan_perubahan)
        ui.btnKosongkan.clicked.connect(self.reset_form)
        ui.btnToggle.clicked.connect(self.toggle_status)
        ui.btnHapus.clicked.connect(self.hapus_tugas)
        ui.tblTugas.itemSelectionChanged.connect(self.saat_dipilih)

    def reset_form(self):
        ui = self.ui
        self.id_dipilih = None
        ui.edtNama.clear()
        ui.edtMapel.clear()
        ui.txtDetail.clear()
        ui.dateDeadline.setDate(QDate.currentDate())
        ui.cbStatus.setCurrentText(STATUS_BELUM)
        ui.btnSimpan.setEnabled(False)
        ui.btnTambah.setEnabled(True)

        self._sedang_refresh = True
        ui.tblTugas.clearSelection()
        self._sedang_refresh = False

    def baca_form(self):
        """Validasi form. Mengembalikan dict data tugas atau None jika tidak valid."""
        ui = self.ui
        nama = ui.edtNama.text().strip()
        mapel = ui.edtMapel.text().strip()
        detail = ui.txtDetail.toPlainText().strip()
        tgl = ui.dateDeadline.date().toPython()

        if not nama:
            QMessageBox.warning(self, "Data Belum Lengkap", "Nama tugas wajib diisi.")
            return None
        if not mapel:
            QMessageBox.warning(self, "Data Belum Lengkap",
                                "Mata pelajaran wajib diisi.")
            return None

        return {
            "nama": nama,
            "mapel": mapel,
            "detail": detail,
            "deadline": tgl.strftime("%Y-%m-%d"),
            "selesai": ui.cbStatus.currentText() == STATUS_SELESAI,
        }

    def tambah_tugas(self):
        data = self.baca_form()
        if data is None:
            return
        data["id"] = uuid.uuid4().hex
        self.tugas.append(data)
        if simpan_data(self.tugas):
            self.reset_form()
            self.refresh_tabel()
            self.cek_deadline()
            QMessageBox.information(self, "Berhasil", "Tugas berhasil ditambahkan.")

    def simpan_perubahan(self):
        if not self.id_dipilih:
            return
        data = self.baca_form()
        if data is None:
            return
        for t in self.tugas:
            if t["id"] == self.id_dipilih:
                t.update(data)
                break
        self.sudah_diberi_notif = {k for k in self.sudah_diberi_notif
                                   if k[0] != self.id_dipilih}
        if simpan_data(self.tugas):
            self.refresh_tabel(pilih_id=self.id_dipilih)
            self.cek_deadline()
            QMessageBox.information(self, "Berhasil", "Perubahan tugas disimpan.")

    def toggle_status(self):
        id_t = self._id_terpilih()
        if not id_t:
            QMessageBox.information(self, "Pilih Tugas",
                                    "Pilih salah satu tugas di daftar dulu.")
            return
        for t in self.tugas:
            if t["id"] == id_t:
                t["selesai"] = not t["selesai"]
                self.ui.cbStatus.setCurrentText(
                    STATUS_SELESAI if t["selesai"] else STATUS_BELUM)
                break
        self.sudah_diberi_notif = {k for k in self.sudah_diberi_notif if k[0] != id_t}
        if simpan_data(self.tugas):
            self.refresh_tabel(pilih_id=id_t)
            self.cek_deadline(tampilkan_popup=False)

    def hapus_tugas(self):
        id_t = self._id_terpilih()
        if not id_t:
            QMessageBox.information(self, "Pilih Tugas",
                                    "Pilih salah satu tugas di daftar dulu.")
            return
        tugas = next((t for t in self.tugas if t["id"] == id_t), None)
        if tugas is None:
            return
        jawab = QMessageBox.question(
            self, "Konfirmasi Hapus", f"Hapus tugas \"{tugas['nama']}\"?")
        if jawab != QMessageBox.Yes:
            return
        self.tugas = [t for t in self.tugas if t["id"] != id_t]
        if simpan_data(self.tugas):
            self.reset_form()
            self.refresh_tabel()
            self.cek_deadline(tampilkan_popup=False)

    def _id_terpilih(self):
        baris = self.ui.tblTugas.selectionModel().selectedRows()
        if not baris:
            return None
        return self.ui.tblTugas.item(baris[0].row(), 0).data(Qt.UserRole)

    def saat_dipilih(self):
        """Isi form dengan data tugas yang dipilih (untuk dilihat / diedit)."""
        if self._sedang_refresh:
            return
        id_t = self._id_terpilih()
        if not id_t:
            return
        tugas = next((t for t in self.tugas if t["id"] == id_t), None)
        if tugas is None:
            return
        ui = self.ui
        self.id_dipilih = id_t
        ui.edtNama.setText(tugas["nama"])
        ui.edtMapel.setText(tugas["mapel"])
        ui.txtDetail.setPlainText(tugas["detail"])
        tgl = ke_tanggal(tugas["deadline"])
        ui.dateDeadline.setDate(QDate(tgl.year, tgl.month, tgl.day))
        ui.cbStatus.setCurrentText(
            STATUS_SELESAI if tugas["selesai"] else STATUS_BELUM)
        ui.btnSimpan.setEnabled(True)

    def urutkan_tugas(self):
        """Belum selesai di atas (deadline terdekat); selesai di bawah."""
        return sorted(self.tugas,
                      key=lambda t: (t["selesai"], t["deadline"], t["nama"].lower()))

    def refresh_tabel(self, pilih_id=None):
        if pilih_id is None:
            pilih_id = self.id_dipilih

        tbl = self.ui.tblTugas
        self._sedang_refresh = True
        tbl.setRowCount(0)

        baris_dipilih = None
        for no, t in enumerate(self.urutkan_tugas(), start=1):
            if t["selesai"]:
                tag = "selesai"
            else:
                s = sisa_hari(t["deadline"])
                if s < 0:
                    tag = "terlewat"
                elif s <= BATAS_HARI_NOTIFIKASI:
                    tag = "mendekati"
                else:
                    tag = "normal"
            warna_bg, warna_teks = WARNA_BARIS[tag]

            nilai = [
                str(no),
                STATUS_SELESAI if t["selesai"] else STATUS_BELUM,
                t["nama"],
                t["mapel"],
                format_tanggal(ke_tanggal(t["deadline"])),
                teks_sisa(t),
            ]
            baris = tbl.rowCount()
            tbl.insertRow(baris)
            for kolom, teks in enumerate(nilai):
                item = QTableWidgetItem(teks)
                if kolom in (0, 1, 4, 5):
                    item.setTextAlignment(Qt.AlignCenter)
                item.setBackground(QBrush(QColor(warna_bg)))
                item.setForeground(QBrush(QColor(warna_teks)))
                if kolom == 0:
                    item.setData(Qt.UserRole, t["id"])  # simpan id tugas
                tbl.setItem(baris, kolom, item)

            if t["id"] == pilih_id:
                baris_dipilih = baris

        if baris_dipilih is not None:
            tbl.selectRow(baris_dipilih)
            tbl.scrollToItem(tbl.item(baris_dipilih, 0))
        self._sedang_refresh = False

        total = len(self.tugas)
        selesai = sum(1 for t in self.tugas if t["selesai"])
        self.ui.lblFooter.setText(
            f"Total: {total}   |   Belum selesai: {total - selesai}   |   Selesai: {selesai}")
        self.perbarui_statistik()

    def perbarui_statistik(self):
        total = len(self.tugas)
        selesai = sum(1 for t in self.tugas if t["selesai"])
        belum = total - selesai
        mendesak = sum(
            1 for t in self.tugas
            if not t["selesai"]
            and 0 <= sisa_hari(t["deadline"]) <= BATAS_HARI_NOTIFIKASI
        )
        self.ui.lblTotal.setText(str(total))
        self.ui.lblBelum.setText(str(belum))
        self.ui.lblSelesai.setText(str(selesai))
        self.ui.lblMendesak.setText(str(mendesak))

    def _atur_banner(self, bg, fg, teks):
        self.ui.lblBanner.setStyleSheet(
            f"background:{bg}; color:{fg}; padding:8px; font-weight:bold;")
        self.ui.lblBanner.setText(teks)

    def cek_deadline(self, tampilkan_popup=True):
        """Memperbarui banner dan (opsional) menampilkan popup peringatan."""
        mendekati, terlewat = [], []
        for t in self.urutkan_tugas():
            if t["selesai"]:
                continue
            s = sisa_hari(t["deadline"])
            if s < 0:
                terlewat.append((t, s))
            elif s <= BATAS_HARI_NOTIFIKASI:
                mendekati.append((t, s))

        if terlewat:
            teks = f"⛔ {len(terlewat)} tugas melewati deadline dan belum selesai!"
            if mendekati:
                teks += (f"   ⚠ {len(mendekati)} tugas deadline "
                         f"≤ {BATAS_HARI_NOTIFIKASI} hari.")
            self._atur_banner("#ffcdd2", "#b71c1c", teks)
        elif mendekati:
            self._atur_banner(
                "#ffe0b2", "#e65100",
                f"⚠ {len(mendekati)} tugas deadline-nya tinggal "
                f"{BATAS_HARI_NOTIFIKASI} hari atau kurang!")
        else:
            self._atur_banner(
                "#e8f5e9", "#2e7d32",
                "✔ Tidak ada deadline yang mendesak. Tetap semangat!")

        if not tampilkan_popup:
            return

        baru_terlewat = [(t, s) for t, s in terlewat
                         if (t["id"], "lewat") not in self.sudah_diberi_notif]
        baru_mendekati = [(t, s) for t, s in mendekati
                          if (t["id"], "dekat") not in self.sudah_diberi_notif]

        if baru_terlewat:
            baris = [
                f"• {t['nama']} ({t['mapel']}) - deadline "
                f"{format_tanggal(ke_tanggal(t['deadline']))}, terlambat {abs(s)} hari"
                for t, s in baru_terlewat
            ]
            for t, _ in baru_terlewat:
                self.sudah_diberi_notif.add((t["id"], "lewat"))
            QMessageBox.critical(
                self, "⛔ Deadline Terlewat!",
                "Tugas berikut sudah melewati deadline tetapi BELUM selesai:\n\n"
                + "\n".join(baris))

        if baru_mendekati:
            baris = []
            for t, s in baru_mendekati:
                ket = "HARI INI" if s == 0 else ("besok" if s == 1 else f"{s} hari lagi")
                baris.append(
                    f"• {t['nama']} ({t['mapel']}) - deadline "
                    f"{format_tanggal(ke_tanggal(t['deadline']))} ({ket})")
                self.sudah_diberi_notif.add((t["id"], "dekat"))
            QMessageBox.warning(
                self, "⚠ Deadline Segera Tiba!",
                f"Deadline tugas berikut tinggal {BATAS_HARI_NOTIFIKASI} hari atau kurang:\n\n"
                + "\n".join(baris))

    def _cek_berkala(self):
        """Dijalankan tiap menit: perbarui tabel dan cek deadline."""
        self.refresh_tabel()
        self.cek_deadline()


def main():
    app = QApplication(sys.argv)
    jendela = Taskly()
    jendela.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()