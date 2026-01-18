#Write a program that takes n and prints sum of n natural numbers

def main():
    ans=getSumofN(5)
    print(ans)

def getSumofN(n):
    sum=0
    for i in range(n+1):
        sum=sum+i
    return sum

if __name__=="__main__":
    main()