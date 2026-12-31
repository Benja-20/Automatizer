"""This module is just a brief description of the Package 'Micro_Apps'
It will contain all the packages that allow to:

* Capture the data.
* Set it into the format so it could be used by the others packages
* Verify that those data are right, and exist into the Data Base.
* Insert the data into the Excel template
* Update the Onfleet platform tasks with the data into the worker's account.
* Send instructions in WhatsApp to the drivers, and the company's groups.


The structure will be:

Program (Code-V9)
    |-Documents: For the Word docx where the documentation (or a basic version of it)
    |    will exist.
    |
    |-main.py: The backbone of this program, this srcipt will init the app,
    |
    |-Micro_Apps: This package will contain subpackages that will conect and handle the 
    |    functions that the program does, catch information, verify it into the database, 
    |    insert it into the template, create tasks, send messages to the workers,
    |    and any other future function.
    |    The subpackages will be:
    |        |-BBDD: Here all tha scripts that has to deal with the database 
    |        |  (in this version will bE MySQL), will be contained
    |        |- Excel: Here the scripst that handle the insertion of all the data into
    |        |    the templates for the documents will be manage.
    |        |- Onfleet: This Micro App will handle the assignents for the Onfleet platform.
    |        |- WhatsApp: This Micro App will send the message to the selected worker.   
    |
    |-Services: Services will be 

"""
