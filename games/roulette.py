import random

COLOR_STAKE = 2
ODD_EVEN_STAKE = 1.5
GREEN_STAKE = 5
NUMBER_STAKE = 10

def show_roulette_options():
        print("Kies één van de volgende opties:")
        print ("1. Rood")
        print ("2. Zwart")
        print ("3. Even")
        print ("4. Oneven")
        print ("5. Groen")
        print ("6. Getal")
        print ("0. Stop")

def ask_for_bet(balance):
    while True:
        bet = float(input("Hoeveel wil je inzetten? € "))
        if bet <=0:   #zonder inzet niet te spelen
            print("Je inzet moet hoger zijn dan 0.")
            continue
        if bet > balance:
            #bij te laag saldo moet je niet door kunnen spelen
            print ("Je hebt niet genoeg saldo voor deze inzet")
            continue
        print("")
        return bet

def determine_win(roulette_choice, color, odd_even, spin, chosen_number):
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
        print("-" * 45)
        print("Casino de Gouden Driehoek -  Roulettetafel")
        print("-" * 45)
        show_roulette_options()
        roulette_choice = int(input("Kies je gok (0 om te stoppen): "))
        #aangepast naar roulette_choice om het visueel makkelijker te maken

        if roulette_choice == 0:
            print("")
            print(f"Eindsaldo: € {balance:.2f}")
            print("Bedankt voor het spelen, we zien je graag terug bij de roulettetafel!")
            break
        if roulette_choice not in (1, 2, 3, 4, 5, 6):
            print ("Ongeldige keuze, probeer opnieuw")
            continue

        # voor de bonus ingevoegd, bij zes zou namelijk wel een getal ingevoerd moeten worden
        chosen_number = -1
        if roulette_choice == 6:
            chosen_number = int(input("Op welk getal wil je inzetten (0 t/m 36) "))
            if chosen_number < 0 or chosen_number > 36:
                print("Kies een getal van 0 t/m 36")
                continue
        print("")

        bet = ask_for_bet(balance)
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

        print(f"De bal valt op {color} ({spin}).")
        print("")
        if win:
            payout = bet * multiplier #payout toegevoegd als variabele wegens de bonus, hierbij moet de multiplier goed doorrekenen
            balance += payout
            print (f"Je wint € {payout - bet:.2f}") #.2f voor 2 decimalen #payout - bet anders is het niet de echte winst
        else:
            print (f"Je verliest € {bet:.2f}") #.2f voor 2 decimalen

        print(f"Nieuw Saldo: € {balance:.2f}") #.2f voor 2 decimalen
        print ("")

    return balance

#play_roulette(100)
#deze gebruikt om te testen in de file