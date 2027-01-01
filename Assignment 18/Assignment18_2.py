"""
    Description :- Write a program which accept N numbers from user and store it into List. Return Maximum number from that List.
	Author :- Pranav R Sonawane 
    Input : Number of elements : 7
    Input Elements : 13 5 45 7 4 56 34
    Output : 56
"""

def Maximum(Elements):
    iMax = Elements[0]
    for i in range(len(Elements)):
        if(iMax < Elements[i]):
            iMax = Elements[i]
    return iMax

def main():
    Data = list()
    Size = int(input("Enter the number of elements you want to store : "))

    print("Enter the elements : ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print("Data is : ",Data)

    Ret = Maximum(Data)
    print("Maximum number is : ",Ret)

if __name__ == "__main__":
    main()