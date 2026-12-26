#lambda func using reduce() which accepts a list of numbers and return the addition of all elements

from functools import reduce
Addition=lambda a,b:a+b

def main():
    Data=[1,2,3,4,5,6,7,8,9,10]
    print("input data: ",Data)

    RData=reduce(Addition,Data)
    print("Data after reduce: ",RData)

    
if __name__=="__main__":
    main()