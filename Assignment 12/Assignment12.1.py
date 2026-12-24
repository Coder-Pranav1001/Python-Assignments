"""
    Description :- Accepts one character and checks whether it is vowel or consonant
	Author :- Pranav R Sonawane
    Input: a
    Output: Vowel
"""
def CheckVowel(Value):
    if(Value == 'A'or Value == 'a'or Value == 'E'or Value =='e'or Value == 'I'or Value == 'i'or Value == 'O'or Value == 'o'or Value == 'U'or Value == 'u'):
        return True
    else:
        return False

def main():
    cValue = input("Enter one Alphabet : ")

    bRet = CheckVowel(cValue)
    if(bRet==True):
        print(cValue+" is a vowel")
    else:
        print(cValue+" is a consonant")

if __name__ == "__main__":
    main()