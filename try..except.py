#try.....Exception
a=input("enter the number: ")
print(f"multiplication table of {a} is: ")
try:
    for i in range(1,11):
        print(f"{int(a)}*{i}= {int(a)*i}")
except:
    print("invalid input ")
print("end of program")       
#if i put right index then print try , if i put wrong index then print exception

#many types of exception in one
try:
    num=int(input("enter an integer: "))
    a=[6,3]
    print(a[num])
except ValueError:
    print("number entered not an integer")
except IndexError:
    print("Index error")
#if i put any string then print 1st exception, if i put any wrong inddex then print 2nd exception