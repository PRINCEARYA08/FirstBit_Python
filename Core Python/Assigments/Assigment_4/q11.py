# num=int(input("enter number"))

# s1=num%10
# q1=num//10

# s2=q1%10
# q2=q1//10

# s3=q2%10
# q3=q2//10

# print(s1)
# print(s2)
# print(s3)
# print(q1)
# print(q2)
# print(q3)



num = int(input("Enter a number: "))
temp = num
power = len(str(num))
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit ** power
    temp = temp // 10

if sum == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")                                            

