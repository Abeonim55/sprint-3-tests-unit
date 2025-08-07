import bibli

def test_ajouter_livre():
    b = bibli.Bibliotheque()
    livre = bibli.Livre("LOTR", "Tolkien")
    b.ajouter_livre(livre)
    assert b.lister_livres() == [livre]

def test_supprimer_livre():
    b = bibli.Bibliotheque()
    livre = bibli.Livre("LOTR", "Tolkien")
    b.ajouter_livre(livre)
    b.supprimer_livre("LOTR")
    assert  b.lister_livres() == []

def test_rechercher_livre_par_auteur():
    b = bibli.Bibliotheque()
    b.ajouter_livre(bibli.Livre("LOTR", "Tolkien"))
    b.ajouter_livre(bibli.Livre("Bilbo", "Tolkien"))
    b.ajouter_livre(bibli.Livre("Brave New World", "Huxley"))
    result = b.rechercher_livre_auteur("Tolkien")
    assert  [livre.titre for livre in result] == ["LOTR", "Bilbo"]

def test_generation_stat():
    b = bibli.Bibliotheque()
    b.ajouter_livre(bibli.Livre("LOTR", "Tolkien"))
    b.ajouter_livre(bibli.Livre("Bilbo", "Tolkien"))
    b.ajouter_livre(bibli.Livre("Brave New World", "Huxley"))
    stats = b.generation_stat()
    assert stats == (3, {"Tolkien", "Huxley"})
