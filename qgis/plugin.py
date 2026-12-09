"""QGIS plugin: look up botanical synonyms and English common names of plant names.

Only the looked-up name is sent to api.catalogueoflife.org and api.gbif.org.
SaatPilot - https://www.saatpilot.de
"""

import os

from qgis.core import QgsMapLayer
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import (
    QAction,
    QApplication,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextBrowser,
    QVBoxLayout,
)

from .botanical.api import LookupError_, lookup_taxon
from .botanical.detect import find_plant_names
from .botanical.format import format_record
from .i18n import tr, ui_language

HOMEPAGE = "https://www.saatpilot.de"


def _fetch(url):
    from .network import qgis_fetch

    return qgis_fetch(url)


class LookupDialog(QDialog):
    def __init__(self, iface, parent=None, fetch=None):
        super().__init__(parent)
        self.iface = iface
        self.fetch = fetch or _fetch
        self.lang = ui_language()
        self.setWindowTitle(tr("window", self.lang))
        self.resize(520, 560)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText(tr("placeholder", self.lang))
        self.lookup_button = QPushButton(tr("lookup", self.lang))
        self.mode_combo = QComboBox()
        self.mode_combo.addItem(tr("modeBoth", self.lang), "both")
        self.mode_combo.addItem(tr("modeSynonyms", self.lang), "synonyms")
        self.mode_combo.addItem(tr("modeEnglish", self.lang), "vernacular")
        self.field_combo = QComboBox()
        self.selection_button = QPushButton(tr("useSelection", self.lang))
        self.output = QTextBrowser()
        self.output.setOpenExternalLinks(True)

        row = QHBoxLayout()
        row.addWidget(self.name_edit, 1)
        row.addWidget(self.lookup_button)
        layer_row = QHBoxLayout()
        layer_row.addWidget(QLabel(tr("field", self.lang)))
        layer_row.addWidget(self.field_combo, 1)
        layer_row.addWidget(self.selection_button)
        credit = QLabel(tr("credit", self.lang).format(HOMEPAGE))
        credit.setOpenExternalLinks(True)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(row)
        layout.addWidget(self.mode_combo)
        layout.addLayout(layer_row)
        layout.addWidget(self.output, 1)
        layout.addWidget(credit)
        layout.addWidget(buttons)

        self.lookup_button.clicked.connect(self.run_lookup)
        self.name_edit.returnPressed.connect(self.run_lookup)
        self.mode_combo.currentIndexChanged.connect(self._rerender)
        self.selection_button.clicked.connect(self.use_selected_feature)
        self.record = None
        self.refresh_fields()

    def _active_vector_layer(self):
        layer = self.iface.activeLayer() if self.iface else None
        if layer is None:
            return None
        vector_type = getattr(getattr(QgsMapLayer, "LayerType", QgsMapLayer), "VectorLayer")
        return layer if layer.type() == vector_type else None

    def refresh_fields(self):
        self.field_combo.clear()
        layer = self._active_vector_layer()
        if layer is None:
            self.field_combo.setEnabled(False)
            self.selection_button.setEnabled(False)
            return
        for field in layer.fields():
            self.field_combo.addItem(field.name())
        self.field_combo.setEnabled(True)
        self.selection_button.setEnabled(True)

    def use_selected_feature(self):
        layer = self._active_vector_layer()
        if layer is None or not self.field_combo.currentText():
            return
        features = layer.selectedFeatures()
        if not features:
            self.output.setPlainText(tr("selectFirst", self.lang))
            return
        value = features[0][self.field_combo.currentText()]
        text = "" if value is None else str(value)
        hits = find_plant_names(text)
        self.name_edit.setText(hits[0]["lookupName"] if hits else text.strip())
        self.run_lookup()

    def run_lookup(self):
        name = self.name_edit.text().strip()
        if not name:
            return
        self.output.setPlainText(tr("loading", self.lang))
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        try:
            self.record = lookup_taxon(name, self.fetch)
        except LookupError_:
            self.record = None
            self.output.setPlainText(tr("network", self.lang))
            return
        finally:
            QApplication.restoreOverrideCursor()
        self._rerender()

    def _rerender(self):
        if self.record is not None:
            self.output.setPlainText(format_record(self.record, self.mode_combo.currentData(), self.lang))


class BotanicalSynonymsPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dialog = None

    def initGui(self):  # noqa: N802 (QGIS API name)
        icon = QIcon(os.path.join(os.path.dirname(__file__), "icon.png"))
        self.action = QAction(icon, tr("action"), self.iface.mainWindow())
        self.action.setToolTip(tr("tooltip"))
        self.action.triggered.connect(self.show_dialog)
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu(tr("menu"), self.action)

    def unload(self):
        if self.action is not None:
            self.iface.removePluginMenu(tr("menu"), self.action)
            self.iface.removeToolBarIcon(self.action)
            self.action = None
        if self.dialog is not None:
            self.dialog.deleteLater()
            self.dialog = None

    def show_dialog(self):
        if self.dialog is None:
            self.dialog = LookupDialog(self.iface, self.iface.mainWindow())
        self.dialog.refresh_fields()
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()
