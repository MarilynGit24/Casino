import random

from games.repeat import ask_for_bet, CASINO_NAME

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

COLOR_STAKE = 2
ODD_EVEN_STAKE = 1.5
GREEN_STAKE = 5
NUMBER_STAKE = 10

console = Console()

def show_roulette_options():
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Spel")
    table.add_row("1", "Rood")
    table.add_row("2", "Zwart")
    table.add_row("3", "Even")
    table.add_row("4", "Oneven")
    table.add_row("5", "Groen")
    table.add_row("6", "Getal")
    table.add_row("0", "Stop")
    console.print(
        Panel.fit(table, title=f" {CASINO_NAME} - Roulette "))

def determine_win(roulette_choice: int, color, odd_even, spin, chosen_number):
    win = False
    multiplier = 0  #bonusopdracht hierbij verschillende uitkomsten voor winst
    if roulette_choice == 1 and color == "rood":
        win = True
        multiplier = COLOR_STAKE
    elif roulette_choice == 2 and color == "zwart":
        win = True
        multiplier = COLOR_STAKE
    elif roulette_choice == 3 and odd_even == "even":
        win = True
        multiplier = ODD_EVEN_STAKE
    elif roulette_choice == 4 and odd_even == "oneven":
        win = True
        multiplier = ODD_EVEN_STAKE
    elif roulette_choice == 5 and color == "groen":
        win = True
        multiplier = GREEN_STAKE
    elif roulette_choice == 6 and spin == chosen_number:
        win = True
        multiplier = NUMBER_STAKE
    return win, multiplier

def play_roulette(balance: float):
    while True:
        show_roulette_options()
        roulette_choice = int(input("Kies je gok (0 om te stoppen): "))
        #aangepast naar roulette_choice om het visueel makkelijker te maken

        if roulette_choice == 0:
            console.print(Panel(f"Eindsaldo: [bold cyan]€ {balance:.2f}[/bold cyan]"
                          "Bedankt voor het spelen, we zien je graag terug bij de roulettetafel!",
                          title= f" {CASINO_NAME} - Roulettetafel "))
            break
        if roulette_choice not in (1, 2, 3, 4, 5, 6):
            console.print(Panel(f"[bright_red]Ongeldige keuze, probeer opnieuw[/bright_red]",
                                title= f" {CASINO_NAME} - Roulettetafel"))
            continue

        # voor de bonus ingevoegd, bij zes zou namelijk wel een getal ingevoerd moeten worden
        chosen_number = -1
        if roulette_choice == 6:
            chosen_number = int(input("Op welk getal wil je inzetten (0 t/m 36) "))
            if chosen_number < 0 or chosen_number > 36:
                console.print(Panel(f"Kies een getal van 0 t/m 36",
                                    title= f" {CASINO_NAME} - Roulettetafel"))
                continue

        bet = float(ask_for_bet(balance))
        balance -= bet

        spin = random.randint(0, 36)
        # Deze aangepast voor de bonus, zodat deze echt random ging. Het advies was om random te importeren zie regel 85
        # stroomschema nabouwen
        if spin == 0:
            color = "groen"
            odd_even = "geen"
        elif spin <= 18:
            if spin % 2 == 0:
                color = "zwart"
                odd_even = "even"
            else:
                color = "rood"
                odd_even = "oneven"
        else:
            if spin % 2 == 0:
                color = "rood"
                odd_even = "even"
            else:
                color = "zwart"
                odd_even = "oneven"
        win, multiplier = determine_win(roulette_choice, color, odd_even, spin, chosen_number)


        if win:
            payout = bet * multiplier #payout toegevoegd als variabele wegens de bonus, hierbij moet de multiplier goed doorrekenen
            balance += payout
            uitkomst =  f"Je wint € [bold bright_green]{payout - bet:.2f}[/bold bright_green]" #.2f voor 2 decimalen #payout - bet anders is het niet de echte winst
        else:
            uitkomst = f"Je verliest € [bold bright_red]{bet:.2f}[/bold bright_red]" #.2f voor 2 decimalen

        console.print(Panel(f"De bal valt op {color} ({spin}).\n"
                            f"{uitkomst} \n"
                            f"Nieuw Saldo: [bold cyan]€ {balance:.2f} [/bold cyan]\n",
                            title= "Uitkomst")) #.2f voor 2 decimalen

    return balance

#play_roulette(100)
#deze gebruikt om te testen in de file