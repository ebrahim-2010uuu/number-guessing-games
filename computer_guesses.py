#Guess the number
while True:
 low=1
 high=30
 i=1
 while i<=6:
   if low>high:
     print("You are lying")
     break
   else:
    guess= (low+high)//2
    while True:
      guess1=input(f"Is it {guess}.(correct/higher/lower):")
      if guess1.lower() in ['correct','higher','lower']:
        break
      print("Type only (correct/higher/lower)")
    if guess1.lower()=="correct":
        print(f"Got it in {i} attempts")
        break
    elif guess1.lower()=="higher":
        low=guess+1
    elif guess1.lower()=="lower":
        high=guess-1
    i+=1
 while True:
  again=input("Do you want to play again(yes/no):")
  if again in ["yes","no"]:
    break
  else:
    print("Enter yes/no!")
 if again!="yes":
   break


