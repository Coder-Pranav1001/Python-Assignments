"""
    Description :- Write a program which accept N numbers from user and store it into List. Return addition of all elements from that List
	Author :- Pranav R Sonawane 
    Input : Number of elements : 6
    Input Elements : 13 5 45 7 4 56
    Output : 130 
"""
def AdditionX(Elements):
    iSum = 0
    for i in range(len(Elements)):
        iSum = iSum + Elements[i]
    return iSum

def main():
    Data = list()
    Size = int(input("Enter number of elements you want to store : "))

    print("Enter Elements : ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print("Data is : ",Data)

    Ret = AdditionX(Data)
    print("Addition is : ",Ret)

if __name__ == "__main__":
    main()
