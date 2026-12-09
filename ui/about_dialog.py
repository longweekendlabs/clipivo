from __future__ import annotations

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPen, QPixmap
from PySide6.QtWidgets import QDialog, QFrame, QHBoxLayout, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout

from version import __app_name__, __copyright__, __org_name__, __repository__ as REPOSITORY_URL, __tagline__, __version__
from version import __website__ as WEBSITE_URL

from core.downloads import APP_DIR

from . import lwl_support
from .styles import PALETTE


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"About {__app_name__}")
        self.setModal(True)
        self.setFixedWidth(470)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(26, 24, 26, 20)
        layout.setSpacing(10)

        mark = QLabel()
        mark.setPixmap(self._lwl_logo(140))
        mark.setAlignment(Qt.AlignHCenter)
        mark.setToolTip("Long Weekend Labs")
        layout.addWidget(mark)

        name = QLabel(__app_name__)
        name.setAlignment(Qt.AlignHCenter)
        font = QFont("Inter", 20)
        font.setBold(True)
        name.setFont(font)
        name.setStyleSheet(f"color: {PALETTE['accent']}; font-size: 22px; font-weight: 700;")
        layout.addWidget(name)

        version = QLabel(f"Version {__version__}  ·  {__tagline__}")
        version.setAlignment(Qt.AlignHCenter)
        version.setStyleSheet(f"color: {PALETTE['secondary']};")
        version.setToolTip("Clipivo application version")
        layout.addWidget(version)

        description = QLabel(
            "Give Clipivo a few photos of someone, press Start, and it finds every time "
            "they are on screen and saves those moments. Everything runs on this computer."
        )
        description.setWordWrap(True)
        description.setAlignment(Qt.AlignHCenter)
        description.setStyleSheet(f"color: {PALETTE['secondary']};")
        layout.addWidget(description)

        divider = QFrame()
        divider.setFrameShape(QFrame.HLine)
        divider.setToolTip("About section divider")
        layout.addWidget(divider)

        chip = QLabel("FREE & OPEN SOURCE · MIT")
        chip.setAlignment(Qt.AlignHCenter)
        chip.setStyleSheet(
            f"color: {PALETTE['accent']}; border: 1px solid {PALETTE['accent']}; border-radius: 4px;"
            " padding: 2px 8px; font-size: 10px; font-weight: bold;"
        )
        chip_row = QHBoxLayout()
        chip_row.addStretch()
        chip_row.addWidget(chip)
        chip_row.addStretch()
        layout.addLayout(chip_row)

        notice = QLabel(
            "No licence key, no trial, no subscription. The face models Clipivo downloads are "
            "InsightFace's buffalo_l pack, for non-commercial research use under InsightFace's terms."
        )
        notice.setWordWrap(True)
        notice.setAlignment(Qt.AlignHCenter)
        notice.setStyleSheet(f"color: {PALETTE['secondary']}; font-size: 11px;")
        notice.setToolTip("Licence and face-model terms")
        layout.addWidget(notice)

        link_style = f"color:{PALETTE['accent']}; text-decoration:none"
        links = QLabel(
            " · ".join(
                f"<a href='{url}' style='{link_style}'>{label}</a>"
                for label, url in (
                    ("longweekendlabs.app", WEBSITE_URL),
                    ("GitHub", REPOSITORY_URL),
                    ("Report an issue", f"{REPOSITORY_URL}/issues"),
                )
            )
        )
        links.setTextFormat(Qt.RichText)
        links.setOpenExternalLinks(True)
        links.setAlignment(Qt.AlignHCenter)
        links.setToolTip("Opens in your browser")
        layout.addWidget(links)

        org = QLabel(f"Made with <span style='color:{PALETTE['accent']}'>♥</span> by {__org_name__}<br>{__copyright__}")
        org.setTextFormat(Qt.RichText)
        org.setAlignment(Qt.AlignHCenter)
        org.setStyleSheet(f"color: {PALETTE['secondary']};")
        org.setToolTip("Clipivo is a Long Weekend Labs project")
        layout.addWidget(org)

        layout.addWidget(lwl_support.SupportBox(self))

        licence_button = QPushButton("Licence")
        licence_button.setToolTip("Show the full MIT licence")
        licence_button.clicked.connect(self._show_licence)
        close_button = QPushButton("Close")
        close_button.setToolTip("Close the About window")
        close_button.clicked.connect(self.accept)
        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(licence_button)
        row.addWidget(close_button)
        row.addStretch()
        layout.addLayout(row)

    def _show_licence(self) -> None:
        """The licence as the repository ships it, read from LICENSE rather than retyped."""
        try:
            text = (APP_DIR / "LICENSE").read_text(encoding="utf-8")
        except OSError:
            text = f"MIT License. See {REPOSITORY_URL}/blob/main/LICENSE"
        dialog = QDialog(self)
        dialog.setWindowTitle("Licence")
        dialog.resize(560, 520)
        box = QVBoxLayout(dialog)
        view = QPlainTextEdit(text)
        view.setReadOnly(True)
        box.addWidget(view)
        close = QPushButton("Close")
        close.clicked.connect(dialog.accept)
        box.addWidget(close, 0, Qt.AlignRight)
        dialog.exec()

    def _lwl_logo(self, size: int) -> QPixmap:
        """The round Long Weekend Labs logo, or the drawn LWL mark if the file is missing."""
        ratio = self.devicePixelRatioF()
        pixmap = QPixmap(str(APP_DIR / "assets" / "brand" / "long-weekend-labs-logo.png"))
        if pixmap.isNull():
            return self._lwl_mark(52)
        pixmap = pixmap.scaled(round(size * ratio), round(size * ratio), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        pixmap.setDevicePixelRatio(ratio)
        return pixmap

    @staticmethod
    def _lwl_mark(size: int) -> QPixmap:
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(QPen(QColor(PALETTE["accent"]), 1.6))
        painter.setBrush(QColor("#241917"))
        painter.drawRoundedRect(QRectF(1, 1, size - 2, size - 2), 11, 11)
        painter.setPen(QColor(PALETTE["accent"]))
        font = QFont("Inter")
        font.setBold(True)
        font.setPixelSize(round(size * 0.32))
        painter.setFont(font)
        painter.drawText(pixmap.rect(), Qt.AlignCenter, "LWL")
        painter.end()
        return pixmap

