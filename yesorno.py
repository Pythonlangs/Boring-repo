import sys
import time
print("yes or no")
inputed = input()
if inputed == "yes":
    print("who asked")
elif inputed == "no":
    print("alr bye ")
else:
    print("you don't say negative")
    if inputed == "negative":
        print("i predicted it")
        print("now wait 2 hours")
        time.sleep(10)
        print("no that's not 2 hours")
        time.sleep(1)
print("btw you said " + inputed)
inputed1 = input()
if inputed1 == "yes":
    print("alr bye")
elif inputed1 == "no":
    print("wdym")
elif inputed1 == "\n":
    print("newlines are not allowed")
else:
    print("inputed1 is not in a yes/no question.")