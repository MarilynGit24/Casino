
def ask_for_bet(balance):
    """Vraagt de speler om een inzet"""
    while True:
        bet = float(input("Hoeveel wil je inzetten? €"))
        if bet <= 0:
            print("De inzet moet groter zijn dan €0")
            continue
        if bet > balance:
            print("De inzet moet groter zijn van 0")
            continue
        return bet

def determine_rolls(round_number):
    """Laat de uitslag van de rollen zien"""
    if round_number % 9 == 0:
        return "kers", "citroen", "ster"
    elif round_number %9 == 1:
        return "kers", "kers", "kers"
    elif round_number %9 == 2:
        return "ster", "ster", "citroen"
    elif round_number %9 == 3:
        return "citroen", "kers", "ster"
    elif round_number %9 == 4:
        return "ster", "ster", "ster"
    elif round_number %9 == 5:
        return "citroen", "citroen", "citroen"
    elif round_number %9 == 6:
        return "kers", "kers", "ster"
    elif round_number %9 == 7:
        return "citroen", "kers", "ster"
    else:
        return "ster", "citroen", "citroen"

def determine_payout(rol1, rol2, rol3, bet):
    """Laat zien wat de winst is """
    if rol1 == rol2 == rol3:
        return bet * 3
    if rol1 == rol2 or rol1 == rol3 or rol2 == rol3:
        return bet * 2
    return 0.0

def play_fruitmachine(balance):
    """Speel rondes op de fruitmachine"""
    round_number = 1

    while True:
        print("-" * 45)
        print("Casino de Gouden Driehoek -  Fruitmachine")
        print("-" * 45)
        print (f"Huidig Saldo: €{balance:.2f}")

        ask_for_spin = input("Druk 'y' om te spelen of typ 's' om te stoppen: ").strip().lower()
        if ask_for_spin == "s":
            return balance

        bet =  ask_for_bet(balance)
        balance -= bet

        rol1, rol2, rol3 = determine_rolls(round_number)
        print("")
        print(f"Uitkomst: {rol1} | {rol2} | {rol3}")
        print("")

        payout = determine_payout(rol1, rol2, rol3, bet)

        if payout > 0:
            balance += payout
            if rol1 == rol2 == rol3:
                print(f"Drie keer hetzelfde! Je wint € {payout - bet:.2f}")
            else:
                print(f"Twee keer hetzelfde! Je wint € {payout - bet:.2f}")
        else:
            print (f"Geen match. Je verliest € {bet:.2f}")

        print(f"Nieuw Saldo: € {balance:.2f}")
        print("")
        round_number += 1

#play_fruitmachine(100)
#toegevoegd ter test

