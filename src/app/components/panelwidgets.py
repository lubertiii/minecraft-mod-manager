#File for Custom QWidgets (Panel Widget)
#Dependencies
#Within the PySide6 library, go to QtWidgets folder and import the ff
from PySide6.QtWidgets import QWidget, QVBoxLayout
from .groupbox import ModManagerGroupBox


class PanelWidget(QWidget):
    def __init__(self, parent= None):
        super().__init__(parent)

    #The Left Panel of Main Window
    def leftPanel(self, group_A: ModManagerGroupBox, group_B: ModManagerGroupBox):
        #set a fixed size to left panel
        self.setFixedWidth(300)
        
        #set layout for widget groups inside the left panel
        left_layout = QVBoxLayout()
        left_layout.addWidget(group_A)
        left_layout.addWidget(group_B)

        self.setLayout(left_layout)

        return self

    #The Right Panel of Main Window
    def rightPanel(self, group_A: ModManagerGroupBox):
        #set layout
        right_layout = QVBoxLayout()
        right_layout.addWidget(group_A)

        self.setLayout(right_layout)

        return self

