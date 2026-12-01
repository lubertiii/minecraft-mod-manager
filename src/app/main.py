#Main program
#Dependencies      
#allows usage of functions related to the operating system     
import os            
#allows usage of functions related to folder/file directory paths           
from pathlib import Path        
#allows usage of the accessFolder, modInfo, and versionCompatible function
from script import folder_access, mod_info, version_compatibility
#From PySide6, go to QtWidgets and import QApplication
from PySide6.QtWidgets import QApplication
#import the Custom Main Window for the app
from components.mainwindow import ModManagerMainWindow
#import sys for command line arguments
import sys
#import left and right panels of main window widget
from components.panelwidgets import PanelWidget
#import groupbox
from components.groupbox import ModManagerGroupBox
#import widget slots
from script.widgetslots import ModManagerSlots

#Variables
#PySide related
#instantiate the app itself and allow it to use command line arguments (sys)
app = QApplication(sys.argv)

#Widget Groups
group_A_left = ModManagerGroupBox().groupALeft()
group_B_left = ModManagerGroupBox().groupBLeft()
group_A_right = ModManagerGroupBox().groupARight()

#Panels
left_panel_widgets = PanelWidget().leftPanel(group_A= group_A_left, group_B= group_B_left)
right_panel_widgets = PanelWidget().rightPanel(group_A= group_A_right)

#create the main window containing the left and right panel widgets
main_window = ModManagerMainWindow(left_panel= left_panel_widgets, right_panel= right_panel_widgets)

#initialize the widget (buttons, line edits, combo boxes) slots class into a variable so it won't get deleted as the app is executed
widget_slots = ModManagerSlots(group_a_left= group_A_left, group_b_left= group_B_left, group_a_right= group_A_right)

#Data Related
#gets the username of the current user
username = os.getlogin()
#get the path of .minecraft/mods folder  
folder_path = Path(fr"C:\Users\{username}\AppData\Roaming\.minecraft\mods")

#Main execution block
if __name__ == "__main__":
    #PySide Related
    #display the window UI
    main_window.show()
    #allow interaction with app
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
