from dataclasses import dataclass

@dataclass
class User:
    naam: str
    id: int | None = None
    
@dataclass
class Categorie:
    naam: str
    id: int | None = None

@dataclass
class Rubriek:
    naam: str
    categorie_id: int
    id: int | None = None
    
@dataclass
class Uitgave:
    datum: str #YYYY-MM-DD
    bedrag: float
    omschrijving: str
    user_id: int
    rubriek_id: int
    id: int | None = None
    
    #beschrijving
    user_naam: str | None = None
    categorie_naam: str | None = None
    rubriek_naam: str | None = None

    def __str__(self):
        return (f"""
            {self.id:>3} | {self.datum} | {self.bedrag} euro | 
            {self.user_naam} | {self.categorie_naam} | {self.rubriek_naam}    
        """)
    