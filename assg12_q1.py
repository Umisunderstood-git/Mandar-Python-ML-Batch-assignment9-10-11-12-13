#write a program that tells if its a vowel or a consonant

def main():
    checkvowel("i")

def checkvowel(char):
    vowlist=["a","e","i","o","u"]
    if char in vowlist:
        print(f"{char} is a vowel")
    else:
        print(f"{char} is a consonant")
    
if __name__=="__main__":
    main()