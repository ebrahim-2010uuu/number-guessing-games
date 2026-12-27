import random
while True:
 num=random.randint(1,30)
 attempts=1
 while attempts<=5:
  while True:
   try:
    guess=int(input(f"Guess the number(between 1-30) in {6-attempts} attempts:"))
    if guess>0 and guess<=30:
     break
    print("Enter number between 1 and 30")
   except ValueError:
    print("Type integers only")
  if guess==num:
   print(f"Congratulations! You have guessed the number in {attempts} attempts")
   break
  elif guess>num:
   print(f"The number is lower than {guess}")
  elif guess<num:
   print(f"The number is greater than {guess}")
  attempts+=1
 else:
  print(f"You lost! The number was {num}")
 again=input("Do you want to play again(yes/no):")
 if again.lower()!="yes":
  break


    

