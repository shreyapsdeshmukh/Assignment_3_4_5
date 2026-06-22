#Multiplication program using user defined program 

def Multiplication(No1,No2):
    Ans = No1 * No2
    return Ans
    
def main():
    print("Enter first number : ")
    Value1 = int(input())

    print("Enter second number : ")
    Value2 = int(input())

    Ret = Multiplication(Value1,Value2)

    print("Multiplication is : ",Ret)

if __name__ == "__main__":
    main()

"""
Enter first number : 
10
Enter second number : 
11
Multiplication is :  110
"""