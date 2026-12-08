import sqlite3
import datetime as dt

from gezinsbudget import database, rapport
from gezinsbudget.models import User, Categorie, Rubriek, Uitgave

def hoofd_menu():
    print("\n--- Gezinsbudget ---")
    print("1. Userlid toevoegen")
    print("2. Categorie toevoegen")
    print("3. Rubriek toevoegen")
    print("4. Uitgave toevoegen")
    print("5. Uitgave updaten")
    print("6. Uitgave verwijderen")
    print("7. Overzicht per maand")
    print("8. CSV overzicht per maand exporteren")
    print("0. Stoppen")
    
    return input("Keuze: ").strip()

def input_melding(vraag):
    tekst = input(vraag).strip()
    if not tekst:
        raise ValueError("Input mag niet leeg zijn")
    return tekst

def kies_uit_items(items, tabel):
    if not items:
        raise ValueError("Er is nog geen item om uit te kiezen")
    show_all_items(items, tabel)
    gekozen = int(input(f"Kies id van {tabel} uit de lijst: ").strip())
    for item in items:
        if item.id == gekozen:
            return item
    raise ValueError("Ongeldig id")
    
def show_all_items(items, tabel):
    if items:
        print(f"Lijst van {tabel}")
        for item in items:
            if tabel == "Uitgave":
                print(f" {item.id} {item.datum} {item.omschrijving} {item.bedrag}")
            else:
                print(f" {item.id} {item.naam}")
        
def input_bedrag():
    bedrag = float(input("Bedrag: "))
    if bedrag <= 0:
        raise ValueError("Bedrag moet groter dan 0 zijn")
    return bedrag

def input_jaar_maand():
    jaar = int(input("Jaar(JJJJ): "))
    maand = int(input("Maand(1-12): "))
    if 1 < maand > 12 :
        raise ValueError("Maand moet tussen 1 en 12 liggen")
    return str(jaar), str(maand)
    
def start(pad, rapportmap):
    while True:
        keuze = hoofd_menu()
        try:
            if keuze == "1":
                users = database.all_users(pad)
                show_all_items(users, "Users")
                naam = input_melding("User naam: ")
                user = database.add_user(pad, User(naam))
                print(f"User {user.naam} toegevoegd")
            elif keuze == "2":
                categories = database.all_categories(pad)
                show_all_items(categories, "Categories")
                naam = input_melding("Categorie naam: ")
                categorie = database.add_categorie(pad, Categorie(naam))
                print(f"Categorie {categorie.naam} toegevoegd")
            elif keuze == "3":
                categories = database.all_categories(pad)
                categorie = kies_uit_items(categories, "Categorie")
                categories = database.all_rubrieks_by_categorie(pad, categorie.id)
                show_all_items(categories, f"Rubrieks van Categorie: {categorie.naam}")
                naam = input_melding("Rubriek naam: ")
                rubriek = database.add_rubriek(pad, Rubriek(naam, categorie.id))
                print(f"Rubriek {rubriek.naam} is toegevoegd")
            elif keuze == "4":
                users = database.all_users(pad)
                user = kies_uit_items(users, "User")
                categories = database.all_categories(pad)
                categorie = kies_uit_items(categories, "Categorie")
                rubrieks = database.all_rubrieks_by_categorie(pad, categorie.id)
                rubriek = kies_uit_items(rubrieks, "Rubriek")
                datum = input_melding("Datum (JJJJ-MM-DD): ")
                dt.date.fromisoformat(datum)
                omschrijving = input_melding("Omschrijving: ")
                bedrag = input_bedrag()
                uitgave = database.add_uitgave(pad, Uitgave(datum,bedrag,omschrijving,user.id,rubriek.id))
                print(f"Uitgave is toegevoegd {uitgave}")
            elif keuze == "5":
                jaar,maand = input_jaar_maand()
                uitgaven_maand = database.all_uitgave_per_maand(pad, jaar, maand)
                uitgave = kies_uit_items(uitgaven_maand, "Uitgave")
                bedrag = input_bedrag()
                result = database.update_uitgave(pad, uitgave.id, bedrag)
                if result == 0:
                    print(f"Uitgave id {uitgave.id} ongeldig of niet bestaat")
                else:
                    print(f"Uitgave id {uitgave.id} is succesvol geupdatet")    
            elif keuze == "6":
                jaar,maand = input_jaar_maand()
                uitgaven_maand = database.all_uitgave_per_maand(pad, jaar, maand)
                uitgave = kies_uit_items(uitgaven_maand, "Uitgave")
                result = database.delete_uitgave(pad, uitgave.id)
                if result == 0:
                    print(f"Uitgave id {uitgave.id} ongeldig of niet bestaat")
                else:
                    print(f"Uitgave id {uitgave.id} is succesvol verwijderd")
            elif keuze == "7":
                jaar,maand = input_jaar_maand()
                uitgaven_maand = database.all_uitgave_per_maand(pad, jaar, maand)
                show_all_items(uitgaven_maand, "Uitgave")
            elif keuze == "8":
                jaar,maand = input_jaar_maand()
                export_csv = rapport.export_maand_csv(pad, jaar, maand, rapportmap)
                print(f"Rapport is opgeslagen in {export_csv}")
            elif keuze == "0":
                break
            else:
                print("Ongeldige keuze")
                
        except (ValueError, sqlite3.Error, OSError) as err:
            print("Error: ", err)
            