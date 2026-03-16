def programm():
    print("1 - add an entry, 2 - read entries, 0 - quit")

    while True:
        entrie = input("Function: ")

        if entrie == "1":
            diary_entry = input("Diary entry: ")
            with open("new_file.txt", "a") as my_file:
                my_file.write(diary_entry + "\n")
            print("Diary saved")

        elif entrie == "2":
            print("Entries:")
            with open("new_file.txt") as my_file:
                print(my_file.read(), end="")

        elif entrie == "0":
            print("Bye now!")
            break

programm()