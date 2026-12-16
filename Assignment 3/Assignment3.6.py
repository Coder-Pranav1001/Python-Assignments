"""
    Description :- Display Variable's type(), id(), Size in bytes
	Author :- Pranav R Sonawane
"""
from sys import getsizeof

def main():
    print("Enter the number :")
    iValue = int(input())

    print("Enter your name :")
    sValue = input()

    print("Enter your Percentage :")
    fValue = float(input())

    print("------------------------------------------")
    print("Datatype of iValue is :",type(iValue))
    print("Memory address of iValue is :",id(iValue))
    print("Size in bytes :",getsizeof(iValue))

    print("------------------------------------------")
    print("Datatype of sValue is :", type(sValue))
    print("Memory address of sValue is :", id(sValue))
    print("Size in bytes :",getsizeof(sValue))

    print("------------------------------------------")
    print("Datatype of fValue is :", type(fValue))
    print("Memory address of fValue is :", id(fValue))
    print("Size in bytes :",getsizeof(fValue))
    print("------------------------------------------")

if __name__ == "__main__":
    main()
