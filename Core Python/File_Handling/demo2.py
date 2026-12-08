with open("abcd.txt",'w+') as f:
    f.write("I am from Python \nFull stack Developer")
    print(f.tell())
    f.seek(17)
    d=f.read()
    print(d)