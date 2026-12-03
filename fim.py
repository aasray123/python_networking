# Using ASYNC to make a file integrity monitor
import enum
import asyncio, sys, time, hashlib
from os import listdir
from os import path
from os.path import isfile, join
from bidict import bidict  # pyright: ignore[reportMissingImports]

"""
GET A DIRECTORY: Then hash every file
    path -> hash
Watch for a change
??Debounce random event
Either REPL with ADDED, MODIFIED, DELETED
    or put it into file
ctrl+c stop the watcher, drain the queue, flush output
"""


def hash_files(file_list, BUF_SIZE):
    for index, file in enumerate(file_list):
        md5 = hashlib.md5()
        with open(join(dir_path, file), "rb") as f:
            while True:
                data = f.read(BUF_SIZE)
                if not data:
                    break
                md5.update(data)
        file_list[index] = md5.hexdigest()
    return file_list


cl_args = sys.argv
dir_path = cl_args[1]

# Should logs be dumped into a file?
file_logs = False
log_file_path = None

# See if there is a dump file
if len(cl_args) > 2:
    if cl_args[2] != "-log":
        print("Invalid argument")
        exit(1)
    else:
        file_logs = True
        log_path = cl_args[3]

# Get all files in the directory (does not account for directories)
file_list = [f for f in listdir(dir_path) if isfile(join(dir_path, f))]
# print(file_list)

# Hash every file
BUF_SIZE = 65536
file_list_hashed = hash_files(file_list, BUF_SIZE)
# print(file_list_hashed)

while True:
    time.sleep(2)
    new_file_list = [f for f in listdir(dir_path) if isfile(join(dir_path, f))]
    new_file_list_hashed = hash_files(new_file_list, BUF_SIZE)
    print(new_file_list)
    file_dict = bidict({})
    new_file_dict = bidict({})

    for index, files in enumerate(file_list):
        file_dict[files] = file_list_hashed[index]
    for index, files in enumerate(new_file_list):
        new_file_dict[files] = new_file_list_hashed[index]
    
    test_dict_new = new_file_dict

    for key in file_dict.keys():
        #If file name is unchanged
        if (key in new_file_dict.keys()):
            #IF FILE CONTENT IS UNCHANGED THEN REMOVE
            if new_file_dict[key] == file_dict[key]:
                del new_file_dict[key]
            else:
                #IF FILE CONTENT IS MODIFIED 
                print("MODIFIED: " + key)
        else:
            for value in new_file_dict.values():
                #IF VALUE IS IN, THEN NAME WAS MODIFIED
                if value in file_dict.values():
                    print("MODIFIED: " + file_dict[key])
                else:
                    # IF FILE CONTENT ISN'T THERE THEN DELETED
                    print("DELETED: " + file_dict[key])
    
# ADDED A NEW FILE

# DONE:
    # MODIFIED CONTENT OF FILE
    # REMOVED A FILE
    # MODIFIED NAME OF FILE

#     element_by_symbol = bidict({'H': 'hydrogen', 'He': 'helium'})
# print(element_by_symbol['H'])              # Output: 'hydrogen'
# # Inverse lookup
# print(element_by_symbol.inverse['helium']) # Output: 'He'
# file_list, file_list_hashed = new_file_list, new_file_list_hashed

# for loop and hash
#     store in a dict
#
