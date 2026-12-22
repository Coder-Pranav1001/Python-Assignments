"""
    Description :- Display cube of number
	Author :- Pranav R Sonawane 
    Input: 5
    Output: 125
"""
def CubeX(Value):
    Num = Value * Value * Value
    return Num

def main():
    print("Enter the number : ")
    No1 = int(input())

    Ret = CubeX(No1)
    print("Cube of "+ str(Ret)+" is : ",Ret)

if __name__ == "__main__":
    main()