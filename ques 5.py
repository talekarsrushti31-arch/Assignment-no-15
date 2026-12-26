#lambda func using reduce() which accepts a list of numbers and return the maximum elements

from functools import reduce

maximum=lambda a,b: a if a>b else b

def main():
    Data=[5,10,15,20,25,30]
    print("input data: ",Data)

    RData=reduce(maximum,Data)
    print("maximum element: ",RData)



if __name__=="__main__":
    main()