#FILE FOR MAIN WINDOW WIDGET
#DEPENDENCIES
#Third Party Imports
#from the module(directory) PySide6, access QtWidgets folder and import QMainWindow & QHBoxLayout
#allows usage of QMainWindow and QHBoxLayout class
from PySide6.QtWidgets import QMainWindow, QHBoxLayout

#Local Imports
#from the directory of the current file, access "panelwidgets" file and import PanelWidget
#allows usage of PanelWidget class
from .panelwidgets import PanelWidget

#CLASSES
#Create a Custom Main Window using class but also inherits QMainWindow attributes
class ModManagerMainWindow(QMainWindow):
    #initiates self variable which can be used to refer to the ModManagerMainWindow class
    #also takes in the panel widget parameters and parent
    def __init__(self, left_panel: PanelWidget, right_panel: PanelWidget, parent= None):
        #calls the QMainWindow class to allow CustomMainWindow to inherit all of its attributes
        super().__init__(parent)
        
        #set the window title
        self.setWindowTitle("Minecraft Mod Manager")

        #Central Widget
        #instantiate a PanelWidget to allow setlayout() to function through PanelWidget 
        #set the parent of PanelWidget to ModManagerWindow (main window widget)
        central_widget = PanelWidget(parent= self)

        #Horizontal Box Layout
        #instantiate a horizontal layout to contain both the left and right panel
        horizontal_panel_container = QHBoxLayout()
        #set widget margins inside horizontal layout setContentsMargin(left, top, right, bottom)
        horizontal_panel_container.setContentsMargins(2,2,2,2)
        #set spacing between widgets inside horizontal layout
        horizontal_panel_container.setSpacing(10)

        #Left Panel
        #put left panel inside panel_container first, this will put left panel in the left side
        horizontal_panel_container.addWidget(left_panel)

        #Right Panel
        #put right panel inside panel container next, and enable stretch so it would adjust size depending on window size
        horizontal_panel_container.addWidget(right_panel, stretch= 1)

        #Finalize Layouts
        #set central_widget as the Main Window central widget
        self.setCentralWidget(central_widget)
        #set the layout of central_widget to the horizontal layout (panel_container)
        central_widget.setLayout(horizontal_panel_container)

