#lambda func using reduce() which accepts a list of numbers and return the minimum elements

from functools import reduce

minimum=lambda a,b: a if a<b else b

def main():
    Data=[5,10,15,20,25,30]
    print("input data: ",Data)

    RData=reduce(minimum,Data)
    print("minimum element: ",RData)



if __name__=="__main__":
    main()