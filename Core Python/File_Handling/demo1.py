f=open("abcd.txt",'r+')
print(f.read())
print(f.tell())
f.seek(15)

print(f.tell())
f.write("\nI am from Java Full stack Developer")