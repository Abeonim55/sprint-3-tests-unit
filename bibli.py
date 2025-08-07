# on définit une classe Livre, qui a 2 attributs
class Livre:
    def __init__(self, titre, auteur):
        self.titre = titre
        self.auteur = auteur

    def __eq__(self, other):
        return self.titre == other.titre and self.auteur == other.auteur

    def __repr__(self):
        return f"Livre({self.titre!r}, {self.auteur!r})"
    
# on définit une classe Bibliothèque, qui est une liste de Livres
class Bibliotheque:
    def __init__(self):
        self.liste_livres = [] # on initialise une liste vide

    def ajouter_livre(self, livre):
        self.liste_livres.append(livre)

    def supprimer_livre(self, titre):
        self.liste_livres = [livre for livre in self.liste_livres if livre.titre != titre]

    def lister_livres(self):
        return self.liste_livres

    def rechercher_livre_auteur(self, auteur):
        return [livre for livre in self.liste_livres if livre.auteur == auteur]

    def generation_stat(self):
        auteurs = set(livre.auteur for livre in self.liste_livres)
        return len(self.liste_livres), auteurs

