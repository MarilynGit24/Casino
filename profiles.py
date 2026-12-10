from games.repeat import DIVIDER_LINE, CASINO_NAME

MIN_AGE = 18

players = dict()
current_player = None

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
    played_games = get_current_profile()['Gespeelde spellen']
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

def check_age(birthdate):
    """"Controle of de speler minstens 18 jaar oud is"""
    age = calculate_age(birthdate)
    if age < MIN_AGE:
        print(f"Je bent jonger dan {MIN_AGE} en mag niet spelen")
        return exit(1)
    else:
        return birthdate

###Nieuwe profielen functies#####

def create_profile(full_name, birthdate, gender, balance):
    """Creatie van een profiel"""
    return {
        "Naam": full_name,
        "Geboortedatum": birthdate,
        "Gender": gender,
        "Saldo": balance,
        "Gespeelde spellen": {},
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
        if full_name in players:
            print("Dit account bestaat al. Je kunt via het menu wisselen naar dit account")
            return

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

        #salutation = determine_salutation(full_name, gender) weet niet zeker of deze hier van toepassing is
        balance = initial_budget - fixed_costs
        players[full_name] = create_profile(full_name, birthdate, gender, balance)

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
        salutation = determine_salutation(current_player, profile["gender"])
        balance = profile['saldo']
        print("-" * DIVIDER_LINE)
        print(f"{CASINO_NAME}")
        print("-" * DIVIDER_LINE)
        print(f"Welkom terug, {salutation}")
        print("")
        print(f"{'Saldo:':<15}€ {balance:>4.2f} ")
        print("")
    else:
        create_account(fixed_costs, full_name)

        profile = players[current_player]
        balance = profile[saldo]
        initial_budget = balance + fixed_costs
        salutation = determine_salutation(current_player, profile['gender'])
        if balance > 0:
            entrance_conclusion = "Je hebt nog genoeg budget voor toegang tot het casino"
        else:
            entrance_conclusion = "Je hebt niet voldoende budget voor toegang tot het casino"

        print("-" * DIVIDER_LINE)
        print(f"{CASINO_NAME}")
        print("-" * DIVIDER_LINE)
        print(f"Welkom, {salutation}")
        print("")
        print(f"{'Startbudget:':<15}€ {initial_budget:>4.2f} ")
        print(f"{'Vaste kosten:':<15}€ {FIXED_COSTS:>4.2f} ")
        print(f"{'Saldo:':<15}€ {balance:>4.2f} ")
        # .2 Notatie gebruikt om twee decimalen achter de punt te laten zien (google is your best friend)
        print("")
        print(entrance_conclusion)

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

    print("Dit account bestaat niet")
    return False

def show_account():
    """Hier kun je de informatie vinden van de speler"""
    profile = get_current_profile()
    print("-" * DIVIDER_LINE)
    print(f"{CASINO_NAME} - Account")
    print("_" * DIVIDER_LINE)
    print(f"Naam: {current_player}")
    print(f"Saldo: € {profile['saldo']:.2f}")
    print(f"Gespeelde spellen: {profile['gespeelde_spellen']}")
    print(f"Beschikbare spelers: {list(players.keys())}")

def remove_account():
    global current_player

    player_remove = input ("Welk account wil je verwijderen?").capitalize()

    if player_remove in players:
        if len(players) == 1:
            print("Het laatste account mag niet verwijderd worden.")
            return False
        del players[player_remove]
        if current_player == player_remove:
            current_player = list(players.keys())[0]
        return True

    print("Dit account bestaat niet")
    return False

def show_all_players():
    """Laat alle accounts zien"""
    print("-" * DIVIDER_LINE)
    print(f"Overzicht van alle spelers")
    print("-" * DIVIDER_LINE)
    for full_name, profile in players.items():
        print(f"{full_name}: Saldo € {profile['saldo']:.2f}")