#imports volledig bovenaan, feedback Les 2
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from games.roulette import play_roulette
from games.fruitmachine import play_fruitmachine
from games.blackjack import play_blackjack
from games.repeat import CASINO_NAME
from profiles import (create_account, get_current_balance, initialize_player, register_played_game,
                      show_account, switch_account, update_current_balance, show_all_players,
                      remove_account)

#constanten onder imports, feedback Les 2
ENTRANCE_FEE = 10.00
MANDATORY_DRINK= 5.00
GAMBLING_TAX= 2.00
FIXED_COSTS = ENTRANCE_FEE + MANDATORY_DRINK + GAMBLING_TAX

console = Console()

###########################################################
def show_main_menu():
    """Dit geeft het hoofdmenu van het casino"""
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Actie")
    table.add_row("1", "Spellen")
    table.add_row("2", "Saldo")
    table.add_row("3", "Account")
    table.add_row("0", "Stop")
    console.print(Panel.fit(
        table, title = f" {CASINO_NAME} - Hoofdmenu"))

def show_games_menu():
    """Laat het spellen-menu zien """
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Spel")
    table.add_row("1", "Fruitmachine")
    table.add_row("2", "Roulette")
    table.add_row("3", "Blackjack")
    table.add_row("0", "Terug naar menu")
    console.print(
        Panel.fit(table, title=f" {CASINO_NAME} - Spellen"))

def show_account_menu():
    """Keuze menu voor het profiel"""
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Actie")
    table.add_row("1", "Toon alle accounts")
    table.add_row("2", "Wissel van account")
    table.add_row("3", "Nieuw account")
    table.add_row("4", "Verwijder account")
    table.add_row("0", "Terug naar hoofdmenu")
    console.print(
        Panel.fit(table, title=f" {CASINO_NAME} - Account"))

def show_balance(balance):
    """Laat het huidige saldo zien van de speler"""
    console.print(
       Panel(
           f"Huidig Saldo: [bright_green] € {balance:.2f} [/bright_green] \n",
           title= f" {CASINO_NAME} - Saldo"))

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
                        console.print("[bright_red] Ongeldige invoer, probeer het opnieuw.[/bright_red]")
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
                        console.print("[bright_red]Ongeldige invoer, probeer het opnieuw.[/bright_red]")
            case _:
                console.print("[bright_red]Ongeldige invoer, probeer het opnieuw.[/bright_red]")

    console.print(f"Eindsaldo: [bold cyan]€ {get_current_balance():.2f}[/bold cyan]")

main()