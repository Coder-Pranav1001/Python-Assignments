"""
    Description :- Accepts two numbers and prints addition, subtraction, multiplication and division.
	Author :- Pranav R Sonawane
"""
import Arithmatic 

def main():
    print("Enter the first number : ")
    Value1 = int(input())

    print("Enter the first number : ")
    Value2 = int(input())

    iRet = Arithmatic.Addition(Value1,Value2)
    print("Addition is : ",iRet)
    
    iRet = Arithmatic.Subtraction(Value1,Value2)
    print("Subtraction is : ",iRet)
    
    iRet = Arithmatic.Multiplication(Value1,Value2)
    print("Multiplication is : ",iRet)
    
    iRet = Arithmatic.Division(Value1,Value2)
    print("Division is : ",iRet)

if __name__ == "__main__":
    main()
    