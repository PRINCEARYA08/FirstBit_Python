try:
    print(10//0)
except Exception as e:
    print(e)
finally:
    print(10//0)
print("end")