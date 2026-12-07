import sqlite3

from gezinsbudget import database
from gezinsbudget.models import User, Categorie, Rubriek, Uitgave

def hoofd_menu():
    print("\n--- Gezinsbudget ---")
    print("1. Userlid toevoegen")
    print("2. Categorie toevoegen")
    print("3. Rubriek toevoegen")
    print("4. Uitgave toevoegen")
    print("5. Uitgave updaten")
    print("6. Uitgave verwijderen")
    print("5. Overzicht per maand")
    print("6. CSV overzicht per maand exporteren")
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
    gekozen = int(input(f"Kies {tabel} uit de lijst: ").strip())
    for item in items:
        if item.id == gekozen:
            return item
    raise ValueError("Ongeldig id")
    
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
            elif keuze == "0":
                break
            else:
                print("Ongeldige keuze")
                
        except (ValueError, sqlite3.Error, OSError) as err:
            print("Error: ", err)
            
def show_all_items(items, tabel):
    print(f"Lijst van {tabel}")
    for item in items:
        print(f" {item.id} {item.naam}")