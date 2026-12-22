"""
    Description :- Accept two number and Check greater number
	Author :- Pranav R Sonawane
    Input: 10 20
    Output: 20 is greater
"""
def ChkGreater(Value1,Value2):
    if(Value1 > Value2):
        return Value1
    else:
        return Value2
        
def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    No3 = ChkGreater(No1,No2)
    print("Greater Number : ",No3)

if __name__ == "__main__":
    main()
    