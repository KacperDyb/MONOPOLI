# Skróty pól w Monopoly (np. START, WIĘZIENIE, DW_GDANSK, PARKING, IDŹ_DO_WIĘZIENIA, itp.)
# "     " - puste pole w środku planszy dla zachowania równych odstępów (5 spacji)

board = [
    # Wiersz 0 (GÓRA PLANSZY - od lewej do prawej)
    ["BEZP ", "POZ 1", "POZ 2", "SZANSA", "POZ 3", "IDŹ_W"],
    
    # Wiersz 1 (Boki)
    ["KRA 3", "     ", "     ", "     ", "     ", "GDA 1"],
    
    # Wiersz 2 (Boki)
    ["KRA 2", "     ", "     ", "     ", "     ", "GDA 2"],
    
    # Wiersz 3 (Boki)
    ["SZANS", "     ", "     ", "     ", "     ", "KASA "],
    
    # Wiersz 4 (Boki)
    ["KRA 1", "     ", "     ", "     ", "     ", "GDA 3"],
    
    # Wiersz 5 (DÓŁ PLANSZY - od lewej do prawej)
    ["WIĘZ ", "WRO 3", "WRO 2", "KASA ", "WRO 1", "START"]
]

# Drukowanie planszy Monopoly krok po kroku z ramkami:
print("\n=== PLANSZA MONOPOLY ===")
print("+-------+-------+-------+-------+-------+-------+")

# Wiersz 0
print(f"| {board[0][0]} | {board[0][1]} | {board[0][2]} | {board[0][3]} | {board[0][4]} | {board[0][5]} |")
print("+-------+-------+-------+-------+-------+-------+")

# Wiersz 1
print(f"| {board[1][0]} | {board[1][1]}   {board[1][2]}   {board[1][3]}   {board[1][4]} | {board[1][5]} |")
print("+-------+                               +-------+")

# Wiersz 2
print(f"| {board[2][0]} | {board[2][1]}   {board[2][2]}   {board[2][3]}   {board[2][4]} | {board[2][5]} |")
print("+-------+                               +-------+")

# Wiersz 3
print(f"| {board[3][0]} | {board[3][1]}   {board[3][2]}   {board[3][3]}   {board[3][4]} | {board[3][5]} |")
print("+-------+                               +-------+")

# Wiersz 4
print(f"| {board[4][0]} | {board[4][1]}   {board[4][2]}   {board[4][3]}   {board[4][4]} | {board[4][5]} |")
print("+-------+-------+-------+-------+-------+-------+")

# Wiersz 5
print(f"| {board[5][0]} | {board[5][1]} | {board[5][2]} | {board[5][3]} | {board[5][4]} | {board[5][5]} |")
print("+-------+-------+-------+-------+-------+-------+")
print()

# Zatrzymanie programu
input("Żeby zamknąć, naciśnij ENTER...")