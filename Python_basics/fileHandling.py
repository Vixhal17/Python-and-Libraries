""" File Handling
r = read - file must exist , 
w = write - create file or overwrite
a = append - adds to end of file
x = create - create a new file,fails if it exists
"""

# p = open(r'C:\Users\Vishal\Downloads\sample.txt')

# print(p.read())

# r = open("super.txt",'a')
# r.write("Hello this is Vishal and i am writing inside superr")
# r.write("Now i am appending externally")
# r.close()

""" file handling project """
from pathlib import Path
import os

def readFileAndFolder():
  path = Path('')
  items = list(path.rglob('*'))
  for i,items in enumerate(items):
    print(f"{i+1} : {items}")


def createFile():
  try:
    readFileAndFolder()
    name = input("Please tell your file name :- ")
    p = Path(name)
    if not p.exists() and p.is_file():
      with open(p, "w") as fs:
        data = input("What you want to write :- ")
        fs.write(data)
  
      print(f"FILE CREATED SUCCESSFULLY")
    else:
      print("this file already exist")
  except Exception as e:
    print("An error occured")


def readFile():
  try:
    readFileAndFolder()
    name = input("Which file you want to read :- ")
    p = Path(name)
    if  p.exists() and p.is_file():
      with open(p,'r') as fs:
        data = fs.read()
        print(data)
      print("Readed successfully")
    else:
      print("File not exist")
  
  except Exception as e:
    print(f"An error occurred as {e}")


def updateFile():
  try:
    readFileAndFolder()
    name = input("Enter the file name :- ")
    p = Path(name)
    if p.exist() and p.is_file():
      print("press 1 for changing the name of your file :- ")
      print("press 2 for overwriting the name of your file :- ")
      print("press 3 for appending the name of your file :- ")

      res = int(input("Tell your response :- "))

      if res == 1:
        name2 = input("tell your file name :- ")
        p2 = Path(name2)
        p.rename(p2)

      if res == 2:
        with open(p,'w') as fs:
          data = input("What you want to write :- ")
          fs.write(data)

      if res == 3:
        with open(p,'w') as fs:
          data = input("What you want to append :- ")
          fs.write( " " + data)
  except Exception as e:
    print("Error Occured")

def deleteFile():
  try:
    readFileAndFolder()
    name = input("which file you want to delete :- ")
    p = Path(name)
    if p.exists() and p.is_file():
      os.remove(p)
      print("File deleted ")
    else:
      print("No file exists")
  except Exception as err:
    print("Error")







print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

check = int(input("Tell what to do: "))

if check == 1:
  createFile()

if check == 2:
  readFile()

if check == 3:
  updateFile()

if check == 4:
  deleteFile()