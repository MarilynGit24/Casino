#imports volledig bovenaan, feedback Les 2
from datetime import date
from games.roulette import play_roulette
from games.fruitmachine import play_fruitmachine
from games.blackjack import play_blackjack
from games.repeat import DIVIDER_LINE, CASINO_NAME
#functie nog inbouwen

#constanten onder imports, feedback Les 2
MIN_AGE = 18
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
    """Laat het spellen-menu zien"""
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Spellen")
    print("-" * DIVIDER_LINE)
    print("1. Fruitmachine")
    print("2. Roulette")
    print("3. Blackjack")
    print("0. Terug naar menu")
    print("")

def show_account(full_name, birthdate, salutation):
    """Hier kun je de informatie vinden van de speler"""
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Account")
    print("_" * DIVIDER_LINE)
    print(f"Naam: {full_name}")
    print(f"Aanspreekvorm: {salutation}")
    print(f"Geboortedatum: {birthdate}")
    print(f"Leeftijd: {calculate_age(birthdate)}")

def show_balance(balance):
    """"Laat het huidige saldo zien van de speler"""
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Saldo")
    print("-" * DIVIDER_LINE)
    print(f"Huidig Saldo: €{balance:.2f}")

def determine_salutation(full_name, gender):
    """Geeft een welkom aan de hand van het geslacht"""
    if gender == "man":
        return f"meneer {full_name}"
    elif gender == "vrouw":
        return f"mevrouw {full_name}"
    return f"{full_name}"
#Hier de break verwijderd. Gezien dit in de functie niet hoeft.
#Daarnaast de else eruit gehaald, deze blijkt hij ook zelf te kiezen. Return omdat hij anders geen waarde teruggeeft.

def calculate_age(birthdate):
    """Berekening van iemands leeftijd op basis van de geboortedatum"""
    birth_day, birth_month, birth_year = birthdate.split("-")
    birth_day = int(birth_day)
    birth_month = int(birth_month)
    birth_year = int(birth_year)

    today = date.today()
    age = today.year - birth_year
    #wou het op de dag gelijk hebben, again (google is your best friend)
    if today.month < birth_month:
        age = age -1
    elif today.month == birth_month and today.day < birth_day:
        age = age -1
    return age

def show_welcome_message(initial_budget, balance: float, salutation):
    """Toont het welkomstbericht en de kosten"""
    print("-" * DIVIDER_LINE)
    print("Casino de Gouden Driehoek")
    print("-" * DIVIDER_LINE)
    print(f"Welkom, {salutation}")
    print("")
    print(f"{'Startbudget:':<15}€ {initial_budget:>4.2f} ")
    print(f"{'Vaste kosten:':<15}€ {FIXED_COSTS:>4.2f} ")
    print(f"{'Saldo:':<15}€ {balance:>4.2f} ")
    # .2 Notatie gebruikt om twee decimalen achter de punt te laten zien (google is your best friend)
    print("")
    while True:
        if balance > 0:
            entrance_conclusion = "Je hebt nog genoeg budget voor toegang tot het casino"
            print(entrance_conclusion)
        elif balance == 0:
            entrance_conclusion = "Je hebt budget voor toegang, maar geen budget om te spelen"
            print(entrance_conclusion)
        else:
            entrance_conclusion = "Je hebt niet voldoende budget voor toegang tot het casino"
            print(entrance_conclusion)
            break


def check_age(birthdate):
    """Controle of de speler minstens 18 jaar oud is"""
    age = calculate_age(birthdate)
    if age < MIN_AGE:
        print(f"Je bent jonger dan {MIN_AGE} en mag niet spelen")
        exit(1)
    else:
        return birthdate

def main():
    """Het starten van de casino-applicatie"""
    first_name = input("Wat is je voornaam? ").strip().title()  # Deze functies gevonden in de lesstof BONUS onder werken met tekst
    infix = input("Wat is het tussenvoegsel? (laat leeg als je er geen hebt) ").strip().lower()
    last_name = input("Wat is je achternaam? ").strip().title()
    while True:
        gender = input("Wat is je geslacht? (man/vrouw/anders): ").strip().lower()
        if gender in ("man", "vrouw", "anders"):
            break
        print("Ongeldige invoer, kies uit man,vrouw of anders")
    birthdate = check_age(input("Wat je geboortedatum? (dd-mm-yyyy) ").strip())
    initial_budget = float(input("Wat is je startbudget?: "))

    if infix:
        full_name = f"{first_name} {infix} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"

    salutation = determine_salutation(full_name, gender)
    balance = initial_budget - FIXED_COSTS

    show_welcome_message(initial_budget, balance, salutation)

    while True:
        show_main_menu()
        main_choice = int(input("Kies een optie: "))
        match main_choice:
            case 0:
                break
            case 1:
                show_games_menu()
                games_choice = int(input("Kies een spel: "))
                match games_choice:
                    case 0:
                        continue
                    case 1:
                        balance = play_fruitmachine(balance)
                    case 2:
                        balance = play_roulette(balance)
                    case 3:
                        balance = play_blackjack(balance)
                    case _:
                        print("Ongeldige invoer, probeer het opnieuw.")
            case 2:
                show_balance(balance)
            case 3:
                show_account(full_name, birthdate, salutation)
            case _:
                print("Ongeldige invoer, probeer het opnieuw.")

    print("")
    print(f"Eindsaldo: € {balance:.2f}")

main()