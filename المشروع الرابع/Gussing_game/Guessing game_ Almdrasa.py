
import random
attempts_list = []

def Show_Score():
    if not attempts_list:
        print("there is no currently a high score, start playing! ")
    else:
        print(f"The current high score is {min(attempts_list) } attempts ")
attempts = 0
rand_number = random.randint(1, 10)

# Greeting
# Do you like to play Guessing Game?
# If Condtion
# Answer == yes
# will show the play his/her score 

print("Hello, man..welcome to the Guessing Game. ")
print("Are you Ready!")
player_name = input("what's your name? ")
wanna_play = input(f"Hi, {player_name}, Would you like to play?"
"Enter Yes/No:  "
).lower()

if wanna_play == "yes":
    print("That's cool, let's go")
    
else:
    Show_Score()
# أبدأ اللعبة
# we will choose a random number between 1-10
# pick a number between 1and 10
# Is number <1 ,or >10
# please guess a number within the given range /yes
# increase attempts by 1 /no
# player's guess == pc guess
# Master of the Game! / yes
# Would you like to play again?
while wanna_play == "yes":
   try:
       guess = int(input(" pick a number between 1 and 10:   ")) 
       if ( guess < 1 or guess > 10 ) :
              raise ValueError("please, guess a number within the given range")
       attempts += 1
       if guess == rand_number :
           print("Master of the Game! ")
           print(f"It took you {attempts} attempts ")
           wanna_play = input ("Would you like to play again""Enter Yes/No:  ").lower()
           attempts_list.append(  attempts )

           if  wanna_play == "no":
              print("that's good, have a good day! ")
           else:
               attempts = 0
               rand_number = random.randint(1, 10)
               Show_Score()
               continue
           

# player's guess < pc guess 
# # Give a hint
       elif (  guess > rand_number ) :
          print("It's lower ")
       else:
           print("It's higher ")
   except ValueError as err:
      print("err")








