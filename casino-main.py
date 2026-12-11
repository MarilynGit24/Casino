#imports volledig bovenaan, feedback Les 2
from datetime import date
from games.roulette import play_roulette
from games.fruitmachine import play_fruitmachine
from games.blackjack import play_blackjack
from games.repeat import DIVIDER_LINE, CASINO_NAME
from profiles import (create_account, get_current_balance, initialize_player, register_played_game,
                      show_account, switch_account, update_current_balance, show_all_players,
                      remove_account)

#constanten onder imports, feedback Les 2
ENTRANCE_FEE = 10.00
MANDATORY_DRINK= 5.00
GAMBLING_TAX= 2.00
FIXED_COSTS = ENTRANCE_FEE + MANDATORY_DRINK + GAMBLING_TAX

############################################################
def show_main_menu():
    """Dit geeft het hoofdmenu van het casino"""
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Hoofdmenu")
    print("-" * DIVIDER_LINE)
    print("1. Spellen")
    print("2. Saldo")
    print("3. Account")
    print("0. Stop")
    print("")

def show_games_menu():
    """Laat het spellen-menu zien """
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Spellen")
    print("-" * DIVIDER_LINE)
    print("1. Fruitmachine")
    print("2. Roulette")
    print("3. Blackjack")
    print("0. Terug naar menu")
    print("")

def show_account_menu():
    """Keuze menu voor het profiel"""
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Account")
    print("-" * DIVIDER_LINE)
    print("1. Toon alle accounts")
    print("2. Wissel van account")
    print("3. Nieuw account")
    print("4. Verwijder account")
    print("0. Terug naar Hoofdmenu")
    print("")

def show_balance(balance):
    """"Laat het huidige saldo zien van de speler"""
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Saldo")
    print("-" * DIVIDER_LINE)
    print(f"Huidig Saldo: €{balance:.2f}")

def main():
    """"Het starten van de casino-applicatie"""

    initialize_player(FIXED_COSTS)

    while True:
        show_main_menu()
        main_choice = int(input("Kies een optie: ").strip().lower())
        match main_choice:
            case 0:
                break
            case 1:
                show_games_menu()
                games_choice = int(input("Kies een spel: ").strip().lower())
                match games_choice:
                    case 0:
                        continue
                    case 1:
                        balance = play_fruitmachine(get_current_balance())
                        update_current_balance(balance)
                        register_played_game("fruitmachine")
                    case 2:
                        balance = play_roulette(get_current_balance())
                        update_current_balance(balance)
                        register_played_game("roulette")
                    case 3:
                        balance = play_blackjack(get_current_balance())
                        update_current_balance(balance)
                        register_played_game("blackjack")
                    case _:
                        print("Ongeldige invoer, probeer het opnieuw.")
            case 2:
                show_balance(get_current_balance())
            case 3:
                show_account()
                show_account_menu()
                account_choice = int(input("Kies een optie: ").strip().lower())
                match account_choice:
                    case 0:
                        continue
                    case 1:
                        show_all_players()
                    case 2:
                        switch_account()
                    case 3:
                        create_account(FIXED_COSTS)
                    case 4:
                        remove_account()
                    case _:
                        print("Ongeldige invoer, probeer het opnieuw.")
            case _:
                print("Ongeldige invoer, probeer het opnieuw.")

    print("")
    print(f"Eindsaldo: € {get_current_balance():.2f}")

main()