f = "students.txt"

while True:
    print("=====Students records======")
    print("1. Add a Student Record ")
    print("2. View All Records ")
    print("3. Search a Record by Roll Number ")
    print("4. Update a Record ")
    print("5. Delete a Record ")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    #add
    if choice == 1:
        roll = input("Roll number: ")

        dup = False
        try:
            with open(f ,"r") as file:
                for line in file:
                    if line.split(",")[0] == roll:
                        dup = True
                        break
        except:
            pass

        if dup:
            print("roll no alredy exist")
        else:
            name = input("Enter name: ")
            age = input("Enter age: ")
            dep = input("Enter department: ")
            with open(f , "a") as file:
                file.write(f"\n{roll},{name},{dep},{age}")
            print("record added successfully.")
    elif choice == 2:
        try:
            with open(f , "r") as file:
                print("roll\tname\tdep\tage")
                print("-"*30)
                for line in file:
                    print(line.strip().replace("," , "\t"))
        except:
            print("no records found!")

    elif choice == 3:
        roll = input("Enter roll number : ")
        dup = False
        try:
            with open(f , "r") as file:
                
                for line in file:
                    data = line.strip().split(",")
                    if(data[0] == roll):
                        name = data[1]
                        age = data[3]
                        dep = data[2]
                        dup = True
                        break
                
        except:
            pass

        if dup:
                    print("Record found!")
                    print("Roll no. : " , roll)
                    print("Name : " , name)
                    print("Age : " , age)
                    print("Department : " , dep)
        else:
            print("record not found")
    elif choice == 4:
        roll = input("Enter roll number : ")
        found = False
        try:
            with open(f , "r") as file:
                lines = file.readlines()
            with open(f , "w") as file:
                for line in lines:
                    data = line.strip().split(",")
                    if data[0] == roll:
                        found = True
                        name = input("Enter new name : ")
                        age = input("Enter new age : ")
                        dep = input("Enter new department : ")
                        file.write(f"{roll},{name},{dep},{age}\n")
                    else:
                        file.write(line)
            if found:
                print("Record updated successfully.")
            else:
                print("Record not found.")
        except:
            print("No records found!")
    elif choice == 5:
        roll = input("Enter roll number : ")
        found = False
        try:
            with open(f , "r") as file:
                lines = file.readlines()
            with open(f , "w") as file:
                for line in lines:
                    data = line.strip().split(",")
                    if data[0] == roll:
                        found = True
                    else:
                        file.write(line)
            if found:
                print("Record deleted successfully.")
            else:
                print("Record not found.")
        except:
            print("No records found!")
    elif choice == 6:
        break
    else:
        print("Invalid choice!")
