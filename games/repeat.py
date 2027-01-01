DIVIDER_LINE = 45
CASINO_NAME = "Casino de Gouden Driehoek"

from rich.console import Console

console = Console()

def ask_for_bet(balance):
    """vraagt de speler om een inzet"""
    while True:
        bet = float(input("Hoeveel wil je inzetten? € "))
        if bet <=0:   #zonder inzet niet te spelen
            console.print("[bright_red]Je inzet moet hoger zijn dan 0.[/bright_red]")
            continue
        if bet > balance:
            #bij te laag saldo moet je niet door kunnen spelen
            console.print("[bright_red]Je hebt niet genoeg saldo voor deze inzet[/bright_red]")
            continue
        return bet

