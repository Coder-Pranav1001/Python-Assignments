"""
    Description :- Write a program which accept N numbers from user and store it into List. Return addition of all
                   prime numbers from that List. Main python file accepts N numbers from user and pass each
                   number to ChkPrime() function which is part of our user defined module named as
                   MarvellousNum. Name of the function from main python file should be ListPrime(). 
	Author :- Pranav R Sonawane 
    Input : Number of elements : 11
    Input Elements : 13 5 45 7 4 56 10 34 2 5 8
    Output : 54 (13 + 5 + 7 +2 + 5)
"""
import MarvellousNum

def ListPrime(Elements):
    Sum = 0
    for i in range(len(Elements)):
        Num = MarvellousNum.ChkPrime(Elements[i])
        if Num == True:
            Sum = Sum + Elements[i]
    return Sum

def main():
    Data = list()
    Size = int(input("Enter the elements you want to store : "))
    
    print("Enter the elements : ")
    for i in range(Size):
        no = int(input())
        Data.append(no)
        
    print("Data is : ", Data)
    
    Ret = ListPrime(Data)
    print("Addition of all prime numbers is : ", Ret)

if __name__ == "__main__":
    main()