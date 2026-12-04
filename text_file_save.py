# Created by: Veronica Schmidt
# Created on: December 4, 2026
# Simple program to handle read, append, overwrite, and clear to a notes.txt file in the same directory as this .py file

# Imports

import os

# Variable declarations

yes_options = ["y", "yes", "yep", "yeah", "yes please", "sure", "absolutely", "yeah sure", "yeah, sure", "yes, thank you", "why not"]
no_options = ["n", "no", "nope", "nah", "no thanks", "not a chance", "no way", "absolutely not", "no thank you", "no, thank you", "what? no"]
view_menu = "X"
cwd = os.getcwd()
file_path = cwd + "\\notes.txt"

# Function definitions

'''
Utility methods & functions
'''

def print_divider():
    print("--------------------")

def input_validation(value, numeric, allow_float, limited_range, lower_limit, upper_limit):
    try:
        valid = False
        valid_int = False

        if not value:
            return False # return early if value is empty
        else:
            valid = True

        value = value.strip() # remove leading/trailing whitespace

        if value.upper() == view_menu:
            return True # return early if value matches request to view menu

        if not numeric:
            return valid # return early if no further (numeric) validation needed

        try:
            try_cast = int(value)
            valid = True
            valid_int = True
        except: # dedicated try/catch for attempted cast to int
            valid = False
            valid_int = False

        if (not valid_int and allow_float): # if casting to int didn't work, try casting to float
            try:
                try_cast = float(value)
                valid = True
            except: # dedicated try/catch for attempted cast to float
                valid = False

        # valid number so far, expected to be within a certain range; check further
        if (valid and limited_range and (try_cast < lower_limit or try_cast > upper_limit)): 
            valid = False
            
        return valid
    
    except Exception as ex:
        print("Error: input_validation() failed.")
        print("Exception type: " + str(type(ex)))
        return False

'''
File methods
'''

def create_file():
    try:
        with open(file_path, "w") as fp: # w for overwrite
            fp.write("This file has purposefully been left blank.")
    except Exception as ex:
        print("Error: create_file() failed.")
        print("Exception type: " + str(type(ex)))

def read_file(user_feedback):
    try:
        with open(file_path, "r") as fp: # r for read
            file_contents = fp.read()
            if (user_feedback):
                print(file_contents)
    except:
        if (user_feedback):
            print("Error: notes.txt not found in current directory. Creating new text file.")
        create_file()

def write_file(mode):
    try:
        with open(file_path, "r") as fp: # r for read
            existing_file_contents = fp.read()
        print("Insert file contents. You can enter one line at a time or copy & paste paragraphs.")
        print("Punctuation and indents will be kept as they are entered here; utf-8 encoding.")
        print("Type END as the last line to stop; END will not be included in the file.")
        lines = []
        while True:
            line = input()
            if line == 'END':
                break
            lines.append(line)
        file_contents = "\n".join(lines) # preserve line breaks
        if (mode == "a" and len(existing_file_contents) > 0): # if appending and existing content is there, add a line break at beginning of new content
            file_contents = "\n" + file_contents
        with open(file_path, mode) as fp: # w for overwrite, a for append
            fp.write(file_contents)
        print("notes.txt saved successfully.")
    except Exception as ex:
        print("Error: write_file(" + mode + ") failed.")
        print("Exception type: " + str(type(ex)))

def clear_file(): # may want to add confirmation that user really does want to clear file
    try:
        with open(file_path, "w") as fp: # w for overwrite
            fp.write("")
        print("notes.txt cleared successfully.")
    except Exception as ex:
        print("Error: clear_file() failed.")
        print("Exception type: " + str(type(ex)))

'''
Menu methods
'''

def print_menu_options():
    print("1. Read file contents")
    print("2. Append to file contents")
    print("3. Overwrite file")
    print("4. Clear file")

def function_menu():
    try:
        keep_going = "y"
        print("Please maximize the window.")
        print_divider()
        print_menu_options()
        print_divider()
        while keep_going.lower() in yes_options:
            function_choice = 0
            while (not input_validation(function_choice, True, False, True, 1, 4)): # make sure input is an integer and within valid range
                function_choice = input("Enter the number, or enter " + view_menu + " to view the menu again: ")
            print_divider()
            function_choice = function_choice.strip().upper() # remove leading/trailing whitespace and convert to uppercase for ease of comparison
            if (function_choice == "1"):
                read_file(True)
            if (function_choice == "2"):
                write_file("a")
            elif (function_choice == "3"):
                write_file("w")
            elif (function_choice == "4"):
                clear_file()
            elif (function_choice == view_menu):
                print_menu_options()
            print_divider()
            keep_going = input("Want to choose again? (y/n) ")
    except Exception as ex:
        print("Error: function_menu() failed.")
        print("Exception type: " + str(type(ex)))

'''
Kickstart functionality
'''

read_file(False) # always check for file first to make sure there's something in the local directory to work with
function_menu()
