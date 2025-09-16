import os 
from pathlib import Path
import logging
logging.basicConfig(level=logging.INFO,format='[%(asctime)s]:%(message)s:')#current time and message
list_of_files=[
    "src/__init__.py",
    "src/helper.py",
    "src/prompt.py",
    ".env",
    "setup.py",
    "app.py",
    "store_index.py",
    "static/.gitkeep",
    "templates/chat.html"

]
for filepath in list_of_files:
    filepath=Path(filepath)#this path class configure the path according to the os if / or \ etc 
    filedir,filename=os.path.split(filepath)
    if filedir!="":
        os.makedirs(filedir,exist_ok=True)#exist ok checks if the folder is already there or not 
        logging.info(f"creating directory ; {filedir} for the file {filename}")
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath,'w') as f:
            pass
        logging.info(f"creating the file {filename}")
    else:
        logging.info(f"This file is already created ")




