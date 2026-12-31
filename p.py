import math
marks=int(input("   enter your overall exam's marks : ->"))
num=int(input("  enter your overall Marks Obtained in exam's : ->"))
par=num/marks*100
if(num>marks):
    print("   your parcantage is : -> invalid mark's")
elif(marks>num):
    print("   your overall parcantage is : ->", par)
elif(marks>0):
    print("   your overall parcantage is : ->",par)
elif(marks<0):
    print("  your overall parcentage is : -> invalid mark's")
else:
    print("    your overall parcantage is : -> invalid mark's' ")

if(100>=par>90):
    grade="A1 grade pass"
elif(81<par<=90):
    grade="A2 grade pass"
elif(80>=par>71):
    grade="B1 grade pass"
elif(70>=par>61):
    grade="B2 grade pass"
elif(60>=par>35):
    grade="C grade pass"
elif(par>=100):
        grade="invalid mark's"
elif(par<0):
    grade="invalid mark's"
else:
    grade="fail"
print("       your grade is : -> ",grade)