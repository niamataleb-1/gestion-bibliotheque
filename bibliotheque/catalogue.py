class Bibliotheque:
    """Catalogue de livres."""

    def __init__(self):
        self._livres = []

    def ajouter(self, livre):
        self._livres.append(livre)

    def rechercher_par_isbn(self, isbn):
        for livre in self._livres:
            if livre.isbn == isbn:
                return livre
        return None

    def rechercher_par_auteur(self, auteur):
        return [
            livre for livre in self._livres
            if livre.auteur.lower() == auteur.lower()
        ]

    @property
    def livres(self):
        return list(self._livres)

    def __len__(self):
        return len(self._livres)

    def rechercher_par_titre(self, mot):
        mot = mot.lower()
        return [
            livre for livre in self._livres
            if mot in livre.titre.lower()
        ]

    def livres_disponibles(self):
        return [livre for livre in self._livres if livre.disponible]

    def nombre_disponibles(self):
        return len(self.livres_disponibles())

    def nombre_empruntes(self):
        return len(self._livres) - self.nombre_disponibles()

    def trier_par_titre(self, inverse=False):
        return sorted(
            self._livres,
            key=lambda livre: livre.titre,
            reverse=inverse
        )

    def supprimer(self, isbn):
        livre = self.rechercher_par_isbn(isbn)

        if livre is None:
            return False

        self._livres.remove(livre)
        return True
