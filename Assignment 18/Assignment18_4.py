"""
    Description :- Write a program which accept N numbers from user and store it into List. Accept one another number from user and return frequency of that number from List. 
	Author :- Pranav R Sonawane 
    Input : Number of elements : 11
    Input Elements : 13 5 45 7 4 56 5 34 2 5 65
    Element to search : 5
    Output : 3  
"""
def FrequencyX(No,Elements):
    fCounter = 0
    for i in range(len(Elements)):
        if(No == Elements[i]):
            fCounter = fCounter + 1
    return fCounter

def main():
    Data = list()
    Size = int(input("Enter the elements you want to store : "))

    print("Enter the elements : ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    print("Data is : ",Data)

    fNum = int(input("Which number of frequency you want : "))

    Ret = FrequencyX(fNum,Data)
    print("Frequency of "+str(fNum)+" is : ",Ret)

if __name__ == "__main__":
    main()