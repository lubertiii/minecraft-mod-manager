#File for Custom Label Widgets
#Dependencies
#Within the PySide6 library, go to QtWidgets folder and import the ff
from PySide6.QtWidgets import QLabel

class ModManagerLabel(QLabel):
    def __init__(self, text: str, parent= None):
        super().__init__(text, parent)

        