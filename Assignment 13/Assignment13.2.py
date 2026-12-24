"""
    Description :- Accepts radius of circle and prints area of circle
	Author :- Pranav R Sonawane
"""
def FindArea(Radius, PI = 3.14): 
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    Value = float(input("Enter the Radius : "))
 
    Ret = FindArea(Value)
    print("Area of circle is : ",Ret)

if __name__ == "__main__":
    main()
