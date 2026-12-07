try:
    import settings
except ImportError:
    raise SystemExit("settings.py niet gevonden. Kopieer settings.exemple naar settings.py")
    
from gezinsbudget import database, menu

def main():
    database.maak_tabellen(settings.DB_PAD)
    menu.start(settings.DB_PAD, settings.RAPPORT_MAP)
    
if __name__ == "__main__":
    main()