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
        lines = mycursor.fetchall()
        
    return [User(id=r[0], naam=r[1]) for r in lines]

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
        lines = mycursor.fetchall()
        
    return [Categorie(id=r[0], naam=r[1]) for r in lines]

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
        query = "SELECT id, naam FROM rubrieks WHERE categorie_id = ? ORDER BY naam"
        parameters = (categorie_id,)
        mycursor.execute(query, parameters)
        lines = mycursor.fetchall()
        
    return lines
