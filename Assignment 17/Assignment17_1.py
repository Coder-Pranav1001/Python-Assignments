"""
    Description :- Write on python program which call all the functions from Arithmetic module by accepting the parameters from user
	Author :- Pranav R Sonawane 
"""
import Arithmetic

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ret = Arithmetic.Add(Value1 , Value2)
    print("Addition of "+str(Value1)+" And "+str(Value2)+" is : ",Ret)

    Ret = Arithmetic.Sub(Value1 , Value2)
    print("Subtraction of "+str(Value1)+" And "+str(Value2)+" is : ",Ret)

    Ret = Arithmetic.Mult(Value1 , Value2)
    print("Multiplication of "+str(Value1)+" And "+str(Value2)+" is : ",Ret)

    Ret = Arithmetic.Div(Value1 , Value2)
    print("Division of "+str(Value1)+" And "+str(Value2)+" is : ",Ret)

if __name__ == "__main__":
    main()