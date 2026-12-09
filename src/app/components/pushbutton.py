#FILE FOR CUSTOM BUTTON WIDGET
#DEPENDENCIES
#Third Party Imports
#from the module(directory) PySide6, access QtWidgets folder and import QPushButton class
#allows usage of QPushButton class which creates buttons
from PySide6.QtWidgets import QPushButton

#CLASSES
#Create a Custom Push Button class but also inherits QPushButton attributes
class ModManagerPushButton(QPushButton):  
    #initiates self variable which can be used to refer to the ModManagerPushButton class, 
    #button_text which contains the text inside the button, and defaulting the widget to have no parent
    def __init__(self, button_text: str, on_click= None, parent= None):
        super().__init__(parent)
        
        #assign text inside button
        self.setText(button_text)

    
        