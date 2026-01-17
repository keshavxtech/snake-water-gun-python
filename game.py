import random 
computer=random.choice([1,-1,0])
youstr=input("enter your choice: ")
yourdict={"s":1, "w":-1, "g":0}
reversedict={1:"snake",-1:"water",0:"gun"}

you=yourdict[youstr]
print(f"you choose {reversedict[you]}\n computer {reversedict[computer]}")

if (computer==you):
    print("match tied")
else:
    if (computer==-1 and you==1):
        print("you win buddy")
    elif(computer==1 and you==0):
        print("you loose buddy")
    elif(computer==1 and you==-1):
        print("you loose buddy")
    elif(computer==1 and you==0):
        print("you win buddy")
    elif(computer==0 and you==-1):
        print("you win buddy")
    elif(computer==0 and you==1):
        print("you loose buddy")
    else:
        print("something went wrong")