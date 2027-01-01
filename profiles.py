from games.repeat import CASINO_NAME
from datetime import date,datetime

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

MIN_AGE = 18

players: dict[str, dict] = {}
current_player:str = ""
console = Console()

#####Helper functies#####
def get_current_profile():
    """Helper functie voor het profiel van de huidige speler"""
    return players[current_player]

def get_current_balance():
    """Laat het huidige saldo van de speler zien"""
    return get_current_profile()['saldo']

def update_current_balance(balance):
    """Geeft een update aan het huidige saldo van de speler"""
    get_current_profile()['saldo'] = balance

def register_played_game(game_name):
    """Registreer een gespeeld spel en tel dit"""
    played_games = get_current_profile()['gespeelde_spellen']
    if game_name in played_games:
        played_games[game_name] +=1
    else:
        played_games[game_name] = 1


#####Functies verhuisd uit main#####
def determine_salutation(full_name, gender):
    """Geeft een welkom aan de hand van het geslacht"""
    if gender == "man":
        return f"meneer {full_name}"
    elif gender == "vrouw":
        return f"mevrouw {full_name}"
    return f"{full_name}"
#Hier de break verwijderd. Gezien dit in de functie niet hoeft.
#Daarnaast de else eruit gehaald, deze blijkt hij ook zelf te kiezen.
# Return omdat hij anders geen waarde teruggeeft.

def calculate_age(birthdate):
    """"Berekening van iemands leeftijd op basis van de geboortedatum"""
    birthday = datetime.strptime(birthdate, "%d-%m-%Y")
    today = date.today()

    if birthday.date() > today:
        raise ValueError("De geboortedatum ligt in de toekomst")

    return today.year - birthday.year - ((today.month, today.day) < (birthday.month, birthday.day))

def check_age(birthdate):
    """"Controle of de speler minstens 18 jaar oud is"""
    age = calculate_age(birthdate)
    if age < MIN_AGE:
        console.print(f"[bright_red] Je bent jonger dan {MIN_AGE} en mag niet spelen[/bright_red]")
        exit(1)
    else:
        return birthdate

###Nieuwe profielen functies#####

def create_profile(full_name, birthdate, gender, balance):
    """Creatie van een profiel"""
    return {
        "naam": full_name,
        "geboortedatum": birthdate,
        "gender": gender,
        "saldo": balance,
        "gespeelde_spellen": {},
    }

def create_start_players():
    """Creëert een aantal start accounts"""
    return {
        "Jan Jansen": create_profile("Jan Jansen", "20-12-1995", "man", 120.0),
        "Klaas de Jong": create_profile("Klaas de Jong", "21-08-1967", "man", 70.0),
        "Marie Bakker": create_profile("Marie Bakker", "29-04-1965", "vrouw", 160.0)
    }

def create_account(fixed_costs, full_name=None):
    """Creëer een nieuw profiel"""
    global current_player

    if full_name is None:
        first_name = input("Wat is je voornaam? ").strip().title()  # Deze functies gevonden in de lesstof BONUS onder werken met tekst
        infix = input("Wat is het tussenvoegsel? (laat leeg als je er geen hebt) ").strip().lower()
        last_name = input("Wat is je achternaam? ").strip().title()
        if infix:
            full_name = f"{first_name} {infix} {last_name}"
        else:
            full_name = f"{first_name} {last_name}"
        if full_name in players:
            console.print("[red] Dit account bestaat al. Je kunt via het menu wisselen naar dit account [/red]")
            return

    while True:
        gender = input("Wat is je geslacht? (man/vrouw/anders): ").strip().lower()
        if gender in ("man", "vrouw", "anders"):
            break
        console.print("[red] Ongeldige invoer, kies uit man,vrouw of anders [/red]")

    birthdate = check_age(input("Wat je geboortedatum? (dd-mm-yyyy) ").strip())
    initial_budget = float(input("Wat is je startbudget?: "))
    balance = initial_budget - fixed_costs
    players[full_name] = create_profile(full_name, birthdate, gender, balance)
    current_player = full_name

def initialize_player(fixed_costs):
    global players
    global current_player

    players = create_start_players()

    first_name = input("Wat is je voornaam? ").strip().title()  # Deze functies gevonden in de lesstof BONUS onder werken met tekst
    infix = input("Wat is het tussenvoegsel? (laat leeg als je er geen hebt) ").strip().lower()
    last_name = input("Wat is je achternaam? ").strip().title()
    if infix:
        full_name = f"{first_name} {infix} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    current_player = full_name

    if full_name in players:
        profile = players[current_player]
        salutation = determine_salutation(current_player, profile['gender'])
        balance = profile['saldo']
        console.print(
            Panel(f"Welkom terug, [bold]{salutation} [/bold] \n"
                  f"{'Saldo:':<15}€ [bold cyan] {balance} [/bold cyan]",
                  title= f" {CASINO_NAME} "))
    else:
        create_account(fixed_costs, full_name)

        profile = players[current_player]
        balance = profile['saldo']
        initial_budget = balance + fixed_costs
        salutation = determine_salutation(current_player, profile['gender'])
        if balance > 0:
            entrance_conclusion = "[bright_green]Je hebt nog genoeg budget voor toegang tot het casino[/bright_green]"
        else:
            entrance_conclusion = "[bright_red]Je hebt niet voldoende budget voor toegang tot het casino[/bright_red]"

        console.print(
            Panel(
                f"Welkom, [bold] {salutation} [/bold] \n"
                f"{'Startbudget:':<15}€ {initial_budget:.2f} \n"
                f"{'Vaste kosten:':<15}€ {fixed_costs:.2f} \n"
                f"{'Saldo:':<15}€[bright_green] {balance:.2f} [/bright_green] \n"
                f"{entrance_conclusion} \n",
                title=f" {CASINO_NAME} "))

def switch_account():
    """Wisselen van accounts"""
    global current_player

    first_name = input("Wat is je voornaam? ").strip().title()  # Deze functies gevonden in de lesstof BONUS onder werken met tekst
    infix = input("Wat is het tussenvoegsel? (laat leeg als je er geen hebt) ").strip().lower()
    last_name = input("Wat is je achternaam? ").strip().title()
    if infix:
        full_name = f"{first_name} {infix} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"

    if full_name in players:
        current_player = full_name
        return True

    console.print("[bright_red] Dit account bestaat niet[/bright_red]")
    return False

def show_account():
    """Hier kun je de informatie vinden van de speler"""
    profile = get_current_profile()
    console.print(Panel.fit(
        f"Naam: {current_player} \n"
        f"Saldo: € [bold cyan] {profile['saldo']:.2f} [/bold cyan] \n"
        f"Gespeelde spellen: {profile['gespeelde_spellen']} \n"
        f"Beschikbare spelers: {list(players.keys())} \n",
        title= f"{CASINO_NAME} - Accountoverzicht"))

def remove_account():
    global current_player

    player_remove = input("Welk account wil je verwijderen?")

    if player_remove in players:
        if len(players) == 1:
            console.print("[bright_red] Het laatste account mag niet verwijderd worden.[/bright_red]")
            return False
        del players[player_remove]
        if current_player == player_remove:
            current_player = list(players.keys())[0]
        return True

    console.print("[bright_red]Dit account bestaat niet[/bright_red]")
    return False

def show_all_players():
    """Laat alle accounts zien"""
    table = Table(expand=True)
    table.add_column("Optie")
    table.add_column("Spelers")
    for full_name, profile in players.items():
        table.add_row(f"{full_name}: Saldo [bold cyan]€ {profile['saldo']:.2f} [/bold cyan]")
    console.print(
        Panel.fit(table, title =f" {CASINO_NAME} - Alle Spelers"))