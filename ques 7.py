#lambda func using filter() which accepts a list of strings and return a list of strings having length greater than 5

checkLength=lambda No:len (No) > 5

def main():
    Data=["tanvi","sakshi","shreya","shrushtti"]
    print("input data: ",Data)
    

    FData=list(filter(checkLength,Data))
    print("elements greater than 5: ",FData)



if __name__=="__main__":
    main()