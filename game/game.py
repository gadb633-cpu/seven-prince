from game.round import play_round
from cards.create_cards import change_cards,dealer,create_deck,get_cards,remove_cards
def play_game():
    DECK_PLAYER = []
    DECK_COMPUTER = []
    DECK = []
    discard_pile= []
    CARDS = {2:2,3:3,4:4,5:5,6:6,7:7,8:8,9:9,10:10,11:"J",12:"Q",13:"K",14:"A"}
    while True:
        create_deck(DECK)
        dealer(DECK,DECK_PLAYER,DECK_COMPUTER)
        play_round(DECK,CARDS,DECK_PLAYER,DECK_COMPUTER)
        break