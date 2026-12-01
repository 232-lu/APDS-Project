import tables


def main():
    while True:
        print("Menu principal--")
        print("Tables--1")
        print("Graphs--2")
        print("Trees--3")
        print("Exit--4")

        option = input("Choice: ")

        if option == "1":
            tables.main()
        elif option == "2":
            pass  # Graphs
        elif option == "3":
            pass  # Trees
        elif option == "4":
            print("Adiós!")
            break
        else:
            print("Invalid ")


main()
