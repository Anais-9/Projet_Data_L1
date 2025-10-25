import csv
import sys
import unittest
"""
pour lancer le fichier normaliser_donnees il faut aller dans le shell et taper:
python3 normaliser_donnees.py

Si on veux lancer le fichier .py avec en argument trancport.csv il faut aller dans
le shell et taper:
python3 normaliser_donnees.py transpot.csv
"""
"""
Cette fonction va transformer la liste de liste de lignes obtenu grâce à 
chemin_fichier_csv en une liste de liste
de colonnes.
"""
"""
Cette fonction récupère en entrée une liste de liste et change les éléments de sous 
listes dans la liste de liste en les échangeant de place.

Paramètre(s) :
    liste (list): Une liste de listes (matrice) à pivoter.

Résultat :
    liste_renvoi (list) : La matrice pivotée, où les colonnes deviennent les 
    lignes et vice versa.
"""


def rotation(liste):
  liste_renvoie = []  #liste qui va etre renvoyé

  for i in range(len(liste[0])):  #i va aller de 0 à nombre d'entete-1
    """on créé le nombre de sous listes selon le nombre de colonnes"""
    liste_renvoie.append([])
    """j va aller de 0 à nb de sous listes de liste, afin d'aller chercher les elements 
    de chaque colonne"""
    for j in range(len(liste)):
      """on ajoute les elements de la colonne dans la sous liste creer au-dessus"""
      liste_renvoie[i].append(liste[j][i])

  return liste_renvoie


"""
Cette fonction récupère en entrée une liste de liste et un entete pour récupérer 
la colonne voulue.

Paramètre(s) :
    liste (list): Une liste de listes (matrice) à parcourir.
    entete (str): Le nom de la colonne à récupérer.

Résultat :
    La colonne voulue trouvée dans la liste de liste.
"""


def colonne(liste, entete):
  for i in range(len(liste)):
    #on compare toutes les entetes avec celle que l'on cherche
    if liste[i][0] == entete:
      return liste[i]  # une fois trouve on la renvoie
  return []


"""
Cette fonction récupère en entrée une liste de liste et un entete pour récupérer 
chaque colonne voulue.

Paramètre(s) :
    liste (list): Une liste de listes (matrice) à parcourir.
    entete (list): Le nom de la colonne à récupérer.

Résultat :
    Les colonnes voulues trouvées dans la liste de liste renvoyées en liste de liste.
"""


def plusieurs_colonnes(liste, entete):
  liste_renvoie = []

  #utilise la fonction colonne au dessus pour aller chercher une a une toutes les
  #colonnes demandees
  for i in range(len(entete)):
    liste_renvoie.append(colonne(liste, entete[i]))

  return liste_renvoie


"""
Cette fonction supprime les doublons dans la colonne en entrée.

Paramètre(s) :
    colonne (list): Liste de liste dans laquelle seront supprimé les doublons.

Résultat :
    Renvoie la liste entrée en paramètre sans les doublons.
"""


def doublons(colonne):
  liste_renvoie = []
  for i in range(len(colonne)):
    if colonne[i] == '':
      continue
    elif colonne[i] not in liste_renvoie:
      #si l'element colonne[i] nest pas dans la liste a renvoyer
      if colonne[i].upper() not in liste_renvoie:
        #met en majuscule pour eviter les doublons
        liste_renvoie.append(colonne[i])
  return liste_renvoie


"""
Cette fonction récupère une liste sans doublons dans une liste.

Paramètre(s) :
    liste (list): Liste de liste dans laquelle seront supprimé les doublons.

Résultat :
    Renvoie la liste entrée en paramètre sans les doublons.
"""


def supprime_doublons(liste):

  renvoie_liste = [
  ]  #creation d'une liste pour reccuperer les éléments sans doublons
  for i in range(len(liste)):
    renvoie_liste.append(doublons(liste[i]))
    #ajoute les éléments sans doublons dans la liste renvoie_liste
  return renvoie_liste


"""
Cette fonction prend un fichier en entrée et écrit les colonnes communes et 
code_commune dans un nouveau fichier.

Paramètre(s) :
    chemin_fichier_csv (str): Fichier csv.

Résultat :
    Ecrit dans le fichier communes.csv les colonnes commune et code_commune.
"""


def communes(chemin_fichier_csv):

  fichier = open(chemin_fichier_csv, 'r', newline='', encoding='utf-8-sig')
  #Ouvre le fichier en mode lecture

  communes = open('communes.csv', 'w')  #Ouvre le fichier en mode écriture
  writer_communes = csv.writer(communes, delimiter=';')
  #Crée une variable writer qui peut écrire des lignes dans le fichier CSV

  reader = csv.reader(fichier,
                      delimiter=';')  #lit les lignes du fichier et les renvoie
  #sous forme de liste
  liste = list(reader)

  liste = rotation(
      liste)  # on effectue une rotation pour avoir des listes de liste de
  #colonnes

  liste = plusieurs_colonnes(liste, ['Code commune', 'commune'])
  # on recupere les colonnes qui nous intéresse

  liste = supprime_doublons(liste)  #on supprimer les doublons de cette liste

  liste = rotation(liste)
  # on remet les liste de liste en ligne pour etre bien ecrit dans le fichier csv

  writer_communes.writerows(liste)  #on ecrit la liste dans le fichier csv

  return



"""
Cette fonction prend un fichier en entrée et écrit les colonnes type et 
code_type dans un nouveau fichier.

Paramètre(s) :
    chemin_fichier_csv (str): Fichier csv.

Résultat :
    Ecrit dans le fichier type_transport.csv les colonnes type et code_type.
"""


def type_transport(chemin_fichier_csv):
  fichier = open(chemin_fichier_csv, 'r', newline='', encoding='utf-8-sig')
  #Ouvre le fichier en mode lecture

  type_transport = open('type_transport.csv', 'w')
  #Ouvre le fichier en mode écriture
  writer_type_transport = csv.writer(type_transport, delimiter=';')
  #Crée une variable writer qui peut écrire des lignes dans le fichier CSV

  reader = csv.reader(fichier, delimiter=';')
  #lit les lignes du fichier et les renvoie sous forme de liste
  liste = list(reader)

  liste = rotation(liste)
  # on effectue une rotation pour avoir des listes de liste de colonnes

  liste = plusieurs_colonnes(liste, ['Code type', 'type'])
  # on recupere les colonnes qui nous intéresse

  liste = supprime_doublons(liste)  #on supprimer les doublons de cette liste

  liste = rotation(liste)
  # on remet les liste de liste en ligne pour etre bien ecrit dans le fichier csv

  writer_type_transport.writerows(
      liste)  #on ecrit la liste dans le fichier csv

  return




"""
Cette fonction prend un fichier en entrée et écrit les colonnes Code type, 
Code commun, Geo Point, Geo Shape, infobulle, nom, ligne, en_service,
couvert , etiquette, num_station, nb_bornettes, 
rue, mot_directeur,no, locations_2016 et nb_places.

Paramètre(s) :
    chemin_fichier_csv (str): Fichier csv.

Résultat :
    Ecrit dans le fichier effectifs.csv les colonnes citées au-dessus.
"""


def effectifs(chemin_fichier_csv):
  fichier = open(chemin_fichier_csv, 'r', newline='', encoding='utf-8-sig')
  #Ouvre le fichier en mode lecture

  effectif = open('effectifs.csv', 'w', newline='', encoding='utf-8-sig')
  #Ouvre le fichier en mode écriture

  writer_effectif = csv.writer(effectif, delimiter=';')
  #Crée une variable writer qui peut écrire des lignes dans le fichier CSV

  reader = csv.reader(fichier, delimiter=';')
  #lit les lignes du fichier et les renvoie sous forme de liste
  liste = list(reader)

  liste = rotation(liste)
  #on effectue une rotation pour avoir des listes de liste de colonnes

  liste = plusieurs_colonnes(liste, [
      'Code type', 'Code commune', 'Geo Point', 'Geo Shape', 'infobulle',
      'nom', 'ligne', 'en_service', 'couvert', 'etiquette', 'num_station',
      'nb_bornettes', 'rue', 'mot_directeur', 'no', 'locations_2016',
      'nb_places'
  ])
  # on recupere les colonnes qui nous intéresse

  liste = rotation(liste)
  # on remet les liste de liste en ligne pour etre bien ecrit dans le fichier csv

  writer_effectif.writerows(liste)  #on ecrit la liste dans le fichier csv

  return





class Test(unittest.TestCase):
  """
  FONCTION ROTATION
  """

  def test_rotation_base(self):
    #Teste de la fonction rotation avec une liste de liste ordinaire
    liste = [['A', 'B', 'C'], ['1', '2', '3'], ['4', '5', '6']]
    attendu = [['A', '1', '4'], ['B', '2', '5'], ['C', '3', '6']]
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

  def test_rotatione_valeur_vide(self):
    #Teste de la fonction rotation avec une liste de liste avec un element vide
    liste = [['A', 'B', 'C'], ['1', '', '3'], ['4', '5', '6']]
    attendu = [['A', '1', '4'], ['B', '', '5'], ['C', '3', '6']]
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

    #Teste de la fonction rotation avec une liste de liste avec un element manquant
    liste = [['A', 'B', 'C'], ['1', '2', '3'], ['4', '5', '6'], ['', '', '']]
    attendu = [['A', '1', '4', ''], ['B', '2', '5', ''], ['C', '3', '6', '']]
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

  def test_rotation_nul(self):
    #Teste de la fonction rotation avec une liste de liste avec un element vide
    liste = [['A', 'B', 'C'], ['1', None, '3'], ['4', '5', '6']]
    attendu = [['A', '1', '4'], ['B', None, '5'], ['C', '3', '6']]
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

  def test_rotation_double(self):
    #Teste de la fonction rotation avec une liste de liste avec deux éléments pareil
    liste = [['A', 'B', 'C'], ['1', '2', '3'], ['A', '5', '6']]
    attendu = [['A', '1', 'A'], ['B', '2', '5'], ['C', '3', '6']]
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

  def test_rotation_vide(self):
    #Teste de la fonction rotation avec une liste vide
    liste = [[]]
    attendu = []
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

    #Teste de la fonction rotation avec une liste vide
    liste = [[], []]
    attendu = []
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

  def test_rotation_simple(self):
    #Teste de la fonction rotation avec une liste simple d'une seule valeur
    liste = [['1']]
    attendu = [['1']]
    self.assertEqual(rotation(liste), attendu, "Erreur rotation")

  def test_rotation_liste_plusieurs_valeurs(self):
    # Teste de la fonction rotation avec une liste contenant plusieurs valeurs.
    liste = [['1', '2', '3', '4', '5']]
    attendue = [['1'], ['2'], ['3'], ['4'], ['5']]
    self.assertEqual(rotation(liste), attendue, "Erreur rotation")

  """
  FONCTION COLONNE
  """

  def test_colonne_valide(self):
    #Teste la fonction colonne avec une liste existante et un entete valide
    liste = [['A', '7', '8'], ['B', '2', '3'], ['C', '5', '6']]
    entete = 'A'
    attendu = ['A', '7', '8']
    self.assertEqual(colonne(liste, entete), attendu, "Erreur colonne")

  def test_colonne_invalide(self):
    #Teste la fonction colonne avec une liste existante et un entete invalide
    liste = [['A', '7', '8'], ['B', '2', '3'], ['C', '5', '6']]
    entete = 'D'
    attendu = []
    self.assertEqual(colonne(liste, entete), attendu, "Erreur colonne")

  def test_colonne_vide(self):
    #Teste de la fonction colonne avec une liste vide
    liste = []
    entete = 'A'
    attendu = []
    self.assertEqual(colonne(liste, entete), attendu, "Erreur colonne")

  def test_colonne_val_nulle(self):
    """Teste de la fonction colonne avec une liste existante et un entete valilde
    mais contenant une valeur nulle"""
    liste = [['A', '7', None], ['B', '2', '3'], ['C', '5', '6']]
    entete = 'A'
    attendu = ['A', '7', None]
    self.assertEqual(colonne(liste, entete), attendu, "Erreur colonne")

  """
  FONCTION PLUSIEURS_COLONNES
  """

  def test_plusieurs_colonnes_valide(self):
    """Teste de la fonction plusieurs_colonnes avec une liste existante et une liste de 
    colonne valide"""
    liste = [['A', '7', '8'], ['B', '2', '3'], ['C', '5', '6']]
    colonne = ['A', 'B']
    attendu = [['A', '7', '8'], ['B', '2', '3']]
    self.assertEqual(plusieurs_colonnes(liste, colonne), attendu,
                     "Erreur plusieurs colonnes")

  def test_plusieurs_colonnes_invalide(self):
    """Teste la fonction plusieurs_colonnes avec une liste existante et une liste de 
    colonne invalide"""
    liste = [['A', '7', '8'], ['B', '2', '3'], ['C', '5', '6']]
    colonne = ['A', 'D']
    attendu = [['A', '7', '8'], []]
    self.assertEqual(plusieurs_colonnes(liste, colonne), attendu,
                     "Erreur plusieurs colonnes")

  def test_plusieurs_colonnes_vide(self):
    #Teste de la fonction plusieurs_colonnes avec une liste vide
    liste = []
    colonne = ['A', 'B']
    attendu = [[], []]
    self.assertEqual(plusieurs_colonnes(liste, colonne), attendu,
                     "Erreur plusieurs colonnes")

  def test_plusieurs_colonnes_nulle(self):
    """Teste de la fonction plusieurs_colonnes avec une liste existante et une liste
    de colonne valide mais contenant un élément vide"""
    liste = [['A', '7', None], ['B', '2', '3'], ['C', '5', '6']]
    colonne = ['A', 'B']
    attendu = [['A', '7', None], ['B', '2', '3']]
    self.assertEqual(plusieurs_colonnes(liste, colonne), attendu,
                     "Erreur plusieurs colonnes")

  """
  FONCTION DOUBLONS
  """

  def test_doublons_vide(self):
    #Teste la fonction doublons avec une liste vide
    liste = []
    attendu = []
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

  def test_doublons_une_valeur(self):
    #Teste la fonction doublons avec une liste avec une valeur unique
    liste = ['1']
    attendu = ['1']
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

  def test_doublons_deux_valeurs(self):
    #Teste la fonction doublons avec une liste avec deux valeurs identiques
    liste = ['1', '1']
    attendu = ['1']
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

  def test_doublons_plusieurs_valeur(self):
    #Teste la fonction doublons avec une liste avec plusieurs valeurs différentes
    liste = ['1', '2', '3', '4', '5']
    attendu = ['1', '2', '3', '4', '5']
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

  def test_doublons_premiere_valeur(self):
    #Teste la fonction doublons avec une liste avec une valeur identique à la première
    liste = ['1', '1', '2', '3', '4', '5']
    attendu = ['1', '2', '3', '4', '5']
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

  def test_doublons_val_nulle(self):
    #Teste la fonction doublons avec une liste avec une valeur nulle
    liste = ['1', '2', '3', '4', '5', '']
    attendu = ['1', '2', '3', '4', '5']
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

  def test_doublons_float(self):
    #Teste la fonction doublons avec une liste avec un float
    liste = ['1', '2', '3', '4', '5', '1.0', '2.4']
    attendu = ['1', '2', '3', '4', '5', '1.0', '2.4']
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

    #Teste la fonction doublons avec une liste de float
    liste = ['1.', '2.', '3.', '4.', '5.', '1.0', '2.4', '3.3']
    attendu = ['1.', '2.', '3.', '4.', '5.', '1.0', '2.4', '3.3']
    self.assertEqual(doublons(liste), attendu, "Erreur doublons")

  """
  FONCTION SUPPRIME_DOUBLONS
  """

  def test_supprime_doublons_vide(self):
    #Teste la fonction supprime_doublons avec une liste vide
    liste = []
    attendu = []
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons")

  def test_supprime_doublons_une_valeur(self):
    #Teste la fonction supprime_doublons avec une liste avec une valeur unique
    liste = [['1']]
    attendu = [['1']]
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons")

  def test_supprime_doublons_deux_valeurs(self):
    #Teste la fonction supprime_doublons avec une liste avec deux valeurs identiques
    liste = [['1', '1']]
    attendu = [['1']]
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons")

  def test_supprime_doublons_plusieurs_valeur(self):
    """Teste la fonction supprime_doublons avec une liste avec plusieurs valeurs 
    différentes"""
    liste = [['1', '2', '3', '4', '5']]
    attendu = [['1', '2', '3', '4', '5']]
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons")

  def test_supprime_doublons_premiere_valeur(self):
    """Teste la fonction supprime_doublons avec une liste avec une valeur identique à 
    la première"""
    liste = [['1', '1', '2', '3', '4', '5']]
    attendu = [['1', '2', '3', '4', '5']]
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons")

  def test_supprime_doublons_val_nulle(self):
    # Teste la fonction supprime_doublons avec une liste avec une valeur nulle
    liste = [['1', '2', '3', '4', '5', '']]
    attendu = [['1', '2', '3', '4', '5']]
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons")

  def test_supprime_doublons_float(self):
    #Teste la fonction supprime_doublons avec une liste avec un float
    liste = [['1', '2', '3', '4', '5', '1.0', '2.4']]
    attendu = [['1', '2', '3', '4', '5', '1.0', '2.4']]
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons")

    #Teste la fonction supprime_doublons avec une liste avec une liste de float
    liste = [['1.', '2.', '3.', '4.', '5.', '6.8', '2.4', '1.0']]
    attendu = [['1.', '2.', '3.', '4.', '5.', '6.8', '2.4', '1.0']]
    self.assertEqual(supprime_doublons(liste), attendu,
                     "Erreur supprime_doublons liste float")


if __name__ == '__main__':

  if len(sys.argv) == 2:
    communes(sys.argv[1])
    type_transport(sys.argv[1])
    effectifs(sys.argv[1])
    unittest.main(argv=sys.argv[:1])
  else:
    unittest.main()
