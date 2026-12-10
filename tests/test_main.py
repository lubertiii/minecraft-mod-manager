#test file for "main"
#DEPENDENCIES
#standar library import
from pathlib import Path
import os

#local imports
import test_folder_access
import test_mod_info
import test_version_compatibility




#VARIABLES
username = os.getlogin()  #gets the username of the current user
folder_path = Path(fr"C:\Users\{username}\AppData\Roaming\.minecraft\mods")

if __name__ == "__main__":
    #Data Related
        #minecraft version to be run
        minecraft_version = "26.3"
        #get all mods and its file path, store it in a list called mod_list
        mod_list = test_folder_access.accessFolder(folder_path)
        #get the minecraft version it is compatible with, store it in a list called version_list
        mod_info_list = test_mod_info.modInfo(mod_list)
        #compile all evaluated compatibility of mods in a list called compatible_list
        updated_mod_info_list = test_version_compatibility.versionCompatible(mod_info_list, minecraft_version)
        i = 0
        for each_mod in updated_mod_info_list:    
            #mod_name = re.search(r"\\([^\\]+)\.jar$", str(mod_list[i]))
            #print(f"{mod_name.group(1)}: {compatible}")
            #print(mod_info_list[i])
            print(f"Compatible?: {each_mod.get('Version Compatibility')}")
            i += 1