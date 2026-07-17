# Importerar math modulen för att kunna använda pi.
import math

# Funktion för att beräkna en rektangels area med formeln bas * höjd
def rektangel():
    while True:
        try:
            bas = int(input("\nSkriv basen i cm: "))
            höjd = int(input("Skriv höjden i cm: "))
            print(f"Rektangels area är {bas * höjd}cm²\n")
            break
        except ValueError:
            print("Ogiltigt värde.")

# Funktion för att beräkna en cirkels area med formeln math.pi * radie ** 2
def cirkel():
    while True:
        try:
            radie = int(input("\nSkriv radien: "))
            print(f"Cirkelns area är {round(math.pi * radie ** 2, 1)}cm²\n")
            break
        except ValueError:
            print("Ogiltigt värde.")

# Funktion för att beräkna en triangels area med formeln bas * höjd / 2
def triangel():
    while True:
        try:
            bas = int(input("\nSkriv basen i cm: "))
            höjd = int(input("Skriv höjden i cm: "))
            print(f"Triangelns area är {bas * höjd / 2}cm²\n")
            break
        except ValueError:
            print("Ogiltigt värde.")

# Funktion för programmets huvudmeny.
# Frågar användaren vilken formel som ska beräkna och kör sedan respektive funktion.
def main():
    while True:
        choice = input("Välj en figur att beräkna arean för. Eller 'Q' för att avsluta. (rektangel, cirkel, triangel): ").lower()

        if choice == "rektangel":
            rektangel()
        elif choice == "cirkel":
            cirkel()
        elif choice == "triangel":
            triangel()
        elif choice == "q":
            print("Avslutar...")
            break
        else:
            print("\nOgiltigt val. Försök igen.")

main()