#FILE FOR CUSTOM TABLE WIDGET
#DEPENDENCIES
#Third Party Imports
from PySide6.QtCore import Qt
#from module(directory) PySide6, access QtWidgets folder and import QTableWidget & QHeaderView class
#allows usage of QTableWidget class which creates a table
#allows usage of QTableWidgetItem which creates a table row instance
#allows usage of QHeaderView class which allows options to resize headers in a table to fully display text
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView

#CLASSES
#create a class for the custom table widget for the mod manager app, inheriting from QTableWidget
class ModManagerTable(QTableWidget):
    #provide the table headers per column
    table_headers = ["Mod Name", "Description", "Mod Version", "Mod Loader", "Minecraft Version Compatibility", "Select"]
    
    #initialize the class with an optional parent widget
    def __init__(self, parent= None):
        super().__init__(parent)

        #Table Settings
        #set initial number of rows
        self.setRowCount(0)
        #allow word wrap so table data won't expand horizontally at very long lengths
        self.setWordWrap(True)
        #set number of columns
        self.setColumnCount(len(self.table_headers))
        #set the header titles per column from self.table_headers
        self.setHorizontalHeaderLabels(self.table_headers)

        header = self.horizontalHeader()
        header.resizeSection(0, 150)
        header.resizeSection(1, 500)
        #header.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Fixed)



    #helper method for populating the table
    def populateTable(self ,mod_list: list[dict]) -> None:
            #clean the table rows before populating it again
            self.setRowCount(0)
            
            for each_mod in mod_list:
                #track the current number of rows that are present in the table
                row = self.rowCount()
                #insert a row in the table
                self.insertRow(row)
            
                get_info = [each_mod.get("Mod Name", "-"), 
                            each_mod.get("Mod Description", "-"), 
                            each_mod.get("Mod Version","-"),
                            each_mod.get("Mod Loader", "-"), 
                            each_mod.get("Version Compatibility", "Not Yet Verified"),
                            each_mod.get("Select Slot", "-")
                ]
            
                for column_num, column_data in enumerate(get_info):
                    data = QTableWidgetItem(column_data)
                    if column_num in (3, 4, 5):
                        data.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    self.setItem(row, column_num, data)
                    
            #adjust the cell height according to cell contents
            self.resizeRowsToContents()

            







    

