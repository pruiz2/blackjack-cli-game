import random

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def get_suit(self):
        return self.suit

    def get_rank(self):
        return self.rank

class Deck:
    def __init__(self):
        self.build_deck()
        

    def __len__(self):
        return len(self._deck)

    def __iter__(self):
        return iter(self._deck)

    def pop(self):
        if self._deck == []:
            self.build_deck()
        return self._deck.pop()


    def build_deck(self):
        self._deck = []
        suits = ['SPADES', 'CLUBS', 'DIAMONDS', 'HEARTS']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A', 'J', 'Q', 'K']

        for suit in suits:
            for rank in ranks:
                self._deck.append(Card(suit, rank))

        random.shuffle(self._deck)