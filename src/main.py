import os

from src.repository import Repository
from src.service import Service
from src.ui import UI



def main():
    while True:
        file = input("Enter the file path: ")
        if os.path.isfile(file):
            r = Repository(file)
            s = Service(r)
            ui = UI(s)
            r.read_file()
            ui.run()
        else:
            print("Invalid file path. Please try again.")





if __name__ == '__main__':
    main()