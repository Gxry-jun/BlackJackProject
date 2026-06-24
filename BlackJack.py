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

  # Initial deal
  player_hand.append(random.choice(deck))
  player_hand.append(random.choice(deck))
  dealer_hand.append(random.choice(deck))
  dealer_hand.append(random.choice(deck))

  print("Your hand:", player_hand)
  print("Dealer's hand:", [dealer_hand[0], "Hidden"])

  value_of_hand = sum(card_value(card) for card in player_hand)

  while value_of_hand < 21:
    action = input("Do you want to 'hit' or 'stand'? ")
    if action.lower() == "hit":
      player_hand.append(random.choice(deck))
      print("Your hand:", player_hand)
      value_of_hand = sum(card_value(card) for card in player_hand)
      print("Value of your hand:", value_of_hand)
      if value_of_hand > 21:
        print("Bust! You lose.")
        return
    elif action.lower() == "stand":
      break
    else:
      print("Invalid action. Please choose 'hit' or 'stand'.")

menu = input("Menu: \n1. Draw a card\n2. Exit \n3. deck of cards \n4. Play Blackjack") 


if menu == "1":
  pick = random.choice(deck)
  print("You drew a card:", pick)
elif menu == "3":
  print("Deck of cards:", deck, "\n cards:",len(deck))
elif menu == "4":
  print("play Blackjack")
  blackjack()
else:
  print("Exiting the program.")



