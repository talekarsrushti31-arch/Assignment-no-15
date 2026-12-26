#lambda func using map() which accepts a list of num and returns a list of squares of each num

Square =lambda a:a*a

def main():
    Data=[1,3,5,7,9]
    print("input data: ",Data)

    SData=list(map(Square,Data))
    print("square of numbers: ",SData)


if __name__=="__main__":
    main()