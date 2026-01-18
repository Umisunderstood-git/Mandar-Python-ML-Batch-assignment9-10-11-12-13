#write a program that accepts radius of circle and prints area of circle

def main():
    ans=areaOfCircle(5)
    print(ans)

def areaOfCircle(rad,pi=3.14):
    return pi*(rad**2)

if __name__=="__main__":
    main()