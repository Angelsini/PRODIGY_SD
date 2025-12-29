def add(n):
    p=input("Enter a name:")
    q=int(input("Enter the phone number:"))
    r=input("Enter the email address:")
    n.append({"a":p,"b":q,"c":r})
    print("Contact List is added")
def view(n):
    if not n :
        print("No details found in contact list")
    else:
        for i,j in enumerate(n,start=1):
            print(f"\n {i} Name:{j['a']}")
            print(f" Phone Number:{j['b']}")
            print(f" Email address:{j['c']}")
def edit(n):
    if not n:
        print("No details found in the contact list")
    else:
        try:
            d=int(input("Enter contact details to be edited"))-1
            if d<0 and d>=len(n):
                print("The contact details to be edited is not available in the list")
            else:
                n[d]["a"]=input("Enter the new name for editing")
                n[d]["b"]=int(input("Enter the new phone number for editing"))
                n[d]["c"]=input("Enter the new email address for editing")
                print("The contact details are updated!")
        except ValueError:
            print("Invalid Input!")
def delete(n):
    if not n:
        print("No details found in the contact list")
    else:
        try:
            d=int(input("Enter contact details to be edited"))-1
            if d<0 and d>=len(n):
                print("The contact details to be edited is not available in the list")
            else:
                e=n.pop(d)
                print(f"{e["a"]} has been deleted from the contacts list")
        except ValueError:
            print("Invalid input given!")
        except IndexError:
            print("Wrong index!")
l=[]
while True:
    print("1.Add contact details\n 2.View contact details\n 3.Edit contact details\n 4.Delete contact details\n 5.Exit")
    choice=int(input("Enter your choice:"))
    if choice == 1:
        add(l)
    elif choice == 2:
        view(l)
    elif choice == 3:
        edit(l)
    elif choice == 4:
        delete(l)
    elif choice ==5:
        print("Exit!")
        break
    else:
        print("Invalid choice!")


    


            




    

           
