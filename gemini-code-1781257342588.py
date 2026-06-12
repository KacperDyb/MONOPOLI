import random
import time

def rzuc_kostka():
    """
    Funkcja losuje liczbę od 1 do 6, wyświetla animację 
    oraz tekstowy wygląd kostki, a na koniec zwraca wylosowaną wartość.
    """
    print("\nKostka się toczy...")
    time.sleep(0.8) # Krótka przerwa dla budowania napięcia
    
    wynik = random.randint(1, 6) # Losowanie liczby od 1 do 6
    
    # Słownik z tekstowym wyglądem ścianek kostki
    scianki = {
        1: "+-----+\n|     |\n|  * |\n|     |\n+-----+",
        2: "+-----+\n| * |\n|     |\n|   * |\n+-----+",
        3: "+-----+\n| * |\n|  * |\n|   * |\n+-----+",
        4: "+-----+\n| * * |\n|     |\n| * * |\n+-----+",
        5: "+-----+\n| * * |\n|  * |\n| * * |\n+-----+",
        6: "+-----+\n| * * |\n| * * |\n| * * |\n+-----+"
    }
    
    # Wyświetlamy grafikę wylosowanej kostki
    print(scianki[wynik])
    print(f"Wyrzucono: {wynik} oczek!\n")
    
    return wynik # Zwracamy wynik, aby móc przesunąć pionek o tyle pól


# --- PRZYKŁAD UŻYCIA W GRZE ---
# Wywołujemy funkcję i zapisujemy wynik do zmiennej "ruch"
ruch = rzuc_kostka()

# Tutaj program czeka na Enter przed zamknięciem
input("Naciśnij ENTER, aby zakończyć...")