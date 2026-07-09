import numpy as np

class Analyzer:
    pass

class Analyzer:

    def __init__(self):
        self.arr = None
        print("Analyzer Started")

    def __del__(self):
        print("Analyzer Closed")

class Analyzer:

    def __init__(self):
        self.arr = None
        print("Analyzer Started")

    def create_array(self):
        n = int(input("Enter number of elements: "))
        data = []

        for i in range(n):
            data.append(int(input(f"Enter element {i+1}: ")))

        self.arr = np.array(data)
        print("Array:", self.arr)

    def __del__(self):
        print("Analyzer Closed")

    def mathematical_operations(self):
        print("Original Array:", self.arr)
        print("Addition (+10):", self.arr + 10)
        print("Subtraction (-5):", self.arr - 5)
        print("Multiplication (*2):", self.arr * 2)
        print("Division (/2):", self.arr / 2)

    def combine_arrays(self):
        n = int(input("Enter size of second array: "))
        data = []

        for i in range(n):
            data.append(int(input(f"Enter element {i+1}: ")))

        arr2 = np.array(data)

        print("Second Array:", arr2)

        combined = np.concatenate((self.arr, arr2))
        print("Combined Array:", combined)

    def search_element(self):
        value = int(input("Enter element to search: "))

        if value in self.arr:
            index = np.where(self.arr == value)[0]
            print("Found at index:", index)
        else:
            print("Element not found")

    def sort_array(self):
        print("Ascending:", np.sort(self.arr))
        print("Descending:", np.sort(self.arr)[::-1])

    def filter_array(self):
        value = int(input("Show elements greater than: "))
        print(self.arr[self.arr > value])

    def aggregation(self):
        print("Sum:", np.sum(self.arr))
        print("Product:", np.prod(self.arr))
        print("Minimum:", np.min(self.arr))
        print("Maximum:", np.max(self.arr))

    def statistics(self):
        print("Mean:", np.mean(self.arr))
        print("Median:", np.median(self.arr))
        print("Standard Deviation:", np.std(self.arr))
        print("Variance:", np.var(self.arr))

obj = Analyzer()

while True:

    print("\n===== Analyzer Menu =====")
    print("1. Create Array")
    print("2. Mathematical Operations")
    print("3. Combine Arrays")
    print("4. Search Element")
    print("5. Sort Array")
    print("6. Filter Array")
    print("7. Aggregation Functions")
    print("8. Statistical Functions")
    print("9. Exit")
    
    choice = int(input("Enter Choice: "))

    if choice == 1:
        obj.create_array()

    elif choice == 2:
        obj.mathematical_operations()

    elif choice == 3:
        obj.combine_arrays()

    elif choice == 4:
        obj.search_element()

    elif choice == 5:
        obj.sort_array()

    elif choice == 6:
        obj.filter_array()

    elif choice == 7:
        obj.aggregation()

    elif choice == 8:
        obj.statistics()

    elif choice == 9:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
        
