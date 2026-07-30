# Importerar math modulen för att kunna använda pi.
import math

# Funktion för att beräkna en rektangels area.
def rektangel(bas, höjd):
    return bas * höjd


# Funktion för att beräkna en cirkels area med formeln math.pi * radie ** 2
def cirkel(radie):
    return round(math.pi * radie ** 2, 1)

# Funktion för att beräkna en triangels area med formeln bas * höjd / 2
def triangel(bas, höjd):
    return bas * höjd / 2

# Funktion för programmets huvudmeny.
# Frågar användaren vilken formel som ska beräkna, sedan bas och höjd eller radie som sedan används i respektive funktion för beräkning.
def main():
    while True:
        try:
            choice = input("Välj en figur att beräkna arean för. Eller 'Q' för att avsluta. (rektangel, cirkel, triangel): ").lower()

            if choice == "rektangel":
                bas = float(input("Skriv rektangels bas i cm: "))
                höjd = float(input("Skriv rektangels höjd i cm: "))
                if bas < 0 or höjd < 0:
                    print("\nOgiltig input (Negativt tal).\n")
                else:
                    print(f"Rektangels area är {rektangel(bas, höjd)} cm²")

            elif choice == "cirkel":
                radie = float(input("Skriv cirkelns radie i cm: "))
                if radie < 0:
                    print("\nOgiltig input (Negativt tal).\n")
                else:
                    print(f"Cirkelns area är {cirkel(radie)} cm²")

            elif choice == "triangel":
                bas = float(input("Skriv triangelns bas i cm: "))
                höjd = float(input("Skriv triangelns höjd i cm: "))
                if bas < 0 or höjd < 0:
                    print("\nOgiltig input (Negativt tal).\n")
                else:
                    print(f"Triangelns area är {triangel(bas, höjd)} cm²")

            elif choice == "q":
                print("Avslutar...")
                break
            else:
                print("\nOgiltigt val. Försök igen.\n")
        except ValueError:
            print("\nOgiltigt värde, försök igen.\n")

if __name__ == "__main__":
    main()