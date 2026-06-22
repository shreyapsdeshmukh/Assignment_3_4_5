from sys import getsizeof

def main():
    print("Enter number : ")
    No = int(input())

    print(No)
    print(type(No))
    print(id(No))
    print(getsizeof(No))


if __name__ == "__main__":
    main()

"""
Enter number : 
12
12
<class 'int'>
140710739232216
28
"""
