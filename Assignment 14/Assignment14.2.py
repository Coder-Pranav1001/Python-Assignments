"""
    Description :- Write a lambda function which accepts one number and returns cube of that number.
	Author :- Pranav R Sonawane
"""
CubeX = lambda No : No ** 3

def main():
    Value = int(input("Enter the number : "))

    Ret = CubeX(Value)
    print("Cube of "+str(Value)+" is : ",Ret)

if __name__ == "__main__":
    main()