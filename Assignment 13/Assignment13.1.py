"""
    Description :- Accepts length and width of rectangle and prints area
	Author :- Pranav R Sonawane
"""
def FindArea(Length,Width):
    if(Length < 0 or Width < 0):
        print("Invalid input") 
    else:
        Area = Length * Width
        return Area

def main():
    Value1 = float(input("Enter the Length : "))
    Value2 = float(input("Enter the Width : "))

    Ret = FindArea(Value1,Value2)

    print("Area is : ",Ret)

if __name__ == "__main__":
    main()