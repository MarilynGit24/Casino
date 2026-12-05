DIVIDER_LINE = 45
CASINO_NAME = "Casino de Gouden Driehoek"

def ask_for_bet(balance):
    """"vraagt de speler om een inzet"""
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

