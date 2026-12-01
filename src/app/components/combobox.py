#File for Custom Combo Box Widgets
#Dependencies
#Within the PySide6 library, go to QtWidgets folder and import the ff
from PySide6.QtWidgets import QComboBox

class ModManagerComboBox(QComboBox):
    def __init__(self, parent= None):
        super().__init__(parent)
        