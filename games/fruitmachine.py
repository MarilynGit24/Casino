from games.repeat import ask_for_bet, CASINO_NAME
from random import choice

from rich.console import Console
from rich.panel import Panel

console = Console()

SYMBOLS = ["Kers", "Ster", "Citroen", "Druif", "Hart"]

def determine_rolls():
    """Laat de uitslag van de rollen zien"""
    return choice(SYMBOLS), choice(SYMBOLS), choice(SYMBOLS)

def determine_payout(rol1, rol2, rol3, bet):
    """Laat zien wat de winst is """
    if rol1 == rol2 == rol3:
        return bet * 3
    if rol1 == rol2 or rol1 == rol3 or rol2 == rol3:
        return bet * 2
    return 0

def play_fruitmachine(balance):
    """Speel rondes op de fruitmachine"""
    while True:
        console.print(
            Panel(f"Huidig Saldo: [bold cyan]€{balance:.2f}[/bold cyan]",
            title=f" {CASINO_NAME} - Fruitmachine"))


        ask_for_spin = console.input("Druk [bold]'y'[/bold] om te spelen of typ [bold]'s'[/bold] om te stoppen: ").strip().lower()
        if ask_for_spin == "s":
            return balance

        bet = ask_for_bet(balance)
        balance -= bet

        rol1, rol2, rol3 = determine_rolls()
        console.print(f"Uitkomst: [bold]{rol1} | {rol2} | {rol3}[/bold]")

        payout = determine_payout(rol1, rol2, rol3, bet)

        if payout > 0:
            balance += payout
            if rol1 == rol2 == rol3:
                uitkomst = f"Drie keer hetzelfde! Je wint [bold bright_green]€ {payout - bet:.2f}[/bold bright_green]"
            else:
                uitkomst = f"Twee keer hetzelfde! Je wint [bold bright_green]€ {payout - bet:.2f}[/bold bright_green]"
        else:
            uitkomst = f"Geen match. Je verliest [bold bright_red]€ {bet:.2f}[/bold bright_red]"

        console.print(
            Panel(f"{uitkomst} \n"
            f"Nieuw Saldo: [bold cyan]€ {balance:.2f}[/bold cyan]",
            title= "Uitkomst" ))

#play_fruitmachine(100)
#toegevoegd ter test

