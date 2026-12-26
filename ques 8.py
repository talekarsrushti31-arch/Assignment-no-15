#lambda func using filter() which accepts a list of numbers and returns a list of numbers that are divisible by both 3 and 5

checkdivisible=lambda No:No%3==0 and No%5==0

def main():
    Data=[10,15,20,25,30,35,40,45,50]
    print("input data: ",Data)

    FData=list(filter(checkdivisible,Data))
    print("divisible numbers: ",FData)

if __name__=="__main__":
    main()