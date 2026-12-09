#FILE FOR CUSTOM QWIDGETS (PANEL WIDGET)
#DEPENDENCIES
#Third Party Imports
#from the module(directory) PySide6, access QtWidgets folder and import QWidget & QVBoxLayout
#allows usage of QWidget and QVBoxLayout class
from PySide6.QtWidgets import QWidget, QVBoxLayout

#Local Imports
#from the directory of the current file, access "groupbox" file and import ModManagerGroupBox
#allows usage of custom groupbox for the mod manager app
from .groupbox import ModManagerGroupBox

#CLASSES
#create a class for the custom Panel Widget(QWidget) for the mod manager app, inheriting from QWidget
class PanelWidget(QWidget):
    #initialize the class with an optional parent widget
    def __init__(self, parent= None):
        super().__init__(parent)

    #The Left Panel of Main Window, takes in group A (left) and group B (left)
    def leftPanel(self, group_A: ModManagerGroupBox, group_B: ModManagerGroupBox):
        #set a fixed size to left panel
        self.setFixedWidth(300)
        
        #set layout for widget groups inside the left panel
        #initialize the vertical layout
        left_layout = QVBoxLayout()

        #stack group A and group B on top of each other
        left_layout.addWidget(group_A)
        left_layout.addWidget(group_B)

        #set the overall layout of left panel
        self.setLayout(left_layout)

        #return PanelWidget instance(Left Panel) to main window
        return self

    #The Right Panel of Main Window, takes in group A (right) and group B (right)
    def rightPanel(self, group_A: ModManagerGroupBox):
        
        #set layout for widget groups inside right panel
        #initialize the vertical layout
        right_layout = QVBoxLayout()

        #stack group A and group B on top of each other
        right_layout.addWidget(group_A)

        #set the overall layout of left panel
        self.setLayout(right_layout)

        #return PanelWidget instance(Right Panel) to main window
        return self

