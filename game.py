import random
from card import Card, Deck

class Player:
    def __init__(self):
        self.bet = None
        self.balance = 500
        self.player_hand = []

    def set_bet(self, value):
        self.bet = value
        self.balance -= value

    def get_bet(self):
        return self.bet

    def get_cash(self):
        return self.balance

    def add_to_player_hand(self, card):
        self.player_hand.append(card)

    def get_player_hand(self):
        return self.player_hand

    def get_total(self):
        self.total = 0
        ace_count = 0

        for card in self.player_hand:
            if card.get_rank() == 'A':
                self.total += 11
                ace_count += 1

            elif card.get_rank() in ['J', 'Q', 'K']:
                self.total += 10

            else:
                self.total += int(card.get_rank())

        i = 0
        while(i < ace_count):
            if self.total > 21:
                self.total -= 10
            i += 1
            
        return self.total

class Dealer():
    def __init__(self):
        self.dealer_hand = []

    def add_to_dealer_hand(self, card):
        self.dealer_hand.append(card)

    def get_dealer_hand(self):
        return self.dealer_hand

    def get_total(self):
            self.total = 0
            ace_count = 0
    
            for card in self.dealer_hand:
                if card.get_rank() == 'A':
                    self.total += 11
                    ace_count += 1
    
                elif card.get_rank() in ['J', 'Q', 'K']:
                    self.total += 10
    
                else:
                    self.total += int(card.get_rank())
    
            i = 0
            while(i < ace_count):
                if self.total > 21:
                    self.total -= 10
                i += 1
                
            return self.total


def check_win(player, dealer):
    player_total = player.get_total()
    dealer_total = dealer.get_total()

    if player_total > 21:
        print("PLAYER BUSTS, DEALER WINS!\n")
        return

    if dealer_total > 21:
        print("DEALER BUSTS, PLAYER WINS!\n")
        player.balance += player.get_bet() * 2
        return

    player_blackjack = (len(player.get_player_hand()) == 2) and (player_total == 21)
    dealer_blackjack = (len(dealer.get_dealer_hand()) == 2) and (dealer_total == 21)

    if player_blackjack and dealer_blackjack:
        print("BOTH HAVE BLACKJACK, PUSH!\n")
        player.balance += player.get_bet()
        return

    if player_blackjack:
        print("PLAYER HAS BLACKJACK, DEALER LOSES!\n")
        return

    if dealer_blackjack:
        print("DEALER HAS BLACKJACK, DEALER LOSES!\n")
        return

    if player_total > dealer_total:
        print("PLAYER WINS")
        player.balance += player.get_bet() * 2

    elif dealer_total > player_total:
        print("DEALER WINS")

    else:
        print("PUSH, BET RETURNED")
        player.balance += player.get_bet()

def game():
    print("--------------------")
    print("WELCOME TO BLACKJACK")
    print("--------------------\n")

    player_input = input("Would you like to play? (Y/N)\n")

    if player_input.upper() == "Y":
        player_bet = input("You have $500, place your bet.\n")
        if player_bet.isnumeric() == True:

            player = Player()
            player.set_bet(int(player_bet))

            dealer = Dealer()

            # Create new shuffled deck
            new_deck = Deck()

            # Dealer flips first, not showing card, then flips again to show top card
            dealer.add_to_dealer_hand(new_deck.pop())
            dealer.add_to_dealer_hand(new_deck.pop())
            print(f"DEALER: {dealer.get_dealer_hand()[1].get_rank()}\n")

            # Player gets two cards, both shown
            player.add_to_player_hand(new_deck.pop())
            player.add_to_player_hand(new_deck.pop())
            player_ranks = [card.get_rank() for card in player.get_player_hand()]
            print(f"PLAYER: {player_ranks}\n")

            while True:

                ask_input = input("Hit or Stand? (H/S)\n")

                if ask_input.upper() == "H":
                    player.add_to_player_hand(new_deck.pop())
                    player_total = player.get_total()
                    player_ranks = [card.get_rank() for card in player.get_player_hand()]
                    print(f"PLAYER: {player_ranks} (total: {player_total})")

                    if player_total > 21:
                        check_win(player, dealer)
                        break

                elif ask_input.upper() == 'S':
                    while dealer.get_total() < 17:
                        dealer.add_to_dealer_hand(new_deck.pop())

                    check_win(player, dealer)
                    break

                else:
                    print("PLEASE ENTER H OR S")

        else:
            print("Enter a valid bet!")
    elif player_input.upper() == "N":
        print("GOODBYE!")
    else:
        print("Please enter valid input!")

def main():
    game()
main()
