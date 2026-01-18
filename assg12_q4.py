#write a program that accepts one number and returns that many numbers


def main():
    ans=getNum(7)
    print(ans)

def getNum(number):
    list=[]
    for i in range(1,number+1):
        list.append(i)
    return list

if __name__=="__main__":
    main()