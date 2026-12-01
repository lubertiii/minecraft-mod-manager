#File for Push Button Widget
#Dependencies
from PySide6.QtWidgets import QPushButton

#Classes
#Create a Custom Push Button using class but also inherits QPushButton attributes
class ModManagerPushButton(QPushButton):  
    #initiates self variable which can be used to refer to the ModManagerPushButton class, 
    #button_text which contains the text inside the button, and defaulting the widget to have no parent
    def __init__(self, button_text: str, on_click= None, parent= None):
        #calls the QPushButton class to allow CustomMainWindow to inherit all of its attributes
        #and assign it as the parent of ModManagerPushbutton
        super().__init__(parent)
        
        #Assign text inside button
        self.setText(button_text)

    
        