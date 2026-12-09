#FILE FOR SLOTS (FUNCTIONS) FOR THE INTERACTIVE WIDGETS IN THE MOD MANAGER APP
#DEPENDENCIES
#Standard Library Imports
#from module(directory) PySide6, access module(directory) QtWidgets and import QFileDialog class
#allows usage of QFileDialog which is a dialog window for selecting files and folders
from PySide6.QtWidgets import QFileDialog

#from module(directory) pathlib, import Path class 
#to allow usage of functions related to folder/file directory paths
from pathlib import Path

#Local Imports
#from module(directory) components, access module(directory) groupbox and import ModManagerGroupBox class
#allows usage of custom groupbox class for the mod manager application
from components.groupbox import ModManagerGroupBox

#from the current directory of this file, access the file "folder_access" and import the accessFolder function
#allows usage of accessFolder function
from . folder_access import accessFolder

#from the current directory of this file, access the file "mod_info" and import the modInfo function
#allows usage of modInfo function
from . mod_info import modInfo

#from the current directory of this file, access the file "version_compatibility" and import the versionCompatible function
#allows usage of versionCompatible function
from . version_compatibility import versionCompatible

#CLASSES
#create a class for the slots (functions) of the interactive widgets in the mod manager app
class ModManagerSlots:
    #initialize the class with the groupbox widgets from the left and right panels
    def __init__(self, group_a_left: ModManagerGroupBox, group_b_left: ModManagerGroupBox, group_a_right: ModManagerGroupBox):
        #store the groupbox widgets as instance variables for later use
        self.group_a_left = group_a_left
        self.group_b_left = group_b_left
        self.group_a_right = group_a_right

        #connect the signals (button clicks, text changes, etc.) to their respective slots (functions)
        self.connectSignals()

    #method to connect all the signals (button clicks, text changes, etc.) to their respective slots (functions)
    def connectSignals(self):
        self.group_a_left.browse_button.clicked.connect(self.browseFolder)
        self.group_a_left.refresh_button.clicked.connect(self.refreshList)
        self.group_a_left.version_verify_button.clicked.connect(self.verifyCompatibility)
        self.group_a_left.mod_loader_combobox.currentTextChanged.connect(self.updateModLoader)

    #Group A (Left) methods
    #Group A1
    #Slot for BROWSE button, Signal: clicked
    #browse for a mods folder and display the path in the line edit
    def browseFolder(self):
        #open a file dialog to select a folder and store it in the instance variable folder_path (str)
        self.folder_path = QFileDialog.getExistingDirectory(parent= self.group_a_left, 
                                                       caption= "Select Folder", 
                                                       dir= "", 
                                                       options= QFileDialog.Option.ShowDirsOnly)

        #verify if a folder was selected and update the line edit with the folder path
        if self.folder_path:
            #update the line edit with the folder path
            self.group_a_left.folder_path_display.setText(self.folder_path)
            #get list of mods and update the mod count in the right panel
            self.getModList()

    #Slot for REFRESH LIST button, Signal: clicked
    #refresh the list of mods to the updated count
    def refreshList(self):
        #verify if a folder was selected
        if self.folder_path:
            #get list of mods and update the mod count in the right panel
            self.getModList()

    #helper method to get the list of mods and update the mod count in the right panel
    def getModList(self):
        #get all file path of mods, store it in a list called mod_list
        self.mod_list = accessFolder(Path(self.folder_path))
        #get total number of mods
        self.mod_total_count = len(self.mod_list)
        #update mod count in the right panel with total number 
        #while resetting compatible and incompatible counts to 0 since compatibility has not been verified yet
        self.updateModCount(self.mod_total_count, compatible_num= 0, incompatible_num= 0)

    #Group A2
    #Slot for VERIFY MOD COMPATIBILITY button, Signal: clicked
    #verify if the mods are compatible with the specified Minecraft version
    def verifyCompatibility(self):
        #get the specified Minecraft version from the line edit in the left panel
        mc_version = self.group_a_left.mc_version_input.text()
        #verify if a Minecraft version was specified
        if mc_version:
            #get the compatible minecraft version for each mod, store it in a list called version_list
            compatible_mc_version_list = modInfo(self.mod_list)
            #get the compatibility result for each mod and store it in a list called verification_result_list
            verification_result_list = versionCompatible(compatible_mc_version_list, mc_version)

            #count the number of compatible and incompatible mods
            compatible_count = verification_result_list.count(True)
            incompatible_count = verification_result_list.count(False)

        #Update the mod count in the right panel together with the compatible and incompatible counts
        self.updateModCount(self.mod_total_count, compatible_count, incompatible_count)

    #Group A3
    #Slot for UPDATE MOD LOADER button, Signal: currentTextChanged
    def updateModLoader(self):
        self.mod_loader_selected = self.group_a_left.mod_loader_combobox.currentText()


    #Group A (Right) methods
    #Group AR1
    #helper method to update the mod count in the right panel (MOD INVENTORY)
    def updateModCount(
        self, 
        total_num: int,                                 #total number of mods
        compatible_num: int|None= None,                 #number of compatible mods
        incompatible_num: int|None= None,               #number of incompatible mods
        mod_loader_incompatible_num: int|None= None     #number of mods incompatible with selected mod loader
        ):

        #update the Total Mods label in the right panel with the total number of mods
        self.group_a_right.AR1_Total_Mods_label.setText(f"Total Mods: {total_num}")
        #verify if the parameters compatible_num and incompatible_num are not None 
        #before updating the Compatible and Incompatible labels in the right panel
        if compatible_num is not None and incompatible_num is not None:
            #update the Compatible label with respective counts
            self.group_a_right.AR1_Compatible_label.setText(f"Compatible: {compatible_num}")
            #update the Incompatible label with respective counts
            self.group_a_right.AR1_Incompatible_label.setText(f"Incompatible: {incompatible_num}")
        #verify if the parameter mod_loader_incompatible_num is not None
        #before updating the Mod Loader Incompatible label in the right panel
        if mod_loader_incompatible_num is not None:
            #update the Mod Loader Incompatible label with respective counts
            self.group_a_right.AR1_Mod_Loader_Incompatible_label.setText(f"Mod Loader Incompatible: {mod_loader_incompatible_num}")
