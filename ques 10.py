#lambda func using filter() which accepts a list of numbers and returns the count of even numbers

checkEven=lambda No:No%2==0


def main():
    Data=[1,2,3,4,5,6,7,8,9,]
    print("input data: ",Data)

    FData=list(filter(checkEven,Data))
    print("even numbers: ",FData)
    count=len(FData)

    print("count of even numbers: ",count)


if __name__=="__main__":
    main()
