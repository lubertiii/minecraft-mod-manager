#File for Custom Group Box Widgets
#Dependencies
#Within the PySide6 library, go to QtWidgets folder and import the ff
from PySide6.QtWidgets import QGroupBox, QHBoxLayout, QVBoxLayout, QLineEdit
from .pushbutton import ModManagerPushButton
from .labels import ModManagerLabel
from .combobox import ModManagerComboBox

class ModManagerGroupBox(QGroupBox):
    def __init__(self, parent= None):
        super().__init__(parent)

    def groupALeft(self) -> "ModManagerGroupBox":
        self.setTitle("TARGET CONFIGURATION")

        #Group A Main Layout
        group_A_layout = QVBoxLayout()

        #Group A1
        #rows & columns
        group_A1_row = QHBoxLayout()
        group_A1_column = QVBoxLayout()
        group_A1_column.setSpacing(8)

        #Widgets
        A1_label = ModManagerLabel("MODS FOLDER", parent= self)

        self.folder_path_display = QLineEdit(parent= self)
        self.folder_path_display.setReadOnly(True)

        self.browse_button = ModManagerPushButton(button_text= "BROWSE", parent= self)
        self.refresh_button = ModManagerPushButton(button_text= "REFRESH LIST", parent= self)
        
        #A1 arrangement
        group_A1_row.addWidget(self.browse_button)
        group_A1_row.addWidget(self.refresh_button)

        group_A1_column.addWidget(A1_label)
        group_A1_column.addWidget(self.folder_path_display)
        group_A1_column.addLayout(group_A1_row)

        #Group A2
        #rows & columns
        group_A2_column = QVBoxLayout()
        group_A2_column.setSpacing(8)

        #Widgets
        A2_label = ModManagerLabel("MINECRAFT VERSION", parent= self)

        self.mc_version_input = QLineEdit(parent= self)

        self.version_verify_button = ModManagerPushButton("VERIFY MOD COMPATIBILITY", parent= self)

        #A2 arrangement
        group_A2_column.addWidget(A2_label)
        group_A2_column.addWidget(self.mc_version_input)
        group_A2_column.addWidget(self.version_verify_button)

        #Group A3
        #rows & columns
        group_A3_column = QVBoxLayout()
        group_A3_column.setSpacing(8)

        #Widgets
        A3_label = ModManagerLabel("MOD LOADER", parent= self)

        mod_loader_combobox = ModManagerComboBox(parent= self)
        mod_loader_combobox.addItems(["Fabric", "Forge"])

        #A3 arrangement
        group_A3_column.addWidget(A3_label)
        group_A3_column.addWidget(mod_loader_combobox)

        #Group A layout arrangement
        group_A_layout.addLayout(group_A1_column)
        group_A_layout.addLayout(group_A2_column)
        group_A_layout.addLayout(group_A3_column)

        #set main group A layout (which also contains all sub group's layouts)
        self.setLayout(group_A_layout)

        return self




    def groupBLeft(self) -> "ModManagerGroupBox":
        self.setTitle("FILTER && CLEANUP")
        #Group B Main Layout
        group_B_layout = QVBoxLayout()

        #Group B1
        #rows & columns
        group_B1_column = QVBoxLayout()

        #Widgets
        B1_label = ModManagerLabel("SHOW BY STATUS", parent= self)

        self.status_combobox = ModManagerComboBox(parent= self)
        self.status_combobox.addItems(["All", "Compatible", "Incompatible"])

        #B1 arrangement
        group_B1_column.addWidget(B1_label)
        group_B1_column.addWidget(self.status_combobox)

        #Group B2
        #rows & columns
        group_B2_column = QVBoxLayout()

        #Widgets
        self.move_button = ModManagerPushButton("MOVE INCOMPATIBLE MODS", parent= self)
        self.online_button = ModManagerPushButton("CHECK ONLINE", parent= self)

        #arrangement
        group_B2_column.addWidget(self.move_button)
        group_B2_column.addWidget(self.online_button)

        #Group B layout arrangement
        group_B_layout.addLayout(group_B1_column)
        group_B_layout.addLayout(group_B2_column)

        #set main group B layout
        self.setLayout(group_B_layout)

        return self

    def groupARight(self) -> "ModManagerGroupBox":
        self.setTitle("MOD INVENTORY")

        #Group AR Main Layout
        group_AR_layout = QVBoxLayout()

        #Group AR1
        #rows & columns
        group_AR1_row = QHBoxLayout()

        #Widgets
        self.AR1_Total_Mods_label = ModManagerLabel("Total Mods: 0", parent= self)
        self.AR1_Compatible_label = ModManagerLabel("Compatible: 0", parent= self)
        self.AR1_Incompatible_label = ModManagerLabel("Incompatible: 0", parent= self)

        #AR1 arrangement
        group_AR1_row.addWidget(self.AR1_Total_Mods_label)
        group_AR1_row.addWidget(self.AR1_Compatible_label)
        group_AR1_row.addWidget(self.AR1_Incompatible_label)

        #Group AR2
        #rows & columns

        #Widgets

        #AR2 arrangement

        #Group AR layout arrangement
        group_AR_layout.addLayout(group_AR1_row)

        #set main group AR layout
        self.setLayout(group_AR_layout)

        return self
