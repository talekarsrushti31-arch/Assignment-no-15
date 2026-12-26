#lambda func using filter() which accepts a list of numbers and return a list of odd numbers

checkOdd=lambda No:No%2!=0

def main():
    Data=[1,2,3,4,5,6,7,8,9,10]
    FData=list(filter(checkOdd,Data))

    print("odd numbers: ",FData)

if __name__=="__main__":
    main()