"""
    Description :- Write a program which accept N numbers from user and store it into List. Return Minimum number from that List.
	Author :- Pranav R Sonawane 
    Input : Number of elements : 4
    Input Elements : 13 5 45 7
    Output : 5 
"""
def Minimum(Elements):
    iMin = Elements[0]
    for i in range(len(Elements)):
        if(iMin > Elements[i]):
            iMin = Elements[i]
    return iMin

def main():
    Data = list()
    Size = int(input("Enter the number of element you want to store : "))

    print("Enter the elements : ")
    for i in range(Size):
        no = int(input())
        Data.append(no)
    
    print("Data is : ",Data)

    Ret = Minimum(Data)
    print("Minimum number is : ",Ret)

if __name__ == "__main__":
    main()