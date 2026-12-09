#FILE FOR CUSTOM LABEL WIDGETS
#DEPENDENCIES
#from module(directory) PySide6, access QtWidgets folder and import QLabel
#allows usage of QLabel widget
from PySide6.QtWidgets import QLabel

#create a class for the custom label widget for the mod manager app, inheriting from QLabel
class ModManagerLabel(QLabel):
    #initialize the class with an optional parent widget
    def __init__(self, text: str, parent= None):
        super().__init__(text, parent)

        