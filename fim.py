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
    x = []
    for index, file in enumerate(file_list):
        md5 = hashlib.md5()
        with open(join(dir_path, file), "rb") as f:
            while True:
                data = f.read(BUF_SIZE)
                if not data:
                    break
                md5.update(data)
        x.append(md5.hexdigest())
    return x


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
    # print(new_file_list)
    file_dict = dict({})
    new_file_dict = dict({})
    
    for index, files in enumerate(file_list):
        file_dict.update({str(files): file_list_hashed[index]})
        # file_dict[files] = file_list_hashed[index]
    for index, files in enumerate(new_file_list):
        new_file_dict.update({str(files): new_file_list_hashed[index]})
        # new_file_dict[files] = new_file_list_hashed[index]
    # print ("File_dict " + str(file_dict))
    # print("new_file_dict " + str(new_file_dict) )
    del_flag = None
    for key in file_dict.keys():
        #If file name is unchanged
        if (key in new_file_dict.keys()):
            #IF FILE CONTENT IS UNCHANGED THEN REMOVE
            if new_file_dict[key] != file_dict[key]:
                #IF FILE CONTENT IS MODIFIED 
                print("MODIFIED: " + key)
            del new_file_dict[key]
        else:
            del_flag = True
            for value in new_file_dict.values():
                #IF VALUE IS IN, THEN NAME WAS MODIFIED
                if value == file_dict[key]:
                    print("MODIFIED: " + key)
                    del_flag = False
                    break
            if del_flag: print("DELETED: " + key)
    for key in new_file_dict.keys():
        if del_flag: print("ADDED: " + key)
    file_list = new_file_list
    file_list_hashed = new_file_list_hashed
    

#     element_by_symbol = bidict({'H': 'hydrogen', 'He': 'helium'})
# print(element_by_symbol['H'])              # Output: 'hydrogen'
# # Inverse lookup
# print(element_by_symbol.inverse['helium']) # Output: 'He'
# file_list, file_list_hashed = new_file_list, new_file_list_hashed

# for loop and hash
#     store in a dict
#
