import random

print('GIOCHIAMO A BRISCOLAAAAAA!!!!')
#BRISCOLA CONFIGS
suit = ['Denari','Spade','Bastoni','Coppe']
name = ['Asso','Due','Tre','Quattro','Cinque','Sei','Sette','Fante','Cavallo','Re']
points = {'Asso':11,'Re':4,'Cavallo':3,'Fante':2,'Sette':0,'Sei':0,'Cinque':0,'Quattro':0,'Tre':0,'Due':0}
force = {'Asso':10,'Re':9,'Cavallo':8,'Fante':7,'Sette':6,'Sei':5,'Cinque':4,'Quattro':3,'Tre':2,'Due':1}
deck = [(f'({name} of {suit})') for s in suit for n in name]

#CARDS GENERATION
class Card:
    def __init__(self, name, suit, force, points):

        self.name = name
        self.suit = suit 
        self.force = force 
        self.points = points 

    def __str__(self):
        return f'{self.name} of {self.suit}'

class Deck():

    def __init__(self):

        self.deck = []

        # CREAZIONE DELLE CARTE
        for s in suit:

            for n in name:

                c = Card(n,s,force[n],points[n])

                self.deck.append(c)




    def shuffle(self):
        random.shuffle(self.deck)

class Player:
    pass

class Dealer:
    
    def win():
        pass





