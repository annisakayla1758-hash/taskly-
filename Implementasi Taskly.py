import json  # untuk membaca/menulis data tugas dalam format JSON
import os  # untuk mengelola path file dan mengecek keberadaan file
import sys  # untuk mengakses argumen command line (dipakai oleh QApplication)
import uuid  # untuk membuat ID unik tiap tugas
from datetime import date, datetime  # date = tanggal saja, datetime = tanggal + parsing teks

# Modul inti Qt: QDate (tanggal Qt), Qt (konstanta), QTimer (pewaktu)
from PySide6.QtCore import QDate, Qt, QTimer
# Modul untuk pewarnaan: QBrush (kuas isi warna), QColor (objek warna)
from PySide6.QtGui import QBrush, QColor
# Komponen widget GUI yang dipakai
from PySide6.QtWidgets import (
    QApplication, QHeaderView, QMessageBox, QTableWidgetItem, QWidget,
    QAbstractItemView,
)

# Mengimpor class tampilan hasil konversi file .ui (Qt Designer) ke Python
from ui_taskly import Ui_Form

# Mengambil folder tempat file ini berada, supaya tugas.json selalu disimpan di folder yang sama
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DATA = os.path.join(BASE_DIR, "tugas.json")  # lokasi file penyimpanan data

# KONSTANTA / PENGATURAN 
BATAS_HARI_NOTIFIKASI = 3  # tugas dianggap "mendekati deadline" jika sisa <= 3 hari
INTERVAL_CEK_MS = 60 * 1000  # interval pengecekan otomatis: 60 detik (dalam milidetik)
STATUS_BELUM = "Belum Selesai"  # teks status untuk tugas yang belum dikerjakan
STATUS_SELESAI = "Selesai"  # teks status untuk tugas yang sudah selesai

# Kamus warna baris tabel: (warna latar, warna teks) untuk tiap kondisi tugas
WARNA_BARIS = {
    "terlewat": ("#ffcdd2", "#b71c1c"),   # merah  -> lewat deadline
    "mendekati": ("#ffe0b2", "#e65100"),  # oranye -> deadline dekat
    "selesai": ("#e8f5e9", "#2e7d32"),    # hijau  -> sudah selesai
    "normal": ("#ffffff", "#000000"),     # putih  -> aman
}

# FUNGSI PENYIMPANAN DATA
def muat_data():
    """Membaca daftar tugas dari file JSON. Jika belum ada / rusak -> list kosong."""
    # Jika file belum ada (pertama kali dijalankan), kembalikan daftar kosong
    if not os.path.exists(FILE_DATA):
        return []
    try:
        # Buka file JSON dengan encoding UTF-8 lalu ubah menjadi objek Python
        with open(FILE_DATA, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        # Jika isi file rusak/tidak bisa dibaca, tampilkan peringatan ke pengguna
        QMessageBox.warning(
            None,
            "Data Tidak Terbaca",
            "File tugas.json rusak atau tidak bisa dibaca.\n"
            "Aplikasi akan memulai dengan daftar kosong.",
        )
        return []

    hasil = []  # menampung data yang sudah tervalidasi
    if isinstance(data, list):  # pastikan isi JSON berupa list
        for item in data:
            try:
                # Validasi format deadline; jika salah akan memicu ValueError
                datetime.strptime(item["deadline"], "%Y-%m-%d")
                hasil.append({
                    # pakai id lama; jika tidak ada, buat id baru
                    "id": item.get("id") or uuid.uuid4().hex,
                    "nama": str(item["nama"]),  # nama wajib ada (KeyError jika tidak)
                    "mapel": str(item.get("mapel", "")),  # default string kosong
                    "detail": str(item.get("detail", "")),
                    "deadline": item["deadline"],
                    "selesai": bool(item.get("selesai", False)),  # default belum selesai
                })
            except (KeyError, ValueError, TypeError):
                continue  # data cacat dilewati, tidak membuat program crash
    return hasil


def simpan_data(daftar_tugas):
    """Menyimpan daftar tugas ke JSON (ke file sementara dulu agar aman)."""
    sementara = FILE_DATA + ".tmp"  # file perantara
    try:
        # Tulis dulu ke file sementara; indent=4 agar rapi, ensure_ascii=False agar karakter non-ASCII tetap terbaca
        with open(sementara, "w", encoding="utf-8") as f:
            json.dump(daftar_tugas, f, indent=4, ensure_ascii=False)
        # Ganti file asli dengan file sementara (aman, data lama tidak rusak jika gagal di tengah)
        os.replace(sementara, FILE_DATA)
        return True  # penyimpanan berhasil
    except OSError as e:
        QMessageBox.critical(None, "Gagal Menyimpan",
                             f"Data tidak dapat disimpan:\n{e}")
        return False  # penyimpanan gagal


# FUNGSI BANTU TANGGAL
def ke_tanggal(teks):
    """'YYYY-MM-DD' -> objek date."""
    # strptime mengubah teks menjadi datetime, .date() mengambil bagian tanggalnya saja
    return datetime.strptime(teks, "%Y-%m-%d").date()


def format_tanggal(tgl):
    """date -> 'DD-MM-YYYY' untuk tampilan."""
    return tgl.strftime("%d-%m-%Y")  # strftime mengubah date menjadi teks berformat


def sisa_hari(teks_deadline):
    """Selisih hari deadline dan hari ini (negatif = sudah lewat)."""
    # Hasil pengurangan dua date adalah timedelta; .days mengambil jumlah harinya
    return (ke_tanggal(teks_deadline) - date.today()).days


def teks_sisa(tugas):
    """Teks keterangan sisa waktu untuk kolom tabel."""
    if tugas["selesai"]:
        return "-"  # tugas selesai tidak perlu keterangan sisa waktu
    s = sisa_hari(tugas["deadline"])
    if s < 0:
        return f"Terlambat {abs(s)} hari"  # abs() agar angka tampil positif
    if s == 0:
        return "Hari ini!"
    if s == 1:
        return "Besok"
    return f"{s} hari lagi"


# CLASS UTAMA APLIKASI 
class Taskly(QWidget):  # window utama, turunan QWidget
    def __init__(self):
        super().__init__()  # jalankan konstruktor QWidget
        self.ui = Ui_Form()  # buat objek tampilan dari Qt Designer
        self.ui.setupUi(self)  # pasang semua komponen UI ke window ini
        self.setMinimumSize(1000, 650)  # ukuran minimum window (lebar, tinggi)

        # Tambahkan style: warna baris yang sedang dipilih di tabel (ditambah ke stylesheet yang sudah ada)
        self.setStyleSheet(
            self.styleSheet()
            + "\nQTableWidget::item:selected { background:#c5cae9; color:#1a237e; }"
        )

        self.tugas = muat_data()  # list semua tugas, dimuat dari file saat program dibuka
        self.id_dipilih = None  # ID tugas yang sedang diedit (None = mode tambah baru)
        self.sudah_diberi_notif = set()  # catatan notifikasi yang sudah muncul agar tidak berulang
        self._sedang_refresh = False  # penanda: sedang refresh tabel (supaya sinyal pilih diabaikan)

        self._atur_tabel()  # konfigurasi tampilan tabel
        self._hubungkan_tombol()  # hubungkan tombol ke fungsinya
        self.reset_form()  # kosongkan form di awal
        self.refresh_tabel()  # tampilkan data ke tabel

        # Cek deadline sekali, 400 ms setelah window tampil
        QTimer.singleShot(400, self.cek_deadline)
        # Timer berulang untuk pengecekan otomatis
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._cek_berkala)  # tiap interval, panggil _cek_berkala
        self.timer.start(INTERVAL_CEK_MS)  # mulai timer (60 detik sekali)

    def _atur_tabel(self):
        tbl = self.ui.tblTugas  # alias agar penulisan lebih singkat
        tbl.setSelectionBehavior(QAbstractItemView.SelectRows)  # klik memilih satu baris penuh
        tbl.setSelectionMode(QAbstractItemView.SingleSelection)  # hanya boleh pilih satu baris
        tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)  # sel tidak bisa diedit langsung
        tbl.verticalHeader().setDefaultSectionSize(36)  # tinggi tiap baris 36 px

        header = tbl.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)  # lebar kolom menyesuaikan isi
        header.setSectionResizeMode(2, QHeaderView.Stretch)  # kolom Nama Tugas melebar mengisi sisa ruang
        tbl.setColumnWidth(0, 40)  # lebar kolom No = 40 px

    def _hubungkan_tombol(self):
        ui = self.ui
        # connect(): menghubungkan sinyal (aksi pengguna) dengan fungsi (slot)
        ui.btnTambah.clicked.connect(self.tambah_tugas)
        ui.btnSimpan.clicked.connect(self.simpan_perubahan)
        ui.btnKosongkan.clicked.connect(self.reset_form)
        ui.btnToggle.clicked.connect(self.toggle_status)
        ui.btnHapus.clicked.connect(self.hapus_tugas)
        # Saat baris tabel dipilih, isi form dengan data tugas tersebut
        ui.tblTugas.itemSelectionChanged.connect(self.saat_dipilih)

    def reset_form(self):
        ui = self.ui
        self.id_dipilih = None  # kembali ke mode tambah baru
        ui.edtNama.clear()  # kosongkan input nama
        ui.edtMapel.clear()  # kosongkan input mata pelajaran
        ui.txtDetail.clear()  # kosongkan detail
        ui.dateDeadline.setDate(QDate.currentDate())  # deadline default = hari ini
        ui.cbStatus.setCurrentText(STATUS_BELUM)  # status default = belum selesai
        ui.btnSimpan.setEnabled(False)  # tombol Simpan dimatikan (hanya aktif saat edit)
        ui.btnTambah.setEnabled(True)  # tombol Tambah aktif

        self._sedang_refresh = True  # cegah saat_dipilih berjalan akibat clearSelection
        ui.tblTugas.clearSelection()  # hilangkan sorotan baris di tabel
        self._sedang_refresh = False

    def baca_form(self):
        """Validasi form. Mengembalikan dict data tugas atau None jika tidak valid."""
        ui = self.ui
        nama = ui.edtNama.text().strip()  # strip() membuang spasi di awal/akhir
        mapel = ui.edtMapel.text().strip()
        detail = ui.txtDetail.toPlainText().strip()  # ambil teks polos dari kotak multi-baris
        tgl = ui.dateDeadline.date().toPython()  # ubah QDate menjadi date Python

        # Validasi: nama dan mapel tidak boleh kosong
        if not nama:
            QMessageBox.warning(self, "Data Belum Lengkap", "Nama tugas wajib diisi.")
            return None
        if not mapel:
            QMessageBox.warning(self, "Data Belum Lengkap",
                                "Mata pelajaran wajib diisi.")
            return None

        # Kembalikan data dalam bentuk dictionary
        return {
            "nama": nama,
            "mapel": mapel,
            "detail": detail,
            "deadline": tgl.strftime("%Y-%m-%d"),  # simpan dalam format YYYY-MM-DD
            "selesai": ui.cbStatus.currentText() == STATUS_SELESAI,  # True jika status "Selesai"
        }

    def tambah_tugas(self):
        data = self.baca_form()  # ambil & validasi isi form
        if data is None:  # jika tidak valid, hentikan
            return
        data["id"] = uuid.uuid4().hex  # beri ID unik untuk tugas baru
        self.tugas.append(data)  # tambahkan ke daftar
        if simpan_data(self.tugas):  # simpan ke file; jika sukses:
            self.reset_form()  # kosongkan form
            self.refresh_tabel()  # perbarui tabel
            self.cek_deadline()  # cek ulang deadline
            QMessageBox.information(self, "Berhasil", "Tugas berhasil ditambahkan.")

    def simpan_perubahan(self):
        if not self.id_dipilih:  # tidak ada tugas yang sedang diedit
            return
        data = self.baca_form()
        if data is None:
            return
        # Cari tugas dengan ID yang sedang diedit, lalu timpa datanya
        for t in self.tugas:
            if t["id"] == self.id_dipilih:
                t.update(data)  # update() menimpa field dengan data baru
                break
        # Hapus catatan notifikasi lama tugas ini agar notifikasi bisa muncul lagi sesuai deadline baru
        self.sudah_diberi_notif = {k for k in self.sudah_diberi_notif
                                   if k[0] != self.id_dipilih}
        if simpan_data(self.tugas):
            self.refresh_tabel(pilih_id=self.id_dipilih)  # refresh sambil tetap memilih baris tadi
            self.cek_deadline()
            QMessageBox.information(self, "Berhasil", "Perubahan tugas disimpan.")

    def toggle_status(self):
        id_t = self._id_terpilih()  # ambil ID tugas yang dipilih di tabel
        if not id_t:  # belum ada yang dipilih
            QMessageBox.information(self, "Pilih Tugas",
                                    "Pilih salah satu tugas di daftar dulu.")
            return
        for t in self.tugas:
            if t["id"] == id_t:
                t["selesai"] = not t["selesai"]  # balik status: True <-> False
                # Sinkronkan combobox status di form
                self.ui.cbStatus.setCurrentText(
                    STATUS_SELESAI if t["selesai"] else STATUS_BELUM)
                break
        # Reset catatan notifikasi tugas ini
        self.sudah_diberi_notif = {k for k in self.sudah_diberi_notif if k[0] != id_t}
        if simpan_data(self.tugas):
            self.refresh_tabel(pilih_id=id_t)
            self.cek_deadline(tampilkan_popup=False)  # perbarui banner saja, tanpa popup

    def hapus_tugas(self):
        id_t = self._id_terpilih()
        if not id_t:
            QMessageBox.information(self, "Pilih Tugas",
                                    "Pilih salah satu tugas di daftar dulu.")
            return
        # next(...) mengambil tugas pertama yang cocok ID-nya; None jika tidak ditemukan
        tugas = next((t for t in self.tugas if t["id"] == id_t), None)
        if tugas is None:
            return
        # Minta konfirmasi sebelum menghapus
        jawab = QMessageBox.question(
            self, "Konfirmasi Hapus", f"Hapus tugas \"{tugas['nama']}\"?")
        if jawab != QMessageBox.Yes:  # jika pengguna menekan "No", batalkan
            return
        # Buat list baru tanpa tugas yang dihapus
        self.tugas = [t for t in self.tugas if t["id"] != id_t]
        if simpan_data(self.tugas):
            self.reset_form()
            self.refresh_tabel()
            self.cek_deadline(tampilkan_popup=False)

    def _id_terpilih(self):
        # Ambil daftar baris yang sedang dipilih di tabel
        baris = self.ui.tblTugas.selectionModel().selectedRows()
        if not baris:
            return None  # tidak ada baris terpilih
        # ID tugas disimpan di kolom 0 (lewat Qt.UserRole), ambil dari sana
        return self.ui.tblTugas.item(baris[0].row(), 0).data(Qt.UserRole)

    def saat_dipilih(self):
        """Isi form dengan data tugas yang dipilih (untuk dilihat / diedit)."""
        if self._sedang_refresh:  # abaikan jika perubahan seleksi berasal dari refresh otomatis
            return
        id_t = self._id_terpilih()
        if not id_t:
            return
        tugas = next((t for t in self.tugas if t["id"] == id_t), None)
        if tugas is None:
            return
        ui = self.ui
        self.id_dipilih = id_t  # masuk ke mode edit tugas ini
        # Tampilkan data tugas ke dalam form
        ui.edtNama.setText(tugas["nama"])
        ui.edtMapel.setText(tugas["mapel"])
        ui.txtDetail.setPlainText(tugas["detail"])
        tgl = ke_tanggal(tugas["deadline"])
        ui.dateDeadline.setDate(QDate(tgl.year, tgl.month, tgl.day))  # date Python -> QDate
        ui.cbStatus.setCurrentText(
            STATUS_SELESAI if tugas["selesai"] else STATUS_BELUM)
        ui.btnSimpan.setEnabled(True)  # aktifkan tombol Simpan karena sedang mengedit

    def urutkan_tugas(self):
        """Belum selesai di atas (deadline terdekat); selesai di bawah."""
        # Urut berdasarkan: status selesai (False dulu), lalu deadline, lalu nama (huruf kecil)
        return sorted(self.tugas,
                      key=lambda t: (t["selesai"], t["deadline"], t["nama"].lower()))

    def refresh_tabel(self, pilih_id=None):
        if pilih_id is None:
            pilih_id = self.id_dipilih  # default: pertahankan pilihan yang sedang aktif

        tbl = self.ui.tblTugas
        self._sedang_refresh = True  # matikan reaksi terhadap perubahan seleksi
        tbl.setRowCount(0)  # hapus semua baris lama

        baris_dipilih = None
        # Loop tugas yang sudah diurutkan; no dimulai dari 1 untuk nomor urut
        for no, t in enumerate(self.urutkan_tugas(), start=1):
            # Tentukan kategori warna baris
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
            warna_bg, warna_teks = WARNA_BARIS[tag]  # ambil warna sesuai kategori

            # Isi tiap kolom dalam satu baris
            nilai = [
                str(no),                                           # kolom 0: No
                STATUS_SELESAI if t["selesai"] else STATUS_BELUM,  # kolom 1: Status
                t["nama"],                                         # kolom 2: Nama Tugas
                t["mapel"],                                        # kolom 3: Mata Pelajaran
                format_tanggal(ke_tanggal(t["deadline"])),         # kolom 4: Deadline
                teks_sisa(t),                                      # kolom 5: Sisa Waktu
            ]
            baris = tbl.rowCount()  # indeks baris baru
            tbl.insertRow(baris)  # tambah baris kosong
            for kolom, teks in enumerate(nilai):
                item = QTableWidgetItem(teks)  # buat sel berisi teks
                if kolom in (0, 1, 4, 5):
                    item.setTextAlignment(Qt.AlignCenter)  # rata tengah untuk kolom tertentu
                item.setBackground(QBrush(QColor(warna_bg)))  # warna latar sel
                item.setForeground(QBrush(QColor(warna_teks)))  # warna teks sel
                if kolom == 0:
                    item.setData(Qt.UserRole, t["id"])  # simpan id tugas (tersembunyi) di kolom 0
                tbl.setItem(baris, kolom, item)  # pasang sel ke tabel

            if t["id"] == pilih_id:
                baris_dipilih = baris  # catat baris yang harus dipilih kembali

        # Pilih ulang baris sebelumnya dan gulir agar terlihat
        if baris_dipilih is not None:
            tbl.selectRow(baris_dipilih)
            tbl.scrollToItem(tbl.item(baris_dipilih, 0))
        self._sedang_refresh = False  # aktifkan lagi reaksi seleksi

        # Hitung dan tampilkan ringkasan di footer
        total = len(self.tugas)
        selesai = sum(1 for t in self.tugas if t["selesai"])  # hitung tugas selesai
        self.ui.lblFooter.setText(
            f"Total: {total}   |   Belum selesai: {total - selesai}   |   Selesai: {selesai}")
        self.perbarui_statistik()  # perbarui kartu statistik

    def perbarui_statistik(self):
        total = len(self.tugas)
        selesai = sum(1 for t in self.tugas if t["selesai"])
        belum = total - selesai
        # Tugas "mendesak": belum selesai & sisa hari antara 0 sampai batas notifikasi
        mendesak = sum(
            1 for t in self.tugas
            if not t["selesai"]
            and 0 <= sisa_hari(t["deadline"]) <= BATAS_HARI_NOTIFIKASI
        )
        # Tampilkan angka ke label statistik
        self.ui.lblTotal.setText(str(total))
        self.ui.lblBelum.setText(str(belum))
        self.ui.lblSelesai.setText(str(selesai))
        self.ui.lblMendesak.setText(str(mendesak))

    def _atur_banner(self, bg, fg, teks):
        # Atur warna latar, warna teks, dan isi banner peringatan di atas
        self.ui.lblBanner.setStyleSheet(
            f"background:{bg}; color:{fg}; padding:8px; font-weight:bold;")
        self.ui.lblBanner.setText(teks)

    def cek_deadline(self, tampilkan_popup=True):
        """Memperbarui banner dan (opsional) menampilkan popup peringatan."""
        mendekati, terlewat = [], []  # dua list penampung hasil pengelompokan
        for t in self.urutkan_tugas():
            if t["selesai"]:
                continue  # tugas selesai tidak perlu dicek
            s = sisa_hari(t["deadline"])
            if s < 0:
                terlewat.append((t, s))  # sudah lewat deadline
            elif s <= BATAS_HARI_NOTIFIKASI:
                mendekati.append((t, s))  # deadline dalam waktu dekat

        # Tentukan isi dan warna banner berdasarkan kondisi (prioritas: terlewat > mendekati > aman)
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

        if not tampilkan_popup:  # jika popup tidak diminta, selesai sampai sini
            return

        # Saring hanya tugas yang BELUM pernah dinotifikasi, supaya popup tidak muncul berulang
        baru_terlewat = [(t, s) for t, s in terlewat
                         if (t["id"], "lewat") not in self.sudah_diberi_notif]
        baru_mendekati = [(t, s) for t, s in mendekati
                          if (t["id"], "dekat") not in self.sudah_diberi_notif]

        # Popup untuk tugas yang terlewat
        if baru_terlewat:
            baris = [
                f"• {t['nama']} ({t['mapel']}) - deadline "
                f"{format_tanggal(ke_tanggal(t['deadline']))}, terlambat {abs(s)} hari"
                for t, s in baru_terlewat
            ]
            for t, _ in baru_terlewat:
                self.sudah_diberi_notif.add((t["id"], "lewat"))  # tandai sudah diberi notifikasi
            QMessageBox.critical(
                self, "⛔ Deadline Terlewat!",
                "Tugas berikut sudah melewati deadline tetapi BELUM selesai:\n\n"
                + "\n".join(baris))

        # Popup untuk tugas yang mendekati deadline
        if baru_mendekati:
            baris = []
            for t, s in baru_mendekati:
                # Keterangan sisa waktu dalam bahasa yang mudah dibaca
                ket = "HARI INI" if s == 0 else ("besok" if s == 1 else f"{s} hari lagi")
                baris.append(
                    f"• {t['nama']} ({t['mapel']}) - deadline "
                    f"{format_tanggal(ke_tanggal(t['deadline']))} ({ket})")
                self.sudah_diberi_notif.add((t["id"], "dekat"))  # tandai sudah diberi notifikasi
            QMessageBox.warning(
                self, "⚠ Deadline Segera Tiba!",
                f"Deadline tugas berikut tinggal {BATAS_HARI_NOTIFIKASI} hari atau kurang:\n\n"
                + "\n".join(baris))

    def _cek_berkala(self):
        """Dijalankan tiap menit: perbarui tabel dan cek deadline."""
        self.refresh_tabel()  # perbarui tampilan (sisa hari & warna bisa berubah)
        self.cek_deadline()  # cek deadline lagi


# TITIK MASUK PROGRAM
def main():
    app = QApplication(sys.argv)  # buat aplikasi Qt (wajib ada sebelum membuat widget)
    jendela = Taskly()  # buat window utama
    jendela.show()  # tampilkan window
    sys.exit(app.exec())  # jalankan event loop; keluar dengan kode status yang sesuai


# Blok ini hanya jalan jika file dieksekusi langsung (bukan di-import dari file lain)
if __name__ == "__main__":
    main()