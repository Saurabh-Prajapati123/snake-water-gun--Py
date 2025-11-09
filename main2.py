import random

computer=random.choice([1,-1,0])
youstr=input("Enter the choice :")
youdict={"s":1,"w":-1,"g":0}
reverdict={1:"snake",-1:"water",0:"gun"}
you=youdict[youstr]

print(f"you choice {reverdict[you]}\n computer choice {reverdict[computer]} ")
if(computer==you):
    print("Its a draw")
     
else:
  if(computer==-1 and you==1):
     print("you win!")
  elif(computer==-1 and you==0):
     print("you lose!")
  elif(computer==1 and you==-1):
     print("you lose!")
  elif(computer==1 and you==0):
     print("you win!") 
  elif(computer==0 and you==-1):
     print("you win!")
  elif(computer==0 and you==1):
     print("you lose!")
  else:
     print("something went wrong!:")               
           

