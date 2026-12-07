try:
    no1 = int(input("Enter a number 1: "))
    no2 = int(input("Enter a number 2: "))
    if no2<=0:
        raise ValueError("Bhai tu Zero se Divide nhi kar sakta...")
    else:
        print(no1//no2)
except Exception as e:
    print(e)

    # if no2<0:
    #     raise ValueError("Number 2 should be greater than 0")