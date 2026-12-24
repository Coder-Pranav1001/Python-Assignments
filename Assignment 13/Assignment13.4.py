"""
    Description :- Accepts one number and prints binary equivalent
	Author :- Pranav R Sonawane
"""
def BinaryX(No):
    Bin = None
    Bits = []

    while(No != 0):
        Digit = No // 2
        Bin = No % 2
        No = Digit
        Bits.append(Bin)

    for i in range(len(Bits)-1,-1,-1):
        print(Bits[i],end=" ")
    
def main():
    Value = int(input("Enter the number : "))
    BinaryX(Value)

if __name__ == "__main__":
    main()