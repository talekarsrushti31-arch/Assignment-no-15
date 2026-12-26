#lambda func using reduce() which accepts a list of numbers and returns the product of all elements

from functools import reduce

product=lambda a,b:a*b

def main():
    Data=[1,2,3,4,5,6,]
    print("input data: ",Data)

    RData=reduce(product,Data)
    print("product of elements: ",RData)


if __name__=="__main__":
    main()
