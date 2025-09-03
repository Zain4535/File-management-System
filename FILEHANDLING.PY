import os

def create_file(filename):
    try:
        with open(filename,'x') as f:
            print(f"Filename {filename}: Created successfully")
    except FileExistsError:
        print(f'filename {filename} already exists')

    except Exception as E:
        print('an error occurred')


def view_files():
    files = os.listdir()
    if not files:
        print("No files found")
    else:
        print("Files in directory")
        for file in files:
            print(file)


def delete_file(filename):
    try:
        os.remove(filename)
        print('file has been successfully deleted')
    except FileNotFoundError:
        print("file not found")
    except Exception as e:
        print("an error occurred")

def readfile(filename):
    try:
        with open(filename, "r") as f:
            content = f.read() 
            print(f"Content of filename {filename} : {content}")
    except FileNotFoundError:
        print("No file found")
    except Exception as e:
        print("an error occurred")

def editfile(filename):
    try:
        with open(filename, "a") as f:
            content = input("Enter data you want to add: ")
            f.write(content + "\n" )
            print(f"Content added to filename {filename} : {content}")
    except FileNotFoundError:
        print("No file found")
    except Exception as e:
        print("an error occurred")

def main():
    while True:
        print("FILE MANAGEMENT SYSTEM")
        print("1. Create file")
        print("2. readfile")
        print("3. Edit file")
        print("4. Delete file")
        print("5. view file")
        print("6. Exit")

        choice = input("Enter your choice = ")
        if choice == '1':
            name = input("Enter the name of the file to create= ")
            create_file(name)
        elif choice == '2':
            name = input("Enter the name of the file you want to read= ")
            readfile(name)
        elif choice == '5':
            view_files()

        elif choice == '4':
            name = input("Enter the name of the file to delete= ")
            delete_file(name)
        elif choice == '3':
            name = input("Enter the name of the file to edit = ")
            editfile(name)
        else:
            print("You exited")
            break
main()
