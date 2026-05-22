print("Welcome to the Treasure Island")
print("Your mission is to find the treasure")
choice_1= input('You are at a cross road. Where do you want to go? Type "left" or "right" ').lower()

if choice_1 == "left":
 choice_2 = input('You come to a lake, there is an island in the middle of the lake. Type "wait" to wait for a boat. Type "swim" to swim across. ').lower() 
 if choice_2 == "wait":
    choice_3 = input("You arrive at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue.  Which colour do you choose? ").lower()
    if choice_3 == "red":
     print("It's a room full of fire. Game Over.")
    elif choice_3 == "yellow":
      print("You found the treasure! You win!")
    elif choice_3 == "blue":
      print("You enter a room of beasts. Game over. ")
    else:
      print("You chose a door that doesn't exist. Game Over.")
 else:
   print("You get attacked by angry touts. Game Over.")
else:
  print("You fell into a hole. Game Over.")










