data = [["mohamed", "01102505102", "m@gmail.com"], ["ahmed", "01542505102", "b@gmail.com"]]
def add_contacts():
    name  = input("Name:" )
    phone = input("Phone: ")
    email = input("Email: ")

    data.append([name.lower(), phone, email.lower()])

def view_contacts():
    x = 1
    for i, contact in enumerate(data):
        print(f"{i+1}. {contact[0]} - {contact[1]} - {contact[2]}")

def search():
    key = input("Enter search key: ")
    #print(key)
    for i, contact in enumerate(data):
        #print(i)
        if (key.lower() in contact):
            print(f"{i+1}. {contact[0]} - {contact[1]} - {contact[2]}")



def delete_contact():
    d = input("Do you want to delete by index of name: ")
    if (d == "name"):
        name = input("Enter Name: ")
        for contact in data:
            if name.lower() == contact[0]:
                data.remove(contact)
    elif(d == "index" ):
        index = int(input("Enter index: "))
        data.remove(data[index-1])
    else:
        print("Invalid input.")
while True:
    print("Choose operation: ")
    operation = input("Add\nRemove\nsearch \nview\n")
    operation = operation.strip(" ")
    if (operation == "add"):
        add_contacts()
    elif (operation == "view"):
        view_contacts()
    elif(operation == "search"):
        search()
    elif (operation == "remove"):
        delete_contact()
    elif operation == "exit":
        break
    else:
        print("Invalid input")
