#FILE FOR CUSTOM COMBOBOX WIDGETS
#DEPENDENCIES
#Third Party Imports
#from the module(directory) PySide6, access QtWidgets folder and import QComboBox class
#allows usage of QComboBox which is a dropdown list widget
from PySide6.QtWidgets import QComboBox

#CLASSES
#create a class for the custom combobox widget for the mod manager app, inheriting from QComboBox
class ModManagerComboBox(QComboBox):
    #initialize the class with an optional parent widget
    def __init__(self, parent= None):
        super().__init__(parent)
        