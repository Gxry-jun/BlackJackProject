import math
import random
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
value = [2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King", "Ace"]


class Card:
  def __init__(self, value, suits):
    self.value = value
    self.suit = suits 

  def __repr__(self):
    return f"{self.value} of {self.suit}"

def card_value(card):
  if card.value in ["Jack", "Queen", "King"]:
    return 10
  elif card.value == "Ace":
    return 11  # Ace can be 1 or 11, but we'll treat it as 11 for simplicity
  else:
    return int(card.value)
  

deck = []
for suit in suits:
  for val in value:
    deck.append(Card(val, suit))

def blackjack():
  print("Welcome to Blackjack!")
  player_hand = []
  dealer_hand = []
  global money

  # Initial deal
  player_hand.append(random.choice(deck))
  player_hand.append(random.choice(deck))
  dealer_hand.append(random.choice(deck))
  dealer_hand.append(random.choice(deck))

  print("Your hand:", player_hand,"\nDealer's hand:", [dealer_hand[0], "Hidden"])

  value_of_hand = sum(card_value(card) for card in player_hand)

  while value_of_hand <= 21:
    action = input("Do you want to 'hit' or 'stand'? ")
    if action.lower() == "hit":
      player_hand.append(random.choice(deck))
      print("Your hand:", player_hand,)
      value_of_hand = sum(card_value(card) for card in player_hand)
      print("Value of your hand:", value_of_hand)
      if value_of_hand > 21:
        print("Bust! You lose.")
        return
    elif action.lower() == "stand":
      print("You chose to stand. Dealer's turn.")
      dealer_value = sum(card_value(card) for card in dealer_hand)
      print("Dealer's hand:", dealer_hand, "\nValue of dealer's hand:", dealer_value)

      while dealer_value < 17:
        dealer_hand.append(random.choice(deck))
        dealer_value = sum(card_value(card) for card in dealer_hand)
        print("Dealer draws a card. Dealer's hand:", dealer_hand, "\nValue of dealer's hand:", dealer_value)

      if dealer_value > 21:
        print("Dealer busts! You win!")
      elif value_of_hand > dealer_value:
        print("You win!")
      elif value_of_hand < dealer_value:
        print("Dealer wins!")
      else:
        print("It's a tie!")
      return
    else:
      print("Invalid action. Please choose 'hit' or 'stand'.")


menu = input("Menu: \n1. Draw a card\n2. Exit \n3. deck of cards \n4. Play Blackjack\n5. Enter money to play\nChoose an option: ") 


if menu == "1":
  pick = random.choice(deck)
  print("You drew a card:", pick)
elif menu == "3":
  print("Deck of cards:", deck, "\n cards:",len(deck))
elif menu == "4":
  print("play Blackjack")
  blackjack()
elif menu == "5":
  money = input("Enter the amount of money you want to play with: ")
  print(f"You have entered ${money} to play.")
  blackjack()
else:
  print("Exiting the program.")



