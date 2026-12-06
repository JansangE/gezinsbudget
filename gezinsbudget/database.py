import sqlite3
import os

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