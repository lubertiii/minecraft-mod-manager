#File for all widget slots (functionalities)
#Dependencies
from PySide6.QtWidgets import QFileDialog
from components.groupbox import ModManagerGroupBox
from pathlib import Path
from .folder_access import accessFolder
from .mod_info import modInfo
from .version_compatibility import versionCompatible

class ModManagerSlots:
    def __init__(self, group_a_left: ModManagerGroupBox, group_b_left: ModManagerGroupBox, group_a_right: ModManagerGroupBox):
        self.group_a_left = group_a_left
        self.group_b_left = group_b_left
        self.group_a_right = group_a_right
        self.connectSignals()

    def connectSignals(self):
        self.group_a_left.browse_button.clicked.connect(self.browseFolder)
        self.group_a_left.refresh_button.clicked.connect(self.refreshList)
        self.group_a_left.version_verify_button.clicked.connect(self.verifyCompatibility)

    #Group A (Left) functions
    #Group A1
    def browseFolder(self):
        self.folder_path = QFileDialog.getExistingDirectory(parent= self.group_a_left, 
                                                       caption= "Select Folder", 
                                                       dir= "", 
                                                       options= QFileDialog.Option.ShowDirsOnly)
        
        if self.folder_path:
            self.group_a_left.folder_path_display.setText(self.folder_path)

            #get all mods and its file path, store it in a list called mod_list
            self.mod_list = accessFolder(Path(self.folder_path))
            self.mod_total_count = len(self.mod_list)
            self.updateModCount(self.mod_total_count)


    def refreshList(self):
        if self.folder_path:
            self.mod_list = accessFolder(Path(self.folder_path))
            self.mod_total_count = len(self.mod_list)
            self.updateModCount(self.mod_total_count)

    #Group A2
    def verifyCompatibility(self):
        mc_version = self.group_a_left.mc_version_input.text()
        if mc_version:
            #get the minecraft version it is compatible with, store it in a list called version_list
            compatible_mc_version_list = modInfo(self.mod_list)
            verification_result_list = versionCompatible(compatible_mc_version_list, mc_version)
            compatible_count = verification_result_list.count(True)
            incompatible_count = verification_result_list.count(False)

        #Update the mod count in the right panel
        self.updateModCount(self.mod_total_count, compatible_count, incompatible_count)

    #Group A (Right) functions
    #Group AR1
    def updateModCount(self, total_num: int, compatible_num: int|None= None, incompatible_num: int|None= None):
        self.group_a_right.AR1_Total_Mods_label.setText(f"Total Mods: {total_num}")
        if compatible_num is not None and incompatible_num is not None:
            self.group_a_right.AR1_Compatible_label.setText(f"Compatible: {compatible_num}")
            self.group_a_right.AR1_Incompatible_label.setText(f"Incompatible: {incompatible_num}")
