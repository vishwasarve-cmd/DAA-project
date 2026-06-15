n = int(input("How many elements should be present in the array? "))
book = []
for i in range(n):
    p = int(input("Enter the element in the array: "))
    book.append(p)
choice = int(input("Enter the choice: "))
found = False
for i in range(len(book)):
    if choice == book[i]:
        print("The book element is found at index", i)
        found = True
        break
if not found:
    print("The book element is not found")
if len(book)==1:
    if choice==book[i]:
        print("book is found but one elemented book")
