import random
from .repeat import ask_for_bet, DIVIDER_LINE, CASINO_NAME

SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

#divider_line in herhalende_functies?

def create_deck():
    """Maakt een deck met 52 kaarten"""
    deck = [f"{suit}{rank}" for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck

def draw_card(deck, hand):
    """Haal een kaart uit het deck"""
    card = deck.pop(0)
    hand.append(card)
    return card

def calculate_card_value(card):
    """Waarde van een kaart berekenen"""
    rank = card[1:]
    if rank in ["J", "Q", "K"]:
        return 10
    if rank == "A":
        return 11
    return int(rank)

def show_hand(label, hand, hide_card=False):
    """laat de hand zien van de speler of de dealer"""
    if hide_card and len(hand) >1:
        visible_cards = [hand[0], "??"]
    else:
        visible_cards = hand
    print(f"{label}: {' | '.join(visible_cards)}")
    #ingevoegd voor punt 10

def calculate_hand_value(hand):
    """Totale waarde van een hand berekenen"""
    total_value = sum(calculate_card_value(card) for card in hand)
    number_of_aces = sum(1 for card in hand if card[1] == "A") #deze was tricky, maar dit antwoord gaf claude aan
    while total_value > 21 and number_of_aces > 0:
        total_value -= 10
        number_of_aces -= 1
    return total_value

def play_blackjack(balance):
    """Speel blackjack"""
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Blackjack")
    print("-" * DIVIDER_LINE)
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
    show_hand("Jouw hand:", player_hand)
    show_hand("Dealer hand:", dealer_hand, hide_card=True) ##not sure of true klopt
    print(f"Totale waarde van jouw kaarten: {calculate_hand_value(player_hand)}")
    print("")

    #hit of stand punt 17
    while calculate_hand_value(player_hand) < 21:
        another_card = input("Kies hit of stand: ").strip().lower()
        if another_card == "stand":
            break
        if another_card != "hit": #!= gevonden op Google omdat de 'not in' niet werkte. Punt 18
            print("Ongeldige invoer. Typ 'hit' of 'stand' ")
            continue

        draw = draw_card(deck, player_hand)
        print(f"Je trekt: {draw}") #punt 19
        show_hand("Jouw hand:", player_hand) #punt 20
        print(f"Totale waarde van jouw kaarten: {calculate_hand_value(player_hand)}") #punt 21
        print("")

        if calculate_hand_value(player_hand) > 21: #punt 22
            print(f"Je bent bust")
            print(f"Nieuw Saldo: € {balance:.2f}")
            return balance

    print("")
    show_hand("Dealer hand", dealer_hand)
    while calculate_hand_value(dealer_hand) < 17: #punt 24
        draw = draw_card(deck, dealer_hand)
        print(f"De dealer trekt: {draw}")
        show_hand("Dealer hand", dealer_hand)

    #punt 25, beide handen laten zien
    print(f"Totale waarde van jouw kaarten: {calculate_hand_value(player_hand)}")
    print(f"Totale waarde van de dealer kaarten: {calculate_hand_value(dealer_hand)}")
    print("")

    if calculate_hand_value(dealer_hand) > 21: #punt 26
        print(f"De dealer is bust. Je wint: € {bet * 2:.2f}")
        balance += bet * 2
    elif calculate_hand_value(player_hand) > calculate_hand_value(dealer_hand): #punt 27
        print(f"Jouw kaarten hebben de hoogste waarde. Je wint: € {bet * 1.5:.2f}")
        balance += bet * 1.5
    elif calculate_hand_value(player_hand) == calculate_hand_value(dealer_hand): #punt 28
        print(f"De waarden zijn gelijk! Je krijg je inzet terug")
        balance += bet
    else: #punt 29
        print (f"De dealer heeft de hoogste waarde en wint deze . Je verliest € {bet:.2f}")

    print("")
    print(f"Nieuw Saldo: €{balance:.2f}")
    print("")

    return balance

#play_blackjack(100)
