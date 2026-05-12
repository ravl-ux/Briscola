import random

print('GIOCHIAMO A BRISCOLAAAAAA!!!!')
##TODO: Create more than one games
#BRISCOLA CONFIGS
##TODO: Create file config to read before game starts
suit = ['Denari','Spade','Bastoni','Coppe']
name = ['Asso','Due','Tre','Quattro','Cinque','Sei','Sette','Fante','Cavallo','Re']
points = {'Asso':11,'Re':4,'Cavallo':3,'Fante':2,'Sette':0,'Sei':0,'Cinque':0,'Quattro':0,'Tre':0,'Due':0}
force = {'Asso':10,'Re':9,'Cavallo':8,'Fante':7,'Sette':6,'Sei':5,'Cinque':4,'Quattro':3,'Tre':2,'Due':1}

#CARDS GENERATION
class Card:
    def __init__(self, name, suit, force, points):

        self.name = name
        self.suit = suit 
        self.force = force 
        self.points = points 

    def __str__(self):
        return f'{self.name} of {self.suit}'

class Deck:

    def __init__(self):

        self.deck = []

        # CARDS GENERATION
        for s in suit:
            for n in name:
                c = Card(n,s,force[n],points[n])
                self.deck.append(c)

    def shuffle(self):
        random.shuffle(self.deck)

class Player:
    def __init__(self,name):
        self.name = name
        self.hand = []
        self.cards_won = []
        self.points = 0

    def __str__(self):
        return self.name  

    def pick_a_card(self, card):
        if len(self.hand) < 3:
            self.hand.append(card)
            
class Dealer:
    def __init__(self):
        self.table = []

    def give_cards(self,deck,player):
            card = deck.deck.pop(0)
            player.hand.append(card)

    def win():
        #b-b,nb-b,b-nb,nb-nb
        pass

##########BRISCOLA'S WORKFLOW#############################################
deck = Deck()
print('Deck generated')
deck.shuffle()
print('Deck shuffled')
for c in deck.deck:
    print(c)
dealer = Dealer()
players = []
np = 2
for i in range(np):
    players.append(Player(f"Player {i+1}"))
for p in players:
    while len(p.hand) < 3:
        dealer.give_cards(deck,p)
for p in players:
    for c in p.hand:
        print(f"{p}: {', '.join(str(c) for c in p.hand)}")
print(len(deck.deck))
briscola = deck.deck.pop(0)
print(briscola)
print(len(deck.deck))

               











