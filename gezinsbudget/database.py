import sqlite3
import os
from gezinsbudget.models import User, Categorie, Rubriek, Uitgave

def verbind(pad):
    dbconnectie  = sqlite3.connect(pad)
    dbconnectie.execute("PRAGMA foreign_keys = ON")
    return dbconnectie

def maak_tabellen(pad):
    map_pad = os.path.dirname(pad)
    if map_pad and not os.path.exists(map_pad):
        os.makedirs(map_pad)
    with verbind(pad) as dbconnectie:
        dbconnectie.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                naam TEXT NOT NULL UNIQUE
            );
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                naam TEXT NOT NULL UNIQUE
            );
            CREATE TABLE IF NOT EXISTS rubrieks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                naam TEXT NOT NULL,
                categorie_id INTEGER NOT NULL REFERENCES categories(id)
            );
            CREATE TABLE IF NOT EXISTS uitgaven (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                datum TEXT NOT NULL,
                bedrag REAL NOT NULL CHECK  (bedrag > 0),
                omschrijving TEXT,
                user_id INTEGER NOT NULL REFERENCES users(id),
                rubriek_id INTEGER NOT NULL REFERENCES rubrieks(id)
            );
                                  
                                  
        """)
        dbconnectie.commit()
        
def add_user(pad, user):
    with verbind(pad) as dbconnectie:
        mycursor = dbconnectie.cursor()
        query = "INSERT INTO users (naam) VALUES (?)"
        parameters = (user.naam,)
        mycursor.execute(query,parameters)
        dbconnectie.commit()
        user.id = mycursor.lastrowid
        
    return user

def all_users(pad):
    with verbind(pad) as dbconnectie:
        mycursor = dbconnectie.cursor()
        query = "SELECT id, naam FROM users ORDER BY naam"
        mycursor.execute(query)
        results = mycursor.fetchall()
        
    return [User(id = r[0], naam = r[1]) for r in results]

def add_categorie(pad, categorie):
    with verbind(pad) as dbconnectie:
        mycursor = dbconnectie.cursor()
        query = "INSERT INTO categories (naam) VALUES (?)"
        parameters = (categorie.naam,)
        mycursor.execute(query,parameters)
        dbconnectie.commit()
        categorie.id = mycursor.lastrowid
        
    return categorie

def all_categories(pad):
    with verbind(pad) as dbconnectie:
        mycursor = dbconnectie.cursor()
        query = "SELECT id, naam FROM categories ORDER BY naam"
        mycursor.execute(query)
        results = mycursor.fetchall()
        
    return [Categorie(id = r[0], naam = r[1]) for r in results]

def add_rubriek(pad, rubriek):
    with verbind(pad) as dbconnectie:
        mycursor = dbconnectie.cursor()
        query = "INSERT INTO rubrieks (naam, categorie_id) VALUES (?, ?)"
        parameters = (rubriek.naam,rubriek.categorie_id)
        mycursor.execute(query,parameters)
        dbconnectie.commit()
        rubriek.id = mycursor.lastrowid
        
    return rubriek

def all_rubrieks_by_categorie(pad, categorie_id):
    with verbind(pad) as dbconnectie:
        mycursor = dbconnectie.cursor()
        query = "SELECT id, naam, categorie_id FROM rubrieks WHERE categorie_id = ? ORDER BY naam"
        parameters = (categorie_id,)
        mycursor.execute(query, parameters)
        results = mycursor.fetchall()
        
    return [Rubriek(id = r[0], naam = r[1], categorie_id = r[2]) for r in results]

def add_uitgave(pad, uitgave):
    with verbind(pad) as dbconnectie:
        mycursor = dbconnectie.cursor()
        query = """
            INSERT INTO uitgaven (datum, bedrag, omschrijving, user_id, rubriek_id) 
            VALUES (?, ?, ?, ?, ?)
            """
        parameters = (uitgave.datum, uitgave.bedrag, uitgave.omschrijving, uitgave.user_id, uitgave.rubriek_id)
        mycursor.execute(query,parameters)
        dbconnectie.commit()
        uitgave.id = mycursor.lastrowid
        
    return uitgave

def all_uitgave_per_maand(pad, jaar, maand):
    with verbind(pad) as dbconnectie:       
        mycursor = dbconnectie.cursor()
        query = """
            SELECT u.datum, u.bedrag, u.omschrijving, us.naam, c.naam, r.naam, u.id, u.user_id, u.rubriek_id
            FROM uitgaven u 
                JOIN rubrieks r ON r.id = u.rubriek_id
                JOIN categories c ON c.id = r.categorie_id
                JOIN users us ON us.id = u.user_id
            WHERE strftime('%Y', u.datum) = ? AND strftime('%m', u.datum) = ?
            ORDER BY u.datum
            """
        parameters = (jaar,maand)  
        mycursor.execute(query, parameters)
        results = mycursor.fetchall()
        
    return [Uitgave(datum = r[0], 
                    bedrag = r[1], 
                    omschrijving = r[2], 
                    user_naam = r[3], 
                    categorie_naam = r[4], 
                    rubriek_naam = r[5],
                    id = r[6],
                    user_id = r[7],
                    rubriek_id = r[8]
                    ) for r in results]

def update_uitgave(pad, uitgave_id, bedrag):
    with verbind(pad) as dbconnectie:       
        mycursor = dbconnectie.cursor()
        query = """
            UPDATE uitgaven SET bedrag = ?
            WHERE id = ?
            """
        parameters = (bedrag, uitgave_id)
        mycursor.execute(query, parameters)
        dbconnectie.commit()
        if mycursor.rowcount == 0:
            return f"Uitgave id {uitgave_id} ongeldig of niet bestaat"
        else:
            return f"Uitgave id {uitgave_id} is succesvol geupdatet"

def delete_uitgave(pad, uitgave_id):
    with verbind(pad) as dbconnectie:       
        mycursor = dbconnectie.cursor()
        query = """
            DELETE FROM uitgaven
            WHERE id = ?
            """
        parameters = (uitgave_id,)
        mycursor.execute(query, parameters)
        dbconnectie.commit()
        if mycursor.rowcount == 0:
            return f"Uitgave id {uitgave_id} ongeldig of niet bestaat"
        else:
            return f"Uitgave id {uitgave_id} is succesvol verwijderd"
    