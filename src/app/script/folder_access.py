#FILE FOR ACCESSING FOLDERS AND FILES
#DEPENDENCIES
#Standard Library Imports
#from module(directory) pathlib, import Path class 
#to allow usage of functions related to folder/file directory paths
from pathlib import Path

#FUNCTIONS
#method to access a folder and get all the .jar files in it, returning a list of file paths
def accessFolder(folder_path: Path) -> list[Path]:
    #initialize list of file paths
    mod_list = []
    #iterate through all files in the folder
    for files in folder_path.iterdir():  
        #check if the current content is a file and is a .jar file
        if files.is_file() and files.suffix == ".jar":  
            #update each file path to the list
            mod_list.append(files)
            #print the name of the file
            #print(files.name)  
    
    return mod_list

