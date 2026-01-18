#write a program that takes 1 number and prints multiplication table of that

def main():
    num=int(input("Enter number: "))
    print(f"Below is table of {num} ")
    getTable(num)

def getTable(number):
    for i in range(1,11):
        print(f"{number} x {i} = {number*i}")
    
if __name__=="__main__":
    main()
