def load_inventions(file):
    with open(file, "r") as f:
        lines = f.readlines()
    inventions = []

    for line in lines[1:]:
        data = line.strip().split(";")
        name = data[0]
        status = data[1] == "true"
        color = data[2]
        invention = [name, status, color]
        inventions.append(invention)
    return inventions

datasets = [
    "tablesXXS.paed",
    "tablesXS.paed",
    "tablesS.paed",
    "tablesM.paed",
    "tablesL.paed",
    "tablesXL.paed",
    "tablesXXL.paed"
]

class HashTable:
    def __init__(self, size):
        self.table = [[] for i in range(size)]
        self.size = size

    def hash_function(self, name):
        hash_value = 0
        for i in range(len(name)):
            hash_value += ord(name[i]) * (i + 1)
        return hash_value % self.size

    def insert(self, invention):
        name = invention[0]
        position = self.hash_function(name)
        self.table[position].append(invention)

    def search(self, name):
        position = self.hash_function(name)
        for invention in self.table[position]:
            if invention[0] == name:
                return invention
        return None

    def delete(self, name):
        position = self.hash_function(name)
        for i in range(len(self.table[position])):
            if self.table[position][i][0] == name:
                del self.table[position][i]
                return True
        return False

    def add(self, name, status, color):
        if self.search(name) is not None:
            return False

        invention = [name, status, color]
        self.insert(invention)
        return True

    def add_from_input(self):
        name = input("Enter name")
        status_input = input("Enter status T-F").upper()

        if status_input not in ["T", "F"]:
            print("no, sorry")
            return

        status = status_input == "T"
        color = input("Enter color").upper()
        valid_colors = ["GREEN", "YELLOW", "RED", "BLUE", "PINK", "ORANGE"]

        if color not in valid_colors:
            print("no, sorry")
            return
        if self.add(name, status, color):
            print("success")
        else:
            print("this already exist")

    def search_prefix(self, prefix):
        result = []
        for bucket in self.table:
            for invention in bucket:
                if invention[0].lower().startswith(prefix.lower()):
                    result.append(invention)
        return result

    def search_from_input(self):
        name = input("Enter invention")
        invention = self.search(name)

        if invention is not None:
            print("Name", invention[0])

            if invention[1] == True:
                print("Working")
            else:
                print("not working")
            print("Color", invention[2])
        else:
            print("Not Invention")

    def color_statistic(self):
        statistic = {
            "GREEN": 0,
            "YELLOW": 0,
            "RED": 0,
            "BLUE": 0,
            "PINK": 0,
            "ORANGE": 0
        }

        for bucket in self.table:
            for invention in bucket:
                if invention[1] == False:
                    color = invention[2]
                    statistic[color] += 1
        return statistic

    def mostrar_color_statistic(self):
        statistic = self.color_statistic()
        max_number = max(statistic.values())

        for color in statistic:
            number = statistic[color]
            if max_number > 0:
                bars = "-" * int(number / max_number * 30)
            else:
                bars = "-"
            print(color.ljust(10), number, bars)

    def delete_from_input(self):
        name = input("Enter invention")
        if self.delete(name):
            print("success")
        else:
            print("not exist")

    def search_prefix_from_input(self):
        prefix = input("Enter prefix")
        result = self.search_prefix(prefix)

        print("Maching", len(result))
        for invention in result:
            print(invention)


def calculate_metrics(table):
    total_stored = 0
    occupied_buckets = 0
    collisions = 0
    max_bucket_size = 0

    for bucket in table.table:
        total_stored += len(bucket)

        if len(bucket) > 0:
            occupied_buckets += 1
        if len(bucket) > 1:
            collisions += len(bucket) - 1
        if len(bucket) > max_bucket_size:
            max_bucket_size = len(bucket)

    print("Total inventions:", total_stored)
    print("Occupied buckets:", occupied_buckets)
    print("Collisions:", collisions)
    print("Maximum bucket size:", max_bucket_size)


def tables():
    print("Dataset:")

    for i in range(len(datasets)):
        print(i + 1, datasets[i])

    chice = input("Enter choice")

    while chice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Invalid")
        chice = input("Enter choice")

    chice = int(chice)
    file_path = "datasets/" + datasets[chice - 1]
    inventions = load_inventions(file_path)

    print("Total", len(inventions))
    print("First", inventions[0])

    inventory_table = HashTable(len(inventions))

    print("Table size", inventory_table.size)

    for invention in inventions:
        inventory_table.insert(invention)

    print("All inserted")

    calculate_metrics(inventory_table)

    while True:
        print("--Menú--")
        print("1. Add Invention")
        print("2. Delete Invention")
        print("3. Search Invention")
        print("4. Search by prefix")
        print("5. Colour Statistic")
        print("6. Exit")

        option = input("Enter your choice")

        if option == "1":
            inventory_table.add_from_input()
        elif option == "2":
            inventory_table.delete_from_input()
        elif option == "3":
            inventory_table.search_from_input()
        elif option == "4":
            inventory_table.search_prefix_from_input()
        elif option == "5":
            inventory_table.mostrar_color_statistic()
        elif option == "6":
            print("volver menu principal")
            break
        else:
            print("Invalid ")

def main():
    tables()