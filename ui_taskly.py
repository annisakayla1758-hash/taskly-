# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'taskly.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDateEdit,
    QFrame, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1100, 700)
        Form.setStyleSheet(u"QWidget#Form { background:#dfe3f5; }\n"
"QLabel { background:transparent; color:#1a1a2e; }\n"
"QLabel#lblTitle { font-size:26px; font-weight:bold; color:#2b3a8f; }\n"
"QLabel#lblTagline { color:#9aa3cc; font-style:italic; }\n"
"QLabel#lblBanner { background:#e3f2d0; color:#1b5e20; padding:8px; font-weight:bold; }\n"
"QLabel#lblFormTitle, QLabel#lblDaftar { font-size:15px; font-weight:bold; }\n"
"QFrame#cardTotal, QFrame#cardBelum, QFrame#cardSelesai, QFrame#cardMendesak { background:white; border:1px solid #cfd4e8; }\n"
"QFrame#cardTotal QLabel, QFrame#cardBelum QLabel, QFrame#cardSelesai QLabel, QFrame#cardMendesak QLabel { border:none; background:transparent; }\n"
"QLineEdit, QTextEdit, QComboBox, QDateEdit { background:white; border:1px solid #aaaaaa; padding:4px; }\n"
"QPushButton { background:#3f51b5; color:white; padding:8px; border:none; font-weight:bold; }\n"
"QPushButton:hover { background:#34429a; }\n"
"QPushButton:disabled { background:#b8bdd6; color:#eeeeee; }\n"
"QTableWidget { background:white; b"
                        "order:1px solid #cfd4e8; alternate-background-color:#f3f5fc; }\n"
"QHeaderView::section { background:#c5cae9; color:#1a237e; font-weight:bold; padding:6px; border:1px solid #9fa8da; }")
        self.mainLayout = QVBoxLayout(Form)
        self.mainLayout.setObjectName(u"mainLayout")
        self.headerWidget = QWidget(Form)
        self.headerWidget.setObjectName(u"headerWidget")
        self.headerLayout = QHBoxLayout(self.headerWidget)
        self.headerLayout.setObjectName(u"headerLayout")
        self.headerLayout.setContentsMargins(0, 0, 0, 0)
        self.lblTitle = QLabel(self.headerWidget)
        self.lblTitle.setObjectName(u"lblTitle")

        self.headerLayout.addWidget(self.lblTitle)

        self.headerSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.headerLayout.addItem(self.headerSpacer)

        self.lblTagline = QLabel(self.headerWidget)
        self.lblTagline.setObjectName(u"lblTagline")

        self.headerLayout.addWidget(self.lblTagline)


        self.mainLayout.addWidget(self.headerWidget)

        self.lblBanner = QLabel(Form)
        self.lblBanner.setObjectName(u"lblBanner")

        self.mainLayout.addWidget(self.lblBanner)

        self.statsWidget = QWidget(Form)
        self.statsWidget.setObjectName(u"statsWidget")
        self.statsLayout = QHBoxLayout(self.statsWidget)
        self.statsLayout.setObjectName(u"statsLayout")
        self.statsLayout.setContentsMargins(0, 0, 0, 0)
        self.cardTotal = QFrame(self.statsWidget)
        self.cardTotal.setObjectName(u"cardTotal")
        self.cardTotalLayout = QVBoxLayout(self.cardTotal)
        self.cardTotalLayout.setObjectName(u"cardTotalLayout")
        self.lblTotalTitle = QLabel(self.cardTotal)
        self.lblTotalTitle.setObjectName(u"lblTotalTitle")
        self.lblTotalTitle.setAlignment(Qt.AlignCenter)

        self.cardTotalLayout.addWidget(self.lblTotalTitle)

        self.lblTotal = QLabel(self.cardTotal)
        self.lblTotal.setObjectName(u"lblTotal")
        self.lblTotal.setStyleSheet(u"font-size:30px; font-weight:bold; color:#3f51b5;")
        self.lblTotal.setAlignment(Qt.AlignCenter)

        self.cardTotalLayout.addWidget(self.lblTotal)


        self.statsLayout.addWidget(self.cardTotal)

        self.cardBelum = QFrame(self.statsWidget)
        self.cardBelum.setObjectName(u"cardBelum")
        self.cardBelumLayout = QVBoxLayout(self.cardBelum)
        self.cardBelumLayout.setObjectName(u"cardBelumLayout")
        self.lblBelumTitle = QLabel(self.cardBelum)
        self.lblBelumTitle.setObjectName(u"lblBelumTitle")
        self.lblBelumTitle.setAlignment(Qt.AlignCenter)

        self.cardBelumLayout.addWidget(self.lblBelumTitle)

        self.lblBelum = QLabel(self.cardBelum)
        self.lblBelum.setObjectName(u"lblBelum")
        self.lblBelum.setStyleSheet(u"font-size:30px; font-weight:bold; color:#e69500;")
        self.lblBelum.setAlignment(Qt.AlignCenter)

        self.cardBelumLayout.addWidget(self.lblBelum)


        self.statsLayout.addWidget(self.cardBelum)

        self.cardSelesai = QFrame(self.statsWidget)
        self.cardSelesai.setObjectName(u"cardSelesai")
        self.cardSelesaiLayout = QVBoxLayout(self.cardSelesai)
        self.cardSelesaiLayout.setObjectName(u"cardSelesaiLayout")
        self.lblSelesaiTitle = QLabel(self.cardSelesai)
        self.lblSelesaiTitle.setObjectName(u"lblSelesaiTitle")
        self.lblSelesaiTitle.setAlignment(Qt.AlignCenter)

        self.cardSelesaiLayout.addWidget(self.lblSelesaiTitle)

        self.lblSelesai = QLabel(self.cardSelesai)
        self.lblSelesai.setObjectName(u"lblSelesai")
        self.lblSelesai.setStyleSheet(u"font-size:30px; font-weight:bold; color:#2e7d32;")
        self.lblSelesai.setAlignment(Qt.AlignCenter)

        self.cardSelesaiLayout.addWidget(self.lblSelesai)


        self.statsLayout.addWidget(self.cardSelesai)

        self.cardMendesak = QFrame(self.statsWidget)
        self.cardMendesak.setObjectName(u"cardMendesak")
        self.cardMendesakLayout = QVBoxLayout(self.cardMendesak)
        self.cardMendesakLayout.setObjectName(u"cardMendesakLayout")
        self.lblMendesakTitle = QLabel(self.cardMendesak)
        self.lblMendesakTitle.setObjectName(u"lblMendesakTitle")
        self.lblMendesakTitle.setAlignment(Qt.AlignCenter)

        self.cardMendesakLayout.addWidget(self.lblMendesakTitle)

        self.lblMendesak = QLabel(self.cardMendesak)
        self.lblMendesak.setObjectName(u"lblMendesak")
        self.lblMendesak.setStyleSheet(u"font-size:30px; font-weight:bold; color:#e53935;")
        self.lblMendesak.setAlignment(Qt.AlignCenter)

        self.cardMendesakLayout.addWidget(self.lblMendesak)


        self.statsLayout.addWidget(self.cardMendesak)


        self.mainLayout.addWidget(self.statsWidget)

        self.bodyWidget = QWidget(Form)
        self.bodyWidget.setObjectName(u"bodyWidget")
        self.bodyLayout = QHBoxLayout(self.bodyWidget)
        self.bodyLayout.setObjectName(u"bodyLayout")
        self.bodyLayout.setContentsMargins(0, 0, 0, 0)
        self.formWidget = QWidget(self.bodyWidget)
        self.formWidget.setObjectName(u"formWidget")
        self.formWidget.setMinimumSize(QSize(280, 0))
        self.formWidget.setMaximumSize(QSize(320, 16777215))
        self.formLayout = QVBoxLayout(self.formWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.lblFormTitle = QLabel(self.formWidget)
        self.lblFormTitle.setObjectName(u"lblFormTitle")

        self.formLayout.addWidget(self.lblFormTitle)

        self.lblNama = QLabel(self.formWidget)
        self.lblNama.setObjectName(u"lblNama")

        self.formLayout.addWidget(self.lblNama)

        self.edtNama = QLineEdit(self.formWidget)
        self.edtNama.setObjectName(u"edtNama")

        self.formLayout.addWidget(self.edtNama)

        self.lblMapel = QLabel(self.formWidget)
        self.lblMapel.setObjectName(u"lblMapel")

        self.formLayout.addWidget(self.lblMapel)

        self.edtMapel = QLineEdit(self.formWidget)
        self.edtMapel.setObjectName(u"edtMapel")

        self.formLayout.addWidget(self.edtMapel)

        self.lblDetail = QLabel(self.formWidget)
        self.lblDetail.setObjectName(u"lblDetail")

        self.formLayout.addWidget(self.lblDetail)

        self.txtDetail = QTextEdit(self.formWidget)
        self.txtDetail.setObjectName(u"txtDetail")
        self.txtDetail.setMaximumSize(QSize(16777215, 110))

        self.formLayout.addWidget(self.txtDetail)

        self.lblTanggal = QLabel(self.formWidget)
        self.lblTanggal.setObjectName(u"lblTanggal")

        self.formLayout.addWidget(self.lblTanggal)

        self.dateDeadline = QDateEdit(self.formWidget)
        self.dateDeadline.setObjectName(u"dateDeadline")
        self.dateDeadline.setCalendarPopup(True)
        self.dateDeadline.setDate(QDate(2026, 12, 5))

        self.formLayout.addWidget(self.dateDeadline)

        self.lblStatus = QLabel(self.formWidget)
        self.lblStatus.setObjectName(u"lblStatus")

        self.formLayout.addWidget(self.lblStatus)

        self.cbStatus = QComboBox(self.formWidget)
        self.cbStatus.addItem("")
        self.cbStatus.addItem("")
        self.cbStatus.setObjectName(u"cbStatus")

        self.formLayout.addWidget(self.cbStatus)

        self.btnTambah = QPushButton(self.formWidget)
        self.btnTambah.setObjectName(u"btnTambah")

        self.formLayout.addWidget(self.btnTambah)

        self.btnSimpan = QPushButton(self.formWidget)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setEnabled(False)

        self.formLayout.addWidget(self.btnSimpan)

        self.btnKosongkan = QPushButton(self.formWidget)
        self.btnKosongkan.setObjectName(u"btnKosongkan")

        self.formLayout.addWidget(self.btnKosongkan)

        self.formSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formLayout.addItem(self.formSpacer)


        self.bodyLayout.addWidget(self.formWidget)

        self.listWidget = QWidget(self.bodyWidget)
        self.listWidget.setObjectName(u"listWidget")
        self.listLayout = QVBoxLayout(self.listWidget)
        self.listLayout.setObjectName(u"listLayout")
        self.listLayout.setContentsMargins(0, 0, 0, 0)
        self.lblDaftar = QLabel(self.listWidget)
        self.lblDaftar.setObjectName(u"lblDaftar")

        self.listLayout.addWidget(self.lblDaftar)

        self.tblTugas = QTableWidget(self.listWidget)
        if (self.tblTugas.columnCount() < 6):
            self.tblTugas.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblTugas.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblTugas.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblTugas.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblTugas.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblTugas.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tblTugas.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tblTugas.setObjectName(u"tblTugas")
        self.tblTugas.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tblTugas.setAlternatingRowColors(True)
        self.tblTugas.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tblTugas.verticalHeader().setVisible(False)

        self.listLayout.addWidget(self.tblTugas)

        self.bottomLayout = QHBoxLayout()
        self.bottomLayout.setObjectName(u"bottomLayout")
        self.btnToggle = QPushButton(self.listWidget)
        self.btnToggle.setObjectName(u"btnToggle")

        self.bottomLayout.addWidget(self.btnToggle)

        self.btnHapus = QPushButton(self.listWidget)
        self.btnHapus.setObjectName(u"btnHapus")

        self.bottomLayout.addWidget(self.btnHapus)

        self.bottomSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.bottomLayout.addItem(self.bottomSpacer)

        self.lblFooter = QLabel(self.listWidget)
        self.lblFooter.setObjectName(u"lblFooter")

        self.bottomLayout.addWidget(self.lblFooter)


        self.listLayout.addLayout(self.bottomLayout)


        self.bodyLayout.addWidget(self.listWidget)


        self.mainLayout.addWidget(self.bodyWidget)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Taskly", None))
        self.lblTitle.setText(QCoreApplication.translate("Form", u"Taskly", None))
        self.lblTagline.setText(QCoreApplication.translate("Form", u"Manage your tasks, manage your time", None))
        self.lblBanner.setText(QCoreApplication.translate("Form", u"\u2714 Tidak ada deadline yang mendesak. Tetap semangat!", None))
        self.lblTotalTitle.setText(QCoreApplication.translate("Form", u"Total Tugas", None))
        self.lblTotal.setText(QCoreApplication.translate("Form", u"0", None))
        self.lblBelumTitle.setText(QCoreApplication.translate("Form", u"Belum Selesai", None))
        self.lblBelum.setText(QCoreApplication.translate("Form", u"0", None))
        self.lblSelesaiTitle.setText(QCoreApplication.translate("Form", u"Selesai", None))
        self.lblSelesai.setText(QCoreApplication.translate("Form", u"0", None))
        self.lblMendesakTitle.setText(QCoreApplication.translate("Form", u"Deadline Mendesak", None))
        self.lblMendesak.setText(QCoreApplication.translate("Form", u"0", None))
        self.lblFormTitle.setText(QCoreApplication.translate("Form", u"Form Tugas", None))
        self.lblNama.setText(QCoreApplication.translate("Form", u"Nama Tugas", None))
        self.lblMapel.setText(QCoreApplication.translate("Form", u"Mata Pelajaran", None))
        self.lblDetail.setText(QCoreApplication.translate("Form", u"Detail Tugas", None))
        self.lblTanggal.setText(QCoreApplication.translate("Form", u"Tanggal Deadline", None))
        self.dateDeadline.setDisplayFormat(QCoreApplication.translate("Form", u"d MMMM yyyy", None))
        self.lblStatus.setText(QCoreApplication.translate("Form", u"Status Tugas", None))
        self.cbStatus.setItemText(0, QCoreApplication.translate("Form", u"Belum Selesai", None))
        self.cbStatus.setItemText(1, QCoreApplication.translate("Form", u"Selesai", None))

        self.btnTambah.setText(QCoreApplication.translate("Form", u"\uff0b Tambah Tugas", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan Perubahan", None))
        self.btnKosongkan.setText(QCoreApplication.translate("Form", u"Kosongkan Form", None))
        self.lblDaftar.setText(QCoreApplication.translate("Form", u"Daftar Tugas (deadline terdekat di atas)", None))
        ___qtablewidgetitem = self.tblTugas.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"No", None))
        ___qtablewidgetitem1 = self.tblTugas.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Status", None))
        ___qtablewidgetitem2 = self.tblTugas.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nama Tugas", None))
        ___qtablewidgetitem3 = self.tblTugas.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Mata Pelajaran", None))
        ___qtablewidgetitem4 = self.tblTugas.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Deadline", None))
        ___qtablewidgetitem5 = self.tblTugas.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Sisa Waktu", None))
        self.btnToggle.setText(QCoreApplication.translate("Form", u"\u2611 Tandai Selesai / Belum", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus Tugas", None))
        self.lblFooter.setText(QCoreApplication.translate("Form", u"Total: 0   |   Belum selesai: 0   |   Selesai: 0", None))
    # retranslateUi

