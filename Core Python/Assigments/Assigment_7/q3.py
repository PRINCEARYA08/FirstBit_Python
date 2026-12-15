n = 5
for i in range(1,n+1):
    for j in range(1,n+1):
        if j == 1 :
            print(1,end=" ")
        elif i==j:
            print(j,end=" ")
        elif i == n:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()



























# n = 5

# for i in range(1, n+1):
#     for j in range(1, n+1):
#         if j == 1:
#             print(1, end=" ")
#         elif i == j:
#             print(j, end=" ")
#         elif i == n:
#             print(j, end=" ")
#         else:
#             print(" ", end=" ")
#     print()
