#FILE FOR CUSTOM GROUPBOX WIDGETS
#DEPENDENCIES
#Third Party Imports
#from the module(directory) PySide6, access QtWidgets folder and import the ff:
#QGroupBox class which is a container widget that can hold other widgets and provide a title and border
#QHBoxLayout class which is a layout manager that arranges child widgets in a horizontal row
#QVBoxLayout class which is a layout manager that arranges child widgets in a vertical column
#QLineEdit class which is a widget that allows the user to enter and edit a single line of text
from PySide6.QtWidgets import QGroupBox, QHBoxLayout, QVBoxLayout, QLineEdit

#Local Imports
#from the directory of the current file, acccess the file "pushbutton" and import the ModManagerPushButton class
#allows usage of custom push button widget for the mod manager application
from . pushbutton import ModManagerPushButton

#from the directory of the current file, access the file "labels" and import the ModManagerLabel class
#allows usage of custom label widget for the mod manager application
from . labels import ModManagerLabel

#from the directory of the current file, access the file "combobox" and import the ModManagerComboBox class
#allows usage of custom combobox widget for the mod manager application
from . combobox import ModManagerComboBox

#from the directory of the current file, access the file "custom_table" and import the ModManagerTable class
#allows usage of the custom table widget for the mod manager application
from . custom_table import ModManagerTable

#CLASSES
#create a class for the custom groupbox widget for the mod manager app, inheriting from QGroupBox
class ModManagerGroupBox(QGroupBox):
    #initialize the class with an optional parent widget
    def __init__(self, parent= None):
        super().__init__(parent)

    #Group A (Left Panel): TARGET CONFIGURATION GroupBox
    #method to create the left panel, group A groupbox widget
    def groupALeft(self) -> "ModManagerGroupBox":
        #set the left panel groupbox(Group A) title
        self.setTitle("TARGET CONFIGURATION")

        #Group A Main Layout
        group_A_layout = QVBoxLayout()

        #Group A1 (MODS FOLDER Label, Folder Path Line Edit, BROWSE & REFRESH LIST Button)
        #rows & columns
        group_A1_row = QHBoxLayout()
        group_A1_column = QVBoxLayout()
        group_A1_column.setSpacing(8)

        #Widgets
        #initialize the label(Title) for the folder path display line edit widget
        A1_label = ModManagerLabel("MODS FOLDER", parent= self)

        #initialize the line edit widget to display the selected folder path
        self.folder_path_display = QLineEdit(parent= self)
        #set the line edit to read-only so the user cannot edit the text directly
        self.folder_path_display.setReadOnly(True)
        #set the placeholder text for the line edit widget to prompt the user to select a folder
        self.folder_path_display.setPlaceholderText("Select a folder to display its path")

        #initialize the BROWSE button to allow the user to select a folder
        self.browse_button = ModManagerPushButton(button_text= "BROWSE", parent= self)
        #initialize the REFRESH LIST button to allow the user to refresh the list of mods in the selected folder
        self.refresh_button = ModManagerPushButton(button_text= "REFRESH LIST", parent= self)
        
        #A1 arrangement
        #organize BROWSE and REFRESH buttons in a row, placing them next to each other
        group_A1_row.addWidget(self.browse_button)
        group_A1_row.addWidget(self.refresh_button)

        #organize the label, line edit, and button row in a column, placing them on top of each other
        group_A1_column.addWidget(A1_label)
        group_A1_column.addWidget(self.folder_path_display)
        group_A1_column.addLayout(group_A1_row)

        #Group A2 (MINECRAFT VERSION Label & Version Input Line Edit)
        #rows & columns
        group_A2_column = QVBoxLayout()
        group_A2_column.setSpacing(8)

        #Widgets
        #initialize the label(Title) for the Minecraft version input line edit widget
        A2_label = ModManagerLabel("MINECRAFT VERSION", parent= self)

        #initialize the line edit widget to allow the user to input the Minecraft version to be run
        self.mc_version_input = QLineEdit(parent= self)
        #set the placeholder text for the line edit widget to prompt the user to enter the Minecraft version
        self.mc_version_input.setPlaceholderText("Enter Minecraft version to be run")

        #initialize the VERIFY MOD COMPATIBILITY button to allow the user 
        #to verify the compatibility of mods in the selected folder
        self.version_verify_button = ModManagerPushButton("VERIFY MOD COMPATIBILITY", parent= self)

        #A2 arrangement
        #organize the label, line edit, and button in a column, placing them on top of each other
        group_A2_column.addWidget(A2_label)
        group_A2_column.addWidget(self.mc_version_input)
        group_A2_column.addWidget(self.version_verify_button)

        #Group A3 (MOD LOADER Label & Combo Box)
        #rows & columns
        group_A3_column = QVBoxLayout()
        group_A3_column.setSpacing(8)

        #Widgets
        #initialize the label(Title) for the mod loader selection combobox widget
        A3_label = ModManagerLabel("MOD LOADER", parent= self)

        #initialize the combobox widget to allow the user to select the mod loader type (Fabric or Forge)
        self.mod_loader_combobox = ModManagerComboBox(parent= self)
        #add the options "Fabric" and "Forge" to the mod loader combobox for the user to select from
        self.mod_loader_combobox.addItems(["Fabric", "Forge"])

        #A3 arrangement
        #organize the label and combobox in a column, placing them on top of each other
        group_A3_column.addWidget(A3_label)
        group_A3_column.addWidget(self.mod_loader_combobox)

        #Group A layout arrangement
        #organize the three sub-groups (A1, A2, A3) in a column, placing them on top of each other
        group_A_layout.addLayout(group_A1_column)
        group_A_layout.addLayout(group_A2_column)
        group_A_layout.addLayout(group_A3_column)

        #set main group A layout (which also contains all sub group's layouts)
        self.setLayout(group_A_layout)

        #return the group A left panel groupbox widget instance to be used in the main window
        return self



    #Group B (Left Panel): FILTER & CLEANUP GroupBox
    #method to create the left panel, group B groupbox widget
    def groupBLeft(self) -> "ModManagerGroupBox":
        #set the left panel groupbox(Group B) title
        self.setTitle("FILTER && CLEANUP")

        #Group B Main Layout
        group_B_layout = QVBoxLayout()

        #Group B1 (SHOW BY STATUS Label & Combo Box)
        #rows & columns
        group_B1_column = QVBoxLayout()

        #Widgets
        #initialize the label(Title) for the mod status filter combobox widget
        B1_label = ModManagerLabel("SHOW BY STATUS", parent= self)

        #initialize the combobox widget to allow the user to filter the displayed mods by their compatibility status
        self.status_combobox = ModManagerComboBox(parent= self)
        #add the options "All", "Compatible", "Incompatible", and "Mod Loader Incompatible" 
        #to the status combobox for the user to select from
        self.status_combobox.addItems(["All", "Compatible", "Incompatible", "Mod Loader Incompatible"])

        #B1 arrangement
        #organize the label and combobox in a column, placing them on top of each other
        group_B1_column.addWidget(B1_label)
        group_B1_column.addWidget(self.status_combobox)

        #Group B2 (MOVE INCOMPATIBLE MODS & CHECK ONLINE Buttons)
        #rows & columns
        group_B2_column = QVBoxLayout()

        #Widgets
        #initialize the MOVE INCOMPATIBLE MODS button to allow the user to move incompatible mods to a separate folder
        self.move_button = ModManagerPushButton("MOVE INCOMPATIBLE MODS", parent= self)

        #initialize the CHECK ONLINE button to allow the user to check for updates or information about the mods online
        self.online_button = ModManagerPushButton("CHECK ONLINE", parent= self)

        #arrangement
        #organize the MOVE INCOMPATIBLE MODS and CHECK ONLINE buttons in a column, placing them on top of each other
        group_B2_column.addWidget(self.move_button)
        group_B2_column.addWidget(self.online_button)

        #Group B layout arrangement
        #organize the two sub-groups (B1, B2) in a column, placing them on top of each other
        group_B_layout.addLayout(group_B1_column)
        group_B_layout.addLayout(group_B2_column)

        #set main group B layout
        self.setLayout(group_B_layout)

        #return the group B left panel groupbox widget instance to be used in the main window
        return self

    #Group A (Right Panel): MOD INVENTORY GroupBox
    #method to create the right panel, group A groupbox widget
    def groupARight(self) -> "ModManagerGroupBox":
        #set the right panel groupbox(Group A) title
        self.setTitle("MOD INVENTORY")

        #Group AR Main Layout
        group_AR_layout = QVBoxLayout()

        #Group AR1 (Mod Count Indicator Labels)
        #rows & columns
        group_AR1_row = QHBoxLayout()

        #Widgets
        #initialize the label to display the total number of mods in the selected folder
        self.AR1_Total_Mods_label = ModManagerLabel("Total Mods: 0", parent= self)
        self.AR1_Compatible_label = ModManagerLabel("Compatible: 0", parent= self)
        self.AR1_Incompatible_label = ModManagerLabel("Incompatible: 0", parent= self)
        self.AR1_Mod_Loader_Incompatible_label = ModManagerLabel("Mod Loader Incompatible: 0", parent= self)

        #AR1 arrangement
        #organize the four labels in a row, placing them next to each other
        group_AR1_row.addWidget(self.AR1_Total_Mods_label)
        group_AR1_row.addWidget(self.AR1_Compatible_label)
        group_AR1_row.addWidget(self.AR1_Incompatible_label)
        group_AR1_row.addWidget(self.AR1_Mod_Loader_Incompatible_label)

        #Group AR2 (Mod Inventory Display Table)
        #Widgets
        #create the custom table widget
        self.AR2_display_table = ModManagerTable(parent= self)

        #Group AR layout arrangement
        group_AR_layout.addLayout(group_AR1_row)
        group_AR_layout.addWidget(self.AR2_display_table)

        #set main group AR layout
        self.setLayout(group_AR_layout)

        #return the Group AR right panel groupbox widget instance to be used in the main window
        return self
