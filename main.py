from colorama import Fore, Style, init
init(autoreset=True)
File_name = "books.txt"

def add_book():
        while True:
            book_id=input("Enter the Book ID: ")
            if book_id.isdigit():
                break
            print(Fore.YELLOW + "Invalid Book ID! Enter number only")
        while True:    
            name=input("Enter the Book Name: ").strip()
            if name:
                break
            print(Fore.YELLOW + "Book name cannot be empty")
        author=input("Enter the Author: ")
        try:
            with open(File_name,"r") as file:
                for book in file:
                    data = book.strip().split(",")

                    if data[0]==book_id:
                        print("\nBook ID already exists!")
                        return 
        except FileNotFoundError:
            pass          

        with open(File_name,"a")as file:
            file.write(f"{book_id},{name},{author},Available\n")

        print(Fore.GREEN + "\nBook Successfully added\n")

def view_book(): 
    try:
        with open(File_name,"r") as file:
            books = file.readlines()

      
            if not books:
                print(Fore.BLUE + "\nNo Books Available")
                return
            books.sort(key=lambda book: int(book.strip().split(",")[0]))
            print(Fore.BLUE + "\nBOOK DETAILS \n")
            print("-"*20)

            for book in books:
                data = book.strip().split(",")
                print("Book ID: ",data[0])
                print("Book Name: ",data[1])
                print("Author: ",data[2])
                print("Status: ",data[3])

                print("-"*20)
    except FileNotFoundError:
        print(Fore.RED + "\nNo Book Found\n")

def  search_book():
    name=input("Enter the book name: ").lower()
    found = False

    try:
        with open(File_name,"r") as file:
            for book in file:
                data=book.strip().split(",")
                if name in data[1].lower():
                    print("Book Found")
                    print("Book ID: ",data[0])
                    print("Book Name: ",data[1])
                    print("Author: ",data[2])
                    print("Status: ",data[3])
                    found=True
            if not found:
                print(Fore.BLUE+"\nBook Not Found\n")
    except FileNotFoundError:
        print(Fore.RED + "\nFile Not Found\n")  

def issue_book():
    book_id=input("\nEnter the Book ID: ")
    try:

        with open(File_name,"r") as file:
            books=file.readlines()
        with open(File_name,"w") as file:
            found=False
            for book in books:
                data = book.strip().split(",")

                if data[0]==book_id:
                    found="True"

                    if data[3]=="Available":
                        data[3]="Issued"
                        print(Fore.GREEN + "\nBook Issued Successfully")

                    else:
                        print(Fore.BLUE + "\nBook already Issued") 

                file.write(",".join(data)+"\n")         

            if not found:
                print(Fore.BLUE + "\nBook not found")              

    except FileNotFoundError:
        print(Fore.RED + "File Not Found\n")   

def return_book():
    book_id = input("Enter the Book ID: ")
    try:
        with open(File_name,"r") as file:
            books = file.readlines()

        with open(File_name,"w") as file:
            found=False

            for book in books:
                data = book.strip().split(",")

                if data[0]==book_id:
                    found=True 

                    if data[3]=="Issued":
                        data[3]="Available"
                        print(Fore.GREEN + "\nBook Returned successfully")

                    else:
                        print(Fore.BLUE+ "\nBook already available")   

                file.write(",".join(data)+"\n")

            if not found:
                print(Fore.BLUE + "Book not Found")

    except FileNotFoundError:
        print(Fore.RED + "File not Found")

def update_book():
    book_id = input("Enter the Book ID: ")

    try:

        with open(File_name,"r") as file:
            books = file.readlines()

        with open(File_name,"w") as file:
            found=False

            for book in books:
                data = book.strip().split(",")

                if data[0]==book_id:
                    found=True

                    data[1]=input("Enter the new Book Name: ")
                    data[2]=input("Enter the new Author Name: ")
                    print(Fore.GREEN+"Book Updated Successfully")

                file.write(",".join(data)+"\n") 

            if not found:
                print(Fore.BLUE +"Book not Found") 
    except FileNotFoundError:

        print(Fore.RED + "File Not Found")  

def delete_book():
    book_id = input("Enter the Book ID: ")

    try:

        with open(File_name,"r") as file:
            books = file.readlines()

        with open(File_name,"w") as file:
            found=False

            for book in books:
                data = book.strip().split(",")

                if data[0]==book_id:
                    found=True
                    print(Fore.GREEN + "\nBook Deleted Successfully")
                    continue
                file.write(book)

            if not found:
                print(Fore.BLUE + "\nBook Not Found")

    except FileNotFoundError:
        print(Fore.RED + "File Not Found") 

def library_statistics():

    total_books = 0
    available_books = 0
    issued_books = 0

    try:

        with open(File_name, "r") as file:

            books = file.readlines()

            if not books:
                print("\nNo Books Available")
                return

            for book in books:

                data = book.strip().split(",")

                total_books += 1

                if data[3].strip() == "Available":
                    available_books += 1

                elif data[3].strip() == "Issued":
                    issued_books += 1

            print("\n----LIBRARY STATISTICS----")
            print("Total Books:", total_books)
            print("Available Books:", available_books)
            print("Issued Books:", issued_books)
            print("-------------------------")

    except FileNotFoundError:
        print("\nFile Not Found")                                  



while True:

    print("\n-----Library Management------\n")
    print("1. Add Book")
    print("2. view Book")
    print("3. Search Book")
    print("4. Issue Book ")
    print("5. Return Book")
    print("6. Update Book")
    print("7. Delete Book")
    print("8. Library statistics")
    print("9. exit\n")

    choice =int(input("Enter the Choice: "))

    if (choice == 1):
        add_book()

    elif (choice == 2):
        view_book()

    elif (choice == 3):
        search_book()

    elif (choice == 4):
        issue_book()

    elif (choice == 5):
        return_book()

    elif (choice == 6):
        update_book()

    elif (choice == 7):
        delete_book()

    elif (choice == 8):
        library_statistics()   

    elif (choice == 9):
        print("Thank You")
        break

    else:
     print("Invalid Choice")

