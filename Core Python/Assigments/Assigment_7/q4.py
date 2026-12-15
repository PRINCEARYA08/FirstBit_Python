# n = 5
# counts=1
# for i in range (1,n):
    
#     for j in range (n-i):
#         print(" ",end=" ")
#     for k in range(i):
#         print(counts,end=" ")
#         counts+=1
#     print()
     
     
     


n = 5

for i in range(1, n+1):
    print("  " * (n-i), end=" ")

    for j in range(i, 2*i):
        print(j, end=" ")

    for j in range(2*i-2, i-1, -1):
        print(j, end=" ")

    print()

