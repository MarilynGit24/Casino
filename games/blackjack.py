import random

SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

#ask for bet, deze invoegen via helperfuncties

def create_deck():
    """"Maakt een deck met 52 kaarten"""
    deck = [f"{rank}{suit}" for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck

def draw_card(deck, hand):
    """Haal een kaart uit het deck"""
    card = deck.pop(0)
    hand.append(card)
    return card

def show_hand(label, hand, hide_card=False):
    """laat de hand zien van de speler of de dealer"""
    if hide_card and len(hand) >1:
        visible_cards = [hand[0], "??"]
    else:
        visible_cards = hand
    print(f"{label}: {' | '.join(visible_cards)}")
    #ingevoegd voor punt 10

def calculate_card_value(card):
    """Waarde van een kaart berekenen"""
    rank = card[1]
    if card in ["J", "K", "Q"]:
        return 10
    if card == "A":
        return 11
    return int(rank)


def calculate_hand_value(hand):
    """Totale waarde van een hand berekenen"""
    total_value = sum(calculate_card_value(card) for card in hand)





def play_blackjack(balance):
    """Speel blackjack"""
        print("-" * 45)
        print("Casino de Gouden Driehoek - Blackjack")
        print("-" * 45)
        print(f"Huidig Saldo: € {balance:.2f}")

        bet = ask_for_bet(balance)
        balance -= bet

        #lijsten invoegen, punt 7
        deck = create_deck()
        player_hand = []
        dealer_hand = []

        #kaarten verdelen over beide handen, punt 9
        draw_card(deck, player_hand)
        draw_card(deck, dealer_hand)
        draw_card(deck, player_hand)
        draw_card(deck, dealer_hand)

        #kaarten laten zien, punt 11
        show_hand("Jouw hand:" player_hand)
        show_hand("Dealer hand:" dealer_hand, hide_card=True) ##not sure of true klopt
        #hier zou een totaal logisch zijn, kijken of dit nog voor komt in de opdracht


