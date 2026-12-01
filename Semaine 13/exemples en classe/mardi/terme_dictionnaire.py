import csv

class TermeDictionnaire:
    def __init__(self, terme: str, domaine: str, defenition: str, equivalent_angalis: str):
        self.terme = terme
        self.domaine = domaine
        self.defenition = defenition
        self.eqivalent_anglais = equivalent_angalis

    def __repr__(self):
        return f"[{self.terme}, {self.eqivalent_anglais}"