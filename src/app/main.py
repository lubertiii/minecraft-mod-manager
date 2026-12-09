#MAIN PROGRAM
#DEPENDENCIES
# Standard Library Imports      
#import module 'os' for operating system related functions      
import os            

#import module(directory) sys
#allows the application to accept command line arguments when executed
import sys

#from module(directory) pathlib, import Path class 
#to allow usage of functions related to folder/file directory paths         
from pathlib import Path    

#Third Party Imports
#From module(directory) PySide6, access module(directory) QtWidgets and import QApplication class
#allows access to Pyside6 Widget QApplication which is the main class for any PySide6 application
from PySide6.QtWidgets import QApplication

#Local Imports
#from module(directory) components, access module(directory) mainwindow and import ModManagerMainWindow class
#allows usage of custom main window class for the mod manager application
from components.mainwindow import ModManagerMainWindow

#from module(directory) components, access module(directory) panelwidgets and import PanelWidget class
#allows usage of custom panel widget(left & right panels) class for the mod manager application
from components.panelwidgets import PanelWidget

#import groupbox
from components.groupbox import ModManagerGroupBox

#import widget slots
from script.widgetslots import ModManagerSlots

#from module(directory) script, import folder_access, mod_info, version_compatibility
#allows usage of accessFolder, modInfo, and versionCompatible functions
from script import folder_access, mod_info, version_compatibility


#VARIABLES
#PySide6 related
#instantiate the app itself and allow it to accept command line arguments (sys)
app = QApplication(sys.argv)

#Widget Groups
#Left Panel Group
#Group A (Target Configuration)
#get group A left panel groupbox widget from ModManagerGroupBox
group_A_left = ModManagerGroupBox().groupALeft()
#Group B (Filter & Cleanup)
#get group B left panel groupbox widget from ModManagerGroupBox
group_B_left = ModManagerGroupBox().groupBLeft()

#Right Panel Group
#Group A (Mod Inventory)
#get group A right panel groupbox widget from ModManagerGroupBox
group_A_right = ModManagerGroupBox().groupARight()

#Panels
#get the left panel widget from PanelWidget which contains the group A and group B left panel groupbox widgets
left_panel_widgets = PanelWidget().leftPanel(group_A= group_A_left, group_B= group_B_left)
#get the right panel widget from PanelWidget which contains the group A right panel groupbox widget
right_panel_widgets = PanelWidget().rightPanel(group_A= group_A_right)

#Main Window
#create the main window containing the left and right panel widgets
main_window = ModManagerMainWindow(left_panel= left_panel_widgets, right_panel= right_panel_widgets)

#Interactive Widget Slots
#initialize the widget (buttons, line edits, combo boxes) slots class into a variable so it won't get deleted as the app is executed
widget_slots = ModManagerSlots(group_a_left= group_A_left, group_b_left= group_B_left, group_a_right= group_A_right)

#Data Related
#gets the username of the current user
username = os.getlogin()
#get the path of .minecraft/mods folder  
folder_path = Path(fr"C:\Users\{username}\AppData\Roaming\.minecraft\mods")

#MAIN EXECUTION BLOCK
if __name__ == "__main__":
    #PySide6 Related
    #display the window UI
    main_window.show()
    #executes app loop to allow interaction with app
    app.exec()

    #Data Related
    #minecraft version to be run
    minecraft_version = "26.3"
    #get all mods and its file path, store it in a list called mod_list
    mod_list = folder_access.accessFolder(folder_path)
    #get the minecraft version it is compatible with, store it in a list called version_list
    version_list = mod_info.modInfo(mod_list)
    #compile all evaluated compatibility of mods in a list called compatible_list
    compatible_list = version_compatibility.versionCompatible(version_list, minecraft_version)
    i = 0
    for compatible in compatible_list:    
        #mod_name = re.search(r"\\([^\\]+)\.jar$", str(mod_list[i]))
        #print(f"{mod_name.group(1)}: {compatible}")
        print(f"Compatible?: {compatible}")
        i += 1
