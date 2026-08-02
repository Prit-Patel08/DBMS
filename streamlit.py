import streamlit as st

f = "students.txt"

st.title("Student Record Management System")

choice = st.sidebar.selectbox(
    "Select Option",
    (
        "Add Student",
        "View Records",
        "Search Record",
        "Update Record",
        "Delete Record"
    )
)

# ---------------- ADD ----------------
if choice == "Add Student":

    roll = st.text_input("Roll Number")
    name = st.text_input("Name")
    age = st.text_input("Age")
    dep = st.text_input("Department")

    if st.button("Add"):

        dup = False

        try:
            with open(f, "r") as file:
                for line in file:
                    if line.split(",")[0] == roll:
                        dup = True
                        break
        except:
            pass

        if dup:
            st.error("Roll Number already exists")

        else:
            with open(f, "a") as file:
                file.write(f"\n{roll},{name},{dep},{age}")

            st.success("Record Added Successfully")


# ---------------- VIEW ----------------
elif choice == "View Records":

    try:
        with open(f, "r") as file:

            st.write("### Student Records")
            st.write("Roll | Name | Department | Age")
            st.write("-----------------------------------")

            for line in file:
                st.write(line.strip().replace(",", " | "))

    except:
        st.error("No Records Found")


# ---------------- SEARCH ----------------
elif choice == "Search Record":

    roll = st.text_input("Enter Roll Number")

    if st.button("Search"):

        dup = False

        try:
            with open(f, "r") as file:

                for line in file:

                    data = line.strip().split(",")

                    if data[0] == roll:

                        name = data[1]
                        dep = data[2]
                        age = data[3]

                        dup = True
                        break

        except:
            pass

        if dup:

            st.success("Record Found")
            st.write("Roll Number :", roll)
            st.write("Name :", name)
            st.write("Department :", dep)
            st.write("Age :", age)

        else:
            st.error("Record Not Found")


# ---------------- UPDATE ----------------
elif choice == "Update Record":

    roll = st.text_input("Enter Roll Number")

    if st.button("Update"):

        try:
            with open(f, "r") as file:
                lines = file.readlines()

            found = False

            with open(f, "w") as file:

                for line in lines:

                    data = line.strip().split(",")

                    if data[0] == roll:

                        found = True

                        name = st.text_input("New Name")
                        dep = st.text_input("New Department")
                        age = st.text_input("New Age")

                        if name == "":
                            name = data[1]
                        if dep == "":
                            dep = data[2]
                        if age == "":
                            age = data[3]

                        file.write(f"{roll},{name},{dep},{age}\n")

                    else:

                        file.write(line)

            if found:
                st.success("Record Updated")
            else:
                st.error("Record Not Found")

        except:
            st.error("No Records Found")


# ---------------- DELETE ----------------
elif choice == "Delete Record":

    roll = st.text_input("Enter Roll Number")

    if st.button("Delete"):

        found = False

        try:

            with open(f, "r") as file:
                lines = file.readlines()

            with open(f, "w") as file:

                for line in lines:

                    data = line.strip().split(",")

                    if data[0] == roll:
                        found = True
                    else:
                        file.write(line)

            if found:
                st.success("Record Deleted")
            else:
                st.error("Record Not Found")

        except:
            st.error("No Records Found")
