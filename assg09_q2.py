#Write a program that gets a greater than number printed on the screen

def main():
    a=10 
    b=20
    chkGreater(a,b)

def chkGreater(a,b):
    if a>b:
        print(f"{a} is greater than {b} ")
    else:
        print(f"{b} is greater than {a}")

if __name__=="__main__":
    main()