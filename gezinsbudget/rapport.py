import csv
import os

from gezinsbudget import database

def export_maand_csv(pad, jaar, maand, map_pad):
    uitgaven = database.all_uitgave_per_maand(pad, jaar, maand)
    
    if not os.path.exists(map_pad):
        os.makedirs(map_pad)
    bestand_pad = os.path.join(map_pad, f"uitgaven_{jaar}_{maand}.csv")
    
    with open(bestand_pad, "w", newline="", encoding="utf-8") as bestand:
        write = csv.writer(bestand, delimiter=";")
        write.writerow(["Datum", "Bedrag", "Omschrijving", "User", "Categorie", "Rubriek"])
        totaal = 0
        for u in uitgaven:
            write.writerow([u.datum, u.bedrag, u.omschrijving, u.user_naam, u.categorie_naam, u.rubriek_naam])
            totaal += u.bedrag
            
        write.writerow([])
        write.writerow(["TOTAAL", f"{totaal:.2f}" ])
    
    return bestand_pad