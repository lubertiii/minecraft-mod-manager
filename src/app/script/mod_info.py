#FILE FOR EXTRACTING MOD INFO FROM .JAR FILES
#DEPENDENCIES
#Standard Library Imports
#allows usage of zipfile to open zip files and read its data
import zipfile

#allows manipulation of json files
import json

#from module(directory) pathlib, import Path class 
#to allow usage of functions related to folder/file directory paths
from pathlib import Path

#FUNCTIONS
#method to extract mod info from .jar files and return a list containing the compatible minecraft versions for each mod
def modInfo(mod_list: list[Path]) -> list[dict]:
    #intialize list for compilation of mod info
    mod_info_list: list[dict] = []
    #iterate through each mod file path
    for each_mod in mod_list:
        #read each mod .jar file
        with zipfile.ZipFile(each_mod, "r") as jar_metadata:
            #initialize files as a set to ensure all files in the zip are unique
            files = set(jar_metadata.namelist())

            #Mod Loader: Fabric
            #check if fabric.mod.json is in the mod zip file (also verifies if mod loader is fabric)
            if "fabric.mod.json" in files:
                #read info on fabric.mod.json metadata and store it in "info" variable
                info = json.loads(jar_metadata.read("fabric.mod.json").decode("utf-8"), strict=False)

                #get mod name from info, if none, return Unidentified
                mod_name = str(info.get("name", "Unidentified"))
                #get mod description from info, if none, return None
                mod_description = str(info.get("description", "None"))
                #get mod version from info, if none, return Unknown
                mod_version = str(info.get("version", "Unknown"))
                #get the compatible minecraft version for each mod on the list. if no value was found, return *
                raw_minecraft_version = info.get("depends", {}).get("minecraft", "*")
                #check if raw_minecraft_version output is a string, if not, convert to string
                string_minecraft_version = convert(raw_minecraft_version)

                #create a dictionary to organize mod information
                mod_dictionary = {"Mod Name": mod_name, 
                                  "Mod Description": mod_description,  
                                  "Mod Version": mod_version,
                                  "Mod Loader": "Fabric", 
                                  "Minecraft Version": string_minecraft_version}
                #add the the dictionary for each mod in a list
                mod_info_list.append(mod_dictionary)

            #Mod Loader: Forge
            #check if META-INF/mods.toml is in the mod zip file (also verifies if mod loader is forge)
            if "META-INF/mods.toml" in files:
                pass
    
    return mod_info_list

#helper method to convert the raw minecraft version output from a list into a string data type
def convert(raw_minecraft_version: str|list) -> str:
    #check if the version value is in string data type or list, if it is a list, convert the list into a string 
    if isinstance(raw_minecraft_version, list):
        #if the value is a list, convert it into a string by joining the elements inside the list
        return ",".join(raw_minecraft_version)    
    #if the value is a string, just return the value without changing it
    return raw_minecraft_version