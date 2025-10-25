
import sys
import unittest
import pandas

"""Étape 3 avec pandas"""
"""
  Cette fonction va charger les données de 3 fichiers dans 3 structures de
  liste de liste.

  Paramètre(s) :
      chemin_fichier_csv1 (string): fichier csv qui va être chargé dans une DataFrame 
      chemin_fichier_csv2 (string): fichier csv qui va être chargé dans une DataFrame
      chemin_fichier_csv3 (string): fichier csv qui va être chargé dans une DataFrame


  Résultat :
      data_1 (DataFrame): structure qui a chargé un fichier csv
      data_2 (DataFrame): structure qui a chargé un fichier csv
      data_3 (DataFrame): structure qui a chargé un fichier csv
"""


def chargement_donnees(chemin_fichier_csv1, chemin_fichier_csv2,
                       chemin_fichier_csv3):
   
    """lit les lignes du fichier avec le bon délimiteur"""
    reader_1 = pandas.read_csv(chemin_fichier_csv1, delimiter=';')
    """met les lignes récupérer sous formes de DataFrame"""
    data_1 = pandas.DataFrame(data=reader_1)

    reader_2 = pandas.read_csv(chemin_fichier_csv2, delimiter=';')
    data_2 = pandas.DataFrame(data=reader_2)

    reader_3 = pandas.read_csv(chemin_fichier_csv3, delimiter=';')
    data_3 = pandas.DataFrame(data=reader_3)

    return data_1, data_2, data_3




"""Étape 4 avec pandas"""
"""
  Cette fonction va renvoyer S, où S est une DataFrame composée de la colonne passée
  en paramètre, avec toutes les données correspondantes.

  Paramètre(s) :
      Si (DataFrame): DataFrame, contenant plusieurs ou une seule colonne(s) dont on 
      souhaite récupérer une unique colonne
      nomDeColonne (string): nom de la colonne que l'on souhaite récupérer de la DataFrame

  Résultat :
      liste_renvoie (DateFrame): renvoie la liste de la colonne voulue.
"""


def projection_simple(Si, nomDeColonne):
    data_renvoie = pandas.DataFrame()
    """On vérifie que le nom de la colonne existe bien dans la liste donnée"""
    if nomDeColonne == '' or nomDeColonne not in Si.columns:
        return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"
    """data_renvoie[nomDeColonne] va créeer une colonne avec en entête 'nomDeColonne'
  et va prendre comme donné les données de la colonne nomDeColonne de Si"""
    data_renvoie[nomDeColonne] = Si[nomDeColonne]
    return data_renvoie


"""
   Cette fonction va renvoyer S, où S est une DataFrame composée des colonnes passées
   en paramètres, avec toutes les données correspondantes.

    Paramètre(s) :
        Si (DataFrame): DataFrame contenant plusieurs ou une seule colonne(s) dont on 
                      souhaite récupérer plusieurs ou une seule colonne(s).
        liste_de_nomDeColonnes (list): liste de nom de colonne(s) que l'on souhaite
                                         récupérer de la liste.

    Résultat :
        liste_renvoie (DataFrame): renvoie la DataFrame avec les colonne(s) voulue.

"""


def projection_multiple(Si, liste_de_nomDeColonnes):
    data_renvoie = pandas.DataFrame()
    """On vérifie que la liste nom de colonne n'est pas vide"""
    if liste_de_nomDeColonnes == []:
        return data_renvoie

    for i in range(len(liste_de_nomDeColonnes)):
        """On vérifie que l'entête existe bien dans la DataFrame mis en paramètre"""
        if liste_de_nomDeColonnes[i] not in Si.columns:
            return "L'entête '" + liste_de_nomDeColonnes[
                i] + "' n'est pas présente dans la DataFrame donné en paramètre"
        """
    data_renvoie[liste_de_nomDeColonne[i]] va créer une colonne avec en entête 
    'liste_de_nomDeColonne[i]' et va prendre comme donnée les données de la 
    colonne liste_de_nomDeColonne[i] de Si
    """
    data_renvoie[liste_de_nomDeColonnes] = Si[liste_de_nomDeColonnes]
    return data_renvoie


"""
  Cette fonction va renvoyer S, où S est une DataFrame composée de la colonne passé
  en paramètre, avec toutes les données uniques correspondantes.

  Paramètre(s) :
      Si (DataFrame): DataFrame contenant plusieurs ou une seule colonne(s) dont on
                    souhaite récupérer une unique colonne, avec les données présentes
                    une seule fois.
      nomDeColonne (string): nom de la colonne que l'on souhaite récupérer de la liste.

  Résultat :
      liste_renvoie (DataFrame): renvoie une DataFrame avec les données unique de la
      colonne voulue.
"""


def projection_simple_distinct(Si, nomDeColonne):
    """On appelle projection simple pour travailler seulement avec la colonne"""
    Si = projection_simple(Si, nomDeColonne)
    """On vérifie que l'entête de la colonne existe bien"""
    if type(Si) == str:
        return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"
    """On supprime tout les doublons"""
    data_renvoie = Si.drop_duplicates().reset_index(drop=True)
    return data_renvoie



"""
  Cette fonction va renvoyer S, où S est une DataFrame composée des colonnes passées
  en paramètres, avec les données uniques correspondantes (lignes uniques).

  Paramètre(s) :
      Si (DataFrame): DataFrame contenant plusieurs ou une seule colonne(s) dont 
                    on souhaite récupérer une ou plusieurs colonne(s), avec les 
                    données présentes une seule fois.
      liste_de_nomDeColonne (list): liste de nom de colonne(s) que l'on souhaite
                                    récupérer de la liste.

  Résultat :
      liste_renvoie (DataFrame): renvoie une DataFrame avec les données unique, de(s)
      colonne(s) voulue.
"""


def projection_multiple_distinct(Si ,liste_de_nomDeColonnes):
  """On vérifie que la liste nom de colonne n'est pas vide"""
  if liste_de_nomDeColonnes == []:
    return pandas.DataFrame()


  Si = projection_multiple(Si,liste_de_nomDeColonnes)
  """On vérifie que l'entête de la colonne existe bien"""
  if type(Si) == str:
    return "L'entête une de vos entêtes n'est pas présente dans la DataFrame mis en entrée"
    
  """On supprime tout les doublons"""
  data_renvoie = Si.drop_duplicates().reset_index(drop=True)

  return data_renvoie






"""Étape 5 avec pandas"""
"""
  Cette fonction va renvoyer S, où S est une DataFrame composée de toutes les colonnes
  de Si mais ne possédant que les lignes correspondant à la sélection
  (nomDeColonne, opérateur, valeur).
  Les valeurs possibles de operateur sont : =, >, >=, <=, <>

  Paramètre(s) :
      Si (DataFrame): DataFrame, contenant plusieurs ou une seule colonne(s)
                    dont on va comparer les éléments d'une colonne avec
                  une valeur et un opérateur rentrer eux aussi en paramètre.
      nomDeColonne (string): nom de la colonne sur laquelle on va effectuer
                             les comparaisons
      operateur (string): opérateur de comparaison entre les valeurs de la
                          colonne et la valeur passée en paramètre.
      valeur (string ou int): valeur que l'on souhaite comparer aux autres 
                            éléments de la colonne.

  Résultat :
      liste_renvoie (DataFrame): renvoie une DataFrame, avec les éléments de la colonnes
                            correspondant à valeur.
"""

def selection_simple(Si, nomDeColonne, operateur, valeur):
  """On vérifie que l'entête est bien présente dans Si"""
  if nomDeColonne == '' or nomDeColonne not in Si.columns:
    return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"

  if operateur == '=':
    """data_renvoie est une DataFrame qui va, ici, être égale à la 
    valeur mis en paramètre.
    reset_index(drop=True) va permettre de mettre les index à 0 1 2 3 et 4
    par exemple au lieu de 0 1 2 4"""
    data_renvoie = Si.loc[Si[nomDeColonne] == valeur].reset_index(drop=True)

  elif operateur == '<':
    data_renvoie = Si.loc[Si[nomDeColonne] < valeur].reset_index(drop=True)

  elif operateur == '>':
    data_renvoie = Si.loc[Si[nomDeColonne] > valeur].reset_index(drop=True)

  elif operateur == '<=':
    data_renvoie = Si.loc[Si[nomDeColonne] <= valeur].reset_index(drop=True)

  elif operateur == '>=':
    data_renvoie = Si.loc[Si[nomDeColonne] >= valeur].reset_index(drop=True)

  elif operateur == '<>':
    data_renvoie = Si.loc[Si[nomDeColonne] != valeur].reset_index(drop=True)


  else:
    return "Votre opérateur est incorrect"

  return data_renvoie



"""
  Cette fonction va renvoyer S, où S est une DataFrame composée de toutes les colonnes
  de Si mais ne possédant que les lignes correspondant à l'opérateur booléen appliqué 
  aux différentes sélections expriméesentre [ ].
  Les valeurs possibles de opérateurbooléen sont : and, or

  Paramètre(s) :
      Si (DataFrame): DataFrame, contenant plusieurs ou une seule
                 colonne(s) dont on va comparer les valeurs présentes.
      liste (list): liste contenant les entetes, les opérateurs ainsi que les valeurs à
                  utiliser pour les différentes comparaisons.
      operateurbooleen (string): nous indique si c'est un or ou un and qu'il faut 
                                utiliser.

  Résultat :
      liste_renvoie (DataFrame): renvoie une DataFrame ayant subi les différentes comparaisons
                            souhaitées
"""

def selection_multiple(Si, liste, operateurbooleen):
  if operateurbooleen == 'or':
    """data_stock va permettre de stocker à chaque fois l'appel de selection 
    simple pour une des conditions et va ensuite être mis dans data_renvoie avec 
    les données répondant aux conditions vu juste avant"""
    data_stock = selection_simple(Si,liste[0][0],liste[0][1],liste[0][2])
    data_renvoie = data_stock

    """On vérifie que l'entête et les différents opérateurs sont bien écrit"""
    if type(data_renvoie) == str:
      return "Une de vos entêtes ou un de vos opérateurs n'es pas correctes "

    for i in range(1,len(liste)):
      """On appelle selection simple pour chacune des conditions présents 
      dans la liste, qu'on stock à chaque fois dans data_stock"""
      data_stock = selection_simple(Si,liste[i][0],liste[i][1],liste[i][2])
      if type(data_renvoie) == str:
        return "Une de vos entêtes ou un de vos opérateurs n'es pas correctes "
        
      """On concatène data_renvoie qui contient les données répondant aux conditions
      vu avant et data_stock qui contient les lignes répondant à la condition vu à l'instant"""
      data_renvoie = pandas.concat([data_renvoie, data_stock]).reset_index(drop=True)

    """On supprime les doublons et on remet bien les index"""
    data_renvoie = data_renvoie.drop_duplicates().reset_index(drop=True)

  elif operateurbooleen == 'and':
    """On appelle une première fois selection simple avec la première condition"""
    data_renvoie = selection_simple(Si,liste[0][0],liste[0][1],liste[0][2])
    if type(data_renvoie) == str:
      return "Une de vos entêtes ou un de vos opérateurs n'es pas correctes "

    for i in range (1,len(liste)):
      """On rappelle selection_simple pour toutes les conditions"""
      data_renvoie = selection_simple(data_renvoie,liste[i][0],liste[i][1],liste[i][2])
      if type(data_renvoie) == str:
        return "Une de vos entêtes ou un de vos opérateurs n'es pas correctes "
  else:
    return "Votre booléen n'est pas correcte"

  return data_renvoie


"""Etape 6 avec pandas"""
"""
  Cette fonction permet de determiner le minimum d'une colonne.

  Paramètre(s) :
      Si (DataFrame): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va récupérer l'élément le plus petit de la 
                 colonne voulue.
      nomDeColonne (string): nom de la colonne où l'on veut récupérer le minimum.

  Résultat :
      valeur_min (int): renvoie la valeur minimum de la colonne voulue.
"""


def min(Si, nomDeColonne):
  """On vérifie que l'entête est bien présente dans Si"""
  if nomDeColonne == '' or nomDeColonne not in Si.columns:
    return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"
  elif Si.empty:
    return Si
  #On vérifie que la colonne est de type numérique
  elif not Si[nomDeColonne].dtype == 'float64' and not Si[nomDeColonne].dtype == 'int64':
      return "La colonne '" + nomDeColonne + "' n'est pas numérique"
  """On cherche le minimum de la colonne"""
  min = Si[nomDeColonne].min()
  return min


"""
  Cette fonction permet de determiner le maximum d'une colonne.

   Paramètre(s) :
      Si (DataFrame): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va récupérer l'élément le plus grand de la 
                 colonne voulue.
      nomDeColonne (string): nom de la colonne où l'on veut récupérer le maximum.


  Résultat :
      valeur_max (int): renvoie la valeur maximum de la colonne voulue.
"""


def max(Si, nomDeColonne):
  """On vérifie que l'entête est bien présente dans Si"""
  if nomDeColonne == '' or nomDeColonne not in Si.columns:
    return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"
  elif Si.empty:
    return Si
  #On vérifie que la colonne est de type numérique
  elif not Si[nomDeColonne].dtype == 'float64' and not Si[nomDeColonne].dtype == 'int64':
      return "La colonne '" + nomDeColonne + "' n'est pas numérique"
  """On cherche le maximum de la colonne"""
  max = Si[nomDeColonne].max()
  return max


"""
  Cette fonction permet de compter le nombre de valeurs non nulles dans une colonne.

  Paramètre(s) :
      Si (DataFrame): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va compter le nombre de valeurs non nulles.
      nomDeColonne (string): nom de la colonne où l'on va effectuer le comptage.

  Résultat :
      compteur (int): renvoie le nombre de valeurs non nulles de la colonne voulue.
"""


def compte(Si, nomDeColonne):
  """On vérifie que l'entête est bien présente dans Si"""
  if nomDeColonne == '' or nomDeColonne not in Si.columns:
    return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"
  elif Si.empty:
    return 0
  """On compte le nombre de valeurs non nulles de la colonne"""
  compte = Si[nomDeColonne].count()
  return compte


"""
  Cette fonction permet de calculer la somme des valeurs d'une colonne.

  Paramètre(s) :
      Si (DataFrame): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va faire la somme d'une colonne.
      nomDeColonne (string): nom de la colonne où l'on va faire la somme.

  Résultat :
      somme (int): renvoie la somme des valeurs de la colonne voulue.
"""


def somme(Si, nomDeColonne):
  """On vérifie que l'entête est bien présente dans Si"""
  if nomDeColonne == '' or nomDeColonne not in Si.columns:
      return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"
  elif Si.empty:
    return Si
  #On vérifie que la colonne est de type numérique
  elif not Si[nomDeColonne].dtype == 'float64' and not Si[nomDeColonne].dtype == 'int64':
      return "La colonne '" + nomDeColonne + "' n'est pas numérique"
  """On renvoie la somme de toutes les valeurs de la colonne"""
  somme = Si[nomDeColonne].sum()
  return round(somme,3)



"""
  Cette fonction permet de calculer la moyenne des valeurs d'une colonne.

  Paramètre(s) :
      Si (DateFrame): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va faire la moyenne d'une colonne.
      nomDeColonne (string): nom de la colonne où l'on va faire la moyenne.

  Résultat :
      moyenne (int): renvoie la moyenne des valeurs de la colonne voulue.
"""


def moyenne(Si, nomDeColonne):
  """On vérifie que l'entête est bien présente dans Si"""
  if nomDeColonne == '' or nomDeColonne not in Si.columns:
      return "L'entête '" + nomDeColonne + "' n'est pas présente dans la DataFrame mis en entrée"
  elif Si.empty:
    return Si
  #On vérifie que la colonne est de type numérique
  elif not Si[nomDeColonne].dtype == 'float64' and not Si[nomDeColonne].dtype == 'int64':
      return "La colonne '" + nomDeColonne + "' n'est pas numérique"
  """On renvoie la moyenne de toutes les valeurs de la colonne"""
  moyenne = Si[nomDeColonne].mean()
  return round(moyenne, 2)


"""Etape 7 avec pandas"""
"""
  Cette fonction va renvoyer S, où S est une DataFrame, avec les lignes ordonnées 
  selon la colonne passée en paramètre.
  Le paramètre sens peut prendre les valeurs {'croissant', 'decroissant'}. Il permet 
  de savoir si le tri sur la colonne doit être fait par ordre croissant ou décroissant. 

  Paramètre(s) :
      Si (DataFrame): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) que l'on va ordonnées selon la colonne passée en paramètre.
      nomDeColonne (string): nom de la colonne qui va être ordonnée.
      sens (string): peut prendre la valeur croissant ou decroissant et va déterminer le
                    sens de rangement des lignes de la liste.

  Résultat :
      Data_renvoie (DataFrame): correspond à la DataFrame avec les lignes ordonnées selon la 
                            colonne passée en paramètre.
"""

def ordonne(Si, nomDeColonne, sens):
  if sens != 'croissant' and sens != 'decroissant':
    return 'Votre sens est faux ou mal orthographié'

  # Vérification que colonne est dans Si
  if nomDeColonne not in Si.columns:
      return nomDeColonne + " n'est pas présent dans la DataFrame d'entrée"

  if sens == 'croissant':
    data_renvoie = Si.sort_values(nomDeColonne,ascending=True).reset_index(drop=True)
  elif sens == 'decroissant':
    data_renvoie = Si.sort_values(nomDeColonne, ascending=False).reset_index(drop=True)

  return data_renvoie


"""
  Cette fonction renvoie S où S est une DataFrame composée des lignes et des
  colonnes de Si, avec les lignes ordonnées selon la liste des colonnes passées
  en paramètre. On ordonne d'abord sur la première colonne, puis en cas d'égalité sur
  la deuxième, puis en cas d'égalité….

  Paramètre(s) :
      Si (DataFrame): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) que l'on va ordonnées selon la / les colonne(s) passée(s)
                 en paramètre.
      liste_nomDeColonne (list): liste du / des nom(s) de la/les colonne(s) qui va être
                                 ordonnée(s).
      sens (string): peut prendre la valeur croissant ou decroissant et va déterminer le
                    sens de rangement des lignes de la liste.

  Résultat :
      liste_renvoie (DataFrame): correspond à une DataFrame avec les lignes ordonnées selon la
      colonne passée en paramètre.
"""


def ordonne_multiple(Si, liste_nomDeColonne, sens):   

  if sens != 'croissant' and sens != 'decroissant':
    return 'Votre sens est faux ou mal orthographié'

  # Vérification que toutes les colonnes sont dans Si
  for i in range(len(liste_nomDeColonne)):
    if liste_nomDeColonne[i] not in Si.columns:
      return liste_nomDeColonne[i] + " n'est pas présent dans la DataFrame d'entrée"

  if sens == 'croissant':
    data_renvoie = Si.sort_values(liste_nomDeColonne,ascending=True).reset_index(drop=True)
  elif sens == 'decroissant':
    data_renvoie = Si.sort_values(liste_nomDeColonne, ascending=False).reset_index(drop=True)

  return data_renvoie


"""Etape 8 avec pandas"""
"""
  Cette fonction renvoie S, où S est une DataFrame composée des colonnes de Si et Sj, avec
  les lignes mises en correspondance sur la colonne passée en paramètre.

  Paramètre(s) :
      Si (DataFrame): DataFrame, contenant plusieurs ou une seule
                 colonne(s), qui va être jointe a Sj.
      Sj (DataFrame): DataFrame contenant plusieurs ou une seule
                 colonne(s), qui va être jointe a Si.
      nomDeColonne (string): Nom de la colonne qui va permettre la jointure.

  Résultat :
      data_renvoie (DataFrame): correspond à la DataFrame avec les colonnes jointes selon la
      colonne passée en paramètre.
"""

def jointure(Si, Sj, nomDeColonne):  
  #si les deux DataFrame sont vides on renvois une liste vide
  if Si.empty and Sj.empty:
    return Si
  #si une des deux listes est vides on renvois l'autre
  elif Si.empty:
    return Sj
  elif Sj.empty:
    return Si

  if nomDeColonne not in Si.columns:
      return nomDeColonne + " n'est pas présent dans la première DataFrame d'entrée"
  elif nomDeColonne not in Sj.columns:
      return nomDeColonne + " n'est pas présent dans la deuxième DataFrame d'entrée"

  """le on=nomDeColonne permet que la partie de data_renvoie correspondant à Sj soit
  compléter avec les valeurs de Sj selon la colonne de comapraison
  set_index, permet de savoir sur quel colonnes il faut joindre Sj et Si"""
  data_renvoie = Si.join(Sj.set_index(nomDeColonne), on = nomDeColonne)

  data_renvoie = data_renvoie.reset_index(drop=True)
  return data_renvoie


"""Chargement des données des trois structure d'exemple présent dans le fichier 
expliquant les différentes étapes"""
S1_test,S2_test,S3_test=chargement_donnees('S1.csv','S2.csv','S3.csv')


class Test(unittest.TestCase):  

  """
  Étape 4 avec pandas
  """
  """
  FONCTION projection_simple(Si ,nomDeColonne)
  """

  def test_projection_simple(self):
    liste_rajout = [('P02'),('P01'),('P04'),('P03'),('P04'),('P03'),
                    ('P04'),('P02'),('P01')]
    attendu = pandas.DataFrame(liste_rajout, columns=["copro"])
    self.assertTrue(attendu.equals(projection_simple(S2_test,'copro')), "Erreur projection simple 1")


    liste_rajout = [('04/04/2019'),('11/10/2019'),('12/11/2019'),
               ('31/12/2019'),('02/01/2020'),('12/02/2020')]
    attendu = pandas.DataFrame(liste_rajout, columns=["datefact"])
    self.assertTrue(attendu.equals(projection_simple(S1_test,'datefact')),
                    "Erreur projection simple 2")


    liste_rajout = [(250),(1000),(50),(100),(250)]
    attendu = pandas.DataFrame(liste_rajout, columns=["pu"])
    self.assertTrue(attendu.equals(projection_simple(S3_test,'pu')),
                   "Erreur projection simple 3")


  def test_projection_simple_vide_inexistant(self):
    """Pour ces tests on utilise assrtEqual car on compare des string"""

    attendu = pandas.DataFrame(columns=["copro"])
    liste = pandas.DataFrame(columns=["copro"])
    self.assertTrue(attendu.equals(projection_simple(liste,'copro')),
                   "Erreur projection simple vide inexistant 0")
    
    attendu = "L'entête '' n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(projection_simple(S2_test,''),
                     attendu,"Erreur projection simple vide inexistant 1")


    attendu = "L'entête 'existe' n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(projection_simple(S2_test,'existe'),
                     attendu,"Erreur projection simple vide inexistant 2")

  """
  FONCTION projection_multiple(Si,liste_de_nomDeColonnes):
  """

  def test_projection_multiple(self):
    liste_rajout = [(1,'P02'),(1,'P01'),(1,'P04'),
               (2,'P03'),(2,'P04'),(3,'P03'),(4,'P04'),
               (5,'P02'),(6,'P01')]
    attendu = pandas.DataFrame(liste_rajout, columns=["nufact","copro"])

    self.assertTrue(attendu.equals(projection_multiple(S2_test,['nufact', 'copro'])), 
                    "Erreur projection multiple 1")

    liste_rajout = [('04/04/2019',1),('11/10/2019',2),
               ('12/11/2019',3),('31/12/2019',4),('02/01/2020',5),
               ('12/02/2020',6)]
    attendu = pandas.DataFrame(liste_rajout, columns=["datefact","nufact"])
    self.assertTrue(attendu.equals(projection_multiple(S1_test,['datefact','nufact'])), 
                    "Erreur projection multiple 2")

    liste_rajout = [('Chaise',250),('Table',1000),
               ('Tabouret',50),('Lampe',100),('Lit',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=["libelle","pu"])
    self.assertTrue(attendu.equals(projection_multiple(S3_test,['libelle','pu'])), 
                    "Erreur projection multiple 3")


  def test_projection_multiple_vide_inexistant(self):
    attendu = "L'entête '' n'est pas présente dans la DataFrame donné en paramètre"
    self.assertEqual(projection_multiple(S2_test,['']),attendu,
                     "Erreur projection multiple vide inexistant 1")


    attendu = "L'entête 'existe' n'est pas présente dans la DataFrame donné en paramètre"
    self.assertEqual(projection_multiple(S2_test,['existe']),attendu,
                     "Erreur projection multiple vide inexistant 2")

  """
  FONCTION projection_simple_distinct(Si , nomDeColonne):
  """

  def test_projection_simple_distinct(self):

    liste_rajout = [('P02'),('P01'),('P04'),('P03')]
    attendu = pandas.DataFrame(liste_rajout, columns=["copro"])
    self.assertTrue(attendu.equals(projection_simple_distinct(S2_test,'copro')), 
                    "Erreur projection simple distinct 1")


    liste_rajout = [('04/04/2019'),('11/10/2019'),('12/11/2019'),
               ('31/12/2019'),('02/01/2020'),('12/02/2020')]
    attendu = pandas.DataFrame(liste_rajout, columns=["datefact"])
    self.assertTrue(attendu.equals(projection_simple_distinct(S1_test,'datefact')), 
                    "Erreur projection simple distinct 2")


    liste_rajout = [('Chaise'),('Table'),('Tabouret'),('Lampe'),
               ('Lit')]
    attendu = pandas.DataFrame(liste_rajout, columns=["libelle"])
    self.assertTrue(attendu.equals(projection_simple_distinct(S3_test,'libelle')), 
                    "Erreur projection simple distinct 3")


  def test_projection_simple_distinct_vide_inexistant(self):
    attendu = "L'entête '' n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(projection_simple_distinct(S2_test,''),attendu,
                     "Erreur projection simple distinct vide inexistant")

    attendu = "L'entête 'existe' n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(projection_simple_distinct(S2_test,'existe'),attendu,
                     "Erreur projection simple distinct vide inexistant")


  """
  FONCTION projection_multiple_distinct(Si ,liste_de_nomDeColonnes):
  """
  def test_projection_multiple_distinct(self):
      liste_rajout = [('P02',1),('P01',4),('P04',1),
                  ('P03',6),('P03',1),('P04',2),('P02',2),
                  ('P01',1)]
      attendu = pandas.DataFrame(liste_rajout, columns=["copro","qte"])
      self.assertTrue(attendu.equals(projection_multiple_distinct(S2_test,['copro','qte'])), 
                                     "Erreur projection multiple distinct 1")


      liste_rajout = [('04/04/2019',1),('11/10/2019',2),
                                ('12/11/2019',3),('31/12/2019',4),('02/01/2020',5),
                                ('12/02/2020',6)]
      attendu = pandas.DataFrame(liste_rajout, columns=["datefact","nufact"])
      self.assertTrue(attendu.equals(projection_multiple_distinct(S1_test,['datefact','nufact'])), 
                                     "Erreur projection multiple distinct 2")


      liste_rajout = [('Chaise',250),('Table',1000),
                                ('Tabouret',50),('Lampe',100),('Lit',250)]
      attendu = pandas.DataFrame(liste_rajout, columns=["libelle","pu"])
      self.assertTrue(attendu.equals(projection_multiple_distinct(S3_test,['libelle','pu'])), 
                                     "Erreur projection multiple distinct 3")




  def test_projection_multiple_distinct_vide_inexistant(self):
    attendu = "L'entête une de vos entêtes n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(projection_multiple_distinct(S2_test,['']),attendu,
                     "Erreur projection multiple distinct vide inexistant")

    attendu = "L'entête une de vos entêtes n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(projection_multiple_distinct(S2_test,['existe']),attendu,
                     "Erreur projection multiple distinct vide inexistant")


  """Étape 5 avec pandas"""
  """
  FONCTION selection_simple(Si, nomDeColonne, operateur, valeur)
  """
  def test_selection_simple_base(self):
    liste_rajout = [(1,'04/04/2019',2100),
                (2,'11/10/2019',400), (3,'12/11/2019',50)]
    attendu = pandas.DataFrame(liste_rajout, columns=["nufact","datefact","montant"])
    self.assertTrue(attendu.equals(selection_simple(S1_test, 'nufact', '<', 4)), 
                    "Erreur selection_simple_base S1")

    liste_rajout = [(1,'P01',4),(2,'P03',6)]
    attendu = pandas.DataFrame(liste_rajout, columns=["nufact","copro","qte"])
    self.assertTrue(attendu.equals(selection_simple(S2_test,'qte','>',2)), 
                    "Erreur selection_simple_base S2")


    liste_rajout = [('P01','Chaise',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=["copro","libelle","pu"])

    self.assertTrue(attendu.equals(selection_simple(S3_test,'libelle','=','Chaise')), 
                   "Erreur selection_simple_base S3")




  def test_selection_simple_condition_pas_remplie(self):
    attendu = pandas.DataFrame(columns=['nufact', 'datefact', 'montant'])
    self.assertEqual(selection_simple(S1_test, 'montant', '<=', 10).empty, attendu.empty,
                  "Erreur selection_simple_condition_pas_remplie S1")


    attendu = pandas.DataFrame(columns=['nufact', 'copro', 'qte'])
    self.assertEqual(selection_simple(S2_test,'copro','=','P06').empty, attendu.empty,
                  "Erreur selection_simple_condition_pas_remplie S2")


    attendu = pandas.DataFrame(columns=['copro', 'libelle', 'pu'])
    self.assertEqual(selection_simple(S3_test,'libelle','>','Tobogan').empty, attendu.empty,
                  "Erreur selection_simple_condition_pas_remplie S3")



  def test_selection_simple_argument_invalide(self):
    attendu = "Votre opérateur est incorrect"

    self.assertEqual(selection_simple(S3_test, 'libelle', '!=', 'Tobogan'), attendu,
                     "Erreur selection_simple_argument_invalide S3 operateur")
    self.assertEqual(selection_simple(S2_test,'nufact','',4),attendu,
                     "Erreur selection_simple_argument_invalide S2 operateur")

    attendu = "L'entête 'libel' n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(selection_simple(S3_test, 'libel', '=', 'Tobogan'),attendu,
                     "Erreur selection_simple_argument_invalide S3 entete")
    attendu = "L'entête '' n'est pas présente dans la DataFrame mis en entrée"
    self.assertEqual(selection_simple(S2_test,'','<',4),attendu,
                     "Erreur selection_simple_argument_invalide S2 entete")



  def test_selection_simple_egal(self):
    liste_rajout = [(3,'12/11/2019',50)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_simple(S1_test,'nufact','=',3)), 
                   "Erreur selection_simple_egal S1")


    liste_rajout = [(4,'P04',2),(5,'P02',2)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])

    self.assertTrue(attendu.equals(selection_simple(S2_test,'qte','=',2)), 
                   "Erreur selection_simple_egal S2")


    liste_rajout = [('P01','Chaise',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])

    self.assertTrue(attendu.equals(selection_simple(S3_test,'libelle','=','Chaise')), 
                   "Erreur selection_simple_egal S3")




  def test_selection_simple_superieur(self):
    liste_rajout = [(5,'02/01/2020',2000),(6,'12/02/2020',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_simple(S1_test,'nufact','>',4)), 
                   "Erreur selection_simple_superieur S1")


    liste_rajout = [(1,'P04',1),(2,'P04',1),(4,'P04',2)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])

    self.assertTrue(attendu.equals(selection_simple(S2_test,'copro','>','P03')), 
                   "Erreur selection_simple_superieur S2")


    liste_rajout = [('P02','Table',1000)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])

    self.assertTrue(attendu.equals(selection_simple(S3_test,'pu','>',250)), 
                   "Erreur selection_simple_superieur S3")





  def test_selection_simple_inferieur(self):
    liste_rajout = [(3,'12/11/2019',50),(4,'31/12/2019',200),(6,'12/02/2020',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_simple(S1_test, 'montant', '<', 300)), 
                   "Erreur selection_simple_inferieur S1")


    liste_rajout = [(1,'P02',1),(1,'P04',1),(2,'P04',1),(3,'P03',1),(4,'P04',2),
                    (5,'P02',2),(6,'P01',1)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])

    self.assertTrue(attendu.equals(selection_simple(S2_test,'qte','<',3)), 
                   "Erreur selection_simple_inferieur S2")


    liste_rajout = [('P03','Tabouret',50),('P04','Lampe',100)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])

    self.assertTrue(attendu.equals(selection_simple(S3_test,'pu','<',200)), 
                   "Erreur selection_simple_inferieur S3")


  def test_selection_simple_inferieur_egal(self):
    liste_rajout = [(1,'04/04/2019',2100),(2,'11/10/2019',400),(3,'12/11/2019',50)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_simple(S1_test, 'nufact', '<=', 3)), 
                   "Erreur selection_simple_inferieur_egal S1")


    liste_rajout = [(1,'P02',1),(1,'P04',1),(2,'P04',1),(3,'P03',1),
                    (4,'P04',2),(5,'P02',2),(6,'P01',1)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])

    self.assertTrue(attendu.equals(selection_simple(S2_test,'qte','<=',2)), 
                   "Erreur selection_simple_inferieur_egal S2")


    liste_rajout = [('P01','Chaise',250),('P02','Table',1000),('P03','Tabouret',50),
                    ('P04','Lampe',100),('P05','Lit',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])

    self.assertTrue(attendu.equals(selection_simple(S3_test,'pu','<=',1000)), 
                   "Erreur selection_simple_inferieur S3")



  def test_selection_simple_superieur_egal(self):
    liste_rajout = [(4,'31/12/2019',200),(5,'02/01/2020',2000),(6,'12/02/2020',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_simple(S1_test,'nufact','>=',4)), 
                   "Erreur selection_simple_superieur_egal S1")


    liste_rajout = [(1,'P01',4),(2,'P03',6)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])

    self.assertTrue(attendu.equals(selection_simple(S2_test,'qte','>=',4)), 
                   "Erreur selection_simple_superieur_egal S2")


    liste_rajout = [('P02','Table',1000)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])

    self.assertTrue(attendu.equals(selection_simple(S3_test,'pu','>=',600)), 
                   "Erreur selection_simple_superieur_egal S3")


  def test_selection_simple_different(self):
    liste_rajout = [(1,'04/04/2019',2100),(2,'11/10/2019',400),(4,'31/12/2019',200),
                    (5,'02/01/2020',2000),(6,'12/02/2020',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_simple(S1_test, 'nufact', '<>', 3)), 
                   "Erreur selection_simple_different S1")


    liste_rajout = [(1,'P01',4),(2,'P03',6),(4,'P04',2),(5,'P02',2)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])

    self.assertTrue(attendu.equals(selection_simple(S2_test,'qte','<>',1)), 
                   "Erreur selection_simple_different S2")


    liste_rajout = [('P01','Chaise',250),('P02','Table',1000),('P03','Tabouret',50),
                    ('P05','Lit',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])

    self.assertTrue(attendu.equals(selection_simple(S3_test,'libelle','<>','Lampe')), 
                   "Erreur selection_simple_superieur_egal S3")




  def test_selection_simple_float(self):
    liste_rajout_liste = [('Toulouse',12.400,35.00),('Blagnac',156.000,456.00),
                          ('Colomiers',2000.566,600.00),
             ('Balma',0.340,123.34),('Beauzelle',342.100,23.00)]
    liste = pandas.DataFrame(liste_rajout_liste, 
                             columns=['Essaie1', 'Essaie2','Essaie3'])

    liste_rajout_attendu = [('Toulouse',12.400,35.00)]
    attendu = pandas.DataFrame(liste_rajout_attendu, 
                               columns=['Essaie1', 'Essaie2','Essaie3'])

    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie2', '=', 12.4)), 
                   "Erreur selection_simple_float 1")

    liste_rajout_attendu = [('Colomiers',2000.566,600.00)]
    attendu = pandas.DataFrame(liste_rajout_attendu, 
                               columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie2', '>', 500.5)), 
                   "Erreur selection_simple_float 2")

    liste_rajout_attendu = [('Toulouse',12.400,35.00),('Blagnac',156.000,456.00),
                            ('Colomiers',2000.566,600.00),('Beauzelle',342.100,23.00)]
    attendu = pandas.DataFrame(liste_rajout_attendu, 
                               columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie3', '<>', 123.34)), 
                   "Erreur selection_simple_float 3")



  def test_selection_simple_negatif(self):
    liste_rajout_liste = [('Toulouse',-12,35),('Blagnac',156,-456),
                          ('Colomiers',2000,-600),('Balma',-1,123),('Beauzelle',-342,-23)]
    liste = pandas.DataFrame(liste_rajout_liste, 
                             columns=['Essaie1', 'Essaie2','Essaie3'])

    liste_rajout_attendu = [('Blagnac',156,-456),('Colomiers',2000,-600)]
    attendu = pandas.DataFrame(liste_rajout_attendu,
                               columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie3', '<', -50)), 
                   "Erreur selection_simple_negatif 1")


    liste_rajout_attendu = [('Toulouse',-12,35),('Balma',-1,123),('Beauzelle',-342,-23)]
    attendu = pandas.DataFrame(liste_rajout_attendu, 
                               columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie3', '>=', -23)), 
                   "Erreur selection_simple_negatif 1")



  def test_selection_simple_string(self):

    liste_rajout_liste = [('Toulouse',-12,35),('Blagnac',156,-456),('Colomiers',2000,-600),
             ('Balma',-1,123),('Beauzelle',-342,-23),('Quimper',34,1),('Montpellier',-1,-1)]
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Essaie1', 'Essaie2','Essaie3'])

    liste_rajout_attendu = [('Blagnac',156,-456),('Colomiers',2000,-600),
                            ('Balma',-1,123),('Beauzelle',-342,-23)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie1', '<', 'Facile')), 
                   "Erreur selection_simple_string 1")

    liste_rajout_attendu = [('Toulouse',-12,35),('Colomiers',2000,-600),
                            ('Quimper',34,1),('Montpellier',-1,-1)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie1', '>', 'Boomerang')), 
                   "Erreur selection_simple_string 2")

    liste_rajout_attendu = [('Toulouse',-12,35),('Colomiers',2000,-600),
                            ('Balma',-1,123),('Beauzelle',-342,-23),
                            ('Quimper',34,1),('Montpellier',-1,-1)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_simple(liste, 'Essaie1', '<>', 'Blagnac')), 
                   "Erreur selection_simple_string 2")



  """ 
  FONCTION selection_multiple(Si, liste, operateurbooleen)
  """
  def test_selection_multiple_base(self):
    liste_rajout = [(1,'04/04/2019',2100),(3,'12/11/2019',50),(4,'31/12/2019',200)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_multiple(S1_test,
                  [('datefact', '=' ,'04/04/2019'),('montant', '<=',200)], 'or')), 
                   "Erreur selection_multiple_base S1")

    liste_rajout = [(6,'P01',1)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])

    self.assertTrue(attendu.equals(selection_multiple(S2_test,[('copro','=','P01'),
                        ('qte', '=',1)],'and')), 
                   "Erreur selection_multiple_base S2")




  def test_selection_multiple_condition_pas_remplie(self):
    attendu = pandas.DataFrame(columns=['nufact', 'datefact', 'montant'])
    self.assertEqual(selection_multiple(S1_test,[('montant', '<=',10)], 'and').empty,
                     attendu.empty,
                "Erreur selection_simple_condition_pas_remplie S1")



  def test_selection_multiple_argument_invalide(self):
    attendu = "Une de vos entêtes ou un de vos opérateurs n'es pas correctes "

    self.assertEqual(selection_multiple(S3_test, [('libelle', '!=', 'Tobogan'),
                                                  ('copro', '=', 'P06')],'or'), 
                     attendu,"Erreur selection_multiple_argument_invalide S3 1")
    self.assertEqual(selection_multiple(S2_test,[('qte','=',2),('nufact','',4)],'and'),
                     attendu,
                     "Erreur selection_multiple_argument_invalide S2 1")

    attendu = "Votre booléen n'est pas correcte"
    self.assertEqual(selection_multiple(S3_test, [('copro', '=', 'P06'),
                                                  ('libelle', '=', 'Tobogan')],'AND'),
                     attendu,"Erreur selection_multiple_argument_invalide S3 2")
    self.assertEqual(selection_multiple(S2_test,[('nufact','<',4),('qte','=',2)],'ore'),
                     attendu,
                     "Erreur selection_multiple_argument_invalide S2 entete 2")



  def test_selection_multiple_egal(self):
    liste_rajout = [(3,'12/11/2019',50),(5,'02/01/2020',2000)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])

    self.assertTrue(attendu.equals(selection_multiple(S1_test,[('nufact','=',3),
                                                  ('datefact','=','02/01/2020'),
                                                  ('nufact','=','5')],'or')), 
                   "Erreur selection_multiple_egal S1")

    liste_rajout = [(4,'P04',2)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'copro','qte'])

    self.assertTrue(attendu.equals(selection_multiple(S2_test,[('qte','=',2),
                                                 ('nufact','=',4)],'and')), 
                   "Erreur selection_multiple_egal S2")




  def test_selection_multiple_superieur(self):
    liste_rajout = [(5,'02/01/2020',2000),(6,'12/02/2020',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])
    self.assertTrue(attendu.equals(selection_multiple(S1_test,[('nufact', '>', 4),
                                                  ('montant', '>', 0)],'and')), 
                   "Erreur selection_multiple_supérieur S1")

    liste_rajout = [('P05','Lit',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(selection_multiple(S3_test,[('pu','>',100),
                                                               ('copro','>','P02')],'and')), 
                   "Erreur selection_multiple_supérieur S3")


  def test_selection_multiple_inferieur(self):
    liste_rajout = [(3,'12/11/2019',50),(4,'31/12/2019',200),(6,'12/02/2020',250),
                    (1,'04/04/2019',2100)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])
    self.assertTrue(attendu.equals(selection_multiple(S1_test,[('montant', '<', 300),
                                                  ('nufact','<',2)], 'or')), 
                   "Erreur selection_multiple_inférieur S1")

    liste_rajout = [('P03','Tabouret',50),('P04','Lampe',100)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(selection_multiple(S3_test,
                  [('pu','<',200),('copro','<','P05')],'and')), 
                   "Erreur selection_multiple_inférieur S3")



  def test_selection_multiple_inferieur_egal(self):
    liste_rajout = [(1,'04/04/2019',2100),(2,'11/10/2019',400),(3,'12/11/2019',50)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])
    self.assertTrue(attendu.equals(selection_multiple(S1_test,[('nufact', '<=', 3)],'and')), 
                   "Erreur selection_multiple_inférieur_egal S1")

    liste_rajout = [('P01','Chaise',250),('P02','Table',1000),
                    ('P03','Tabouret',50),('P04','Lampe',100),('P05','Lit',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(selection_multiple(S3_test,[('pu','<=',1000)], 'or')), 
                   "Erreur selection_multiple_inférieur_egal S3")



  def test_selection_multiple_superieur_egal(self):
    liste_rajout = [(4,'31/12/2019',200),(5,'02/01/2020',2000),(6,'12/02/2020',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])
    self.assertTrue(attendu.equals(selection_multiple(S1_test,[('nufact', '>=', 4),
                                                  ('montant','>=',0)],'and')), 
                   "Erreur selection_multiple_supérieur_egal S1")

    liste_rajout = [('P02','Table',1000)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(selection_multiple(S3_test,[('pu','>=',600)],'or')), 
                   "Erreur selection_multiple_supérieur_egal S3")



  def test_selection_multiple_different(self):
    liste_rajout = [(1,'04/04/2019',2100),(4,'31/12/2019',200),
                    (5,'02/01/2020',2000),(6,'12/02/2020',250)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact', 'datefact', 'montant'])
    self.assertTrue(attendu.equals(selection_multiple(S1_test,[('nufact', '<>', 3),
                                                  ('montant','<>',400)],'and')), 
                   "Erreur selection_multiple_different S1")


    liste_rajout = [('P01','Chaise',250),('P02','Table',1000),('P03','Tabouret',50)]
    attendu = pandas.DataFrame(liste_rajout, columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(selection_multiple(S3_test,
                  [('libelle','<>','Lampe'),('libelle','<>','Lit'),
                   ('copro','<>','P06'),('pu','<>','333')],'and')), 
                   "Erreur selection_multiple_different S3")




  def test_selection_multiple_float(self):
    liste_rajout_liste = [['Toulouse',12.40,35.00],
             ['Blagnac',156.00,456.00],['Colomiers',2000.56,600.00],
             ['Balma',0.34,123.34],['Beauzelle',342.10,23.00]]
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Essaie1', 'Essaie2','Essaie3'])

    liste_rajout_attendu = [('Toulouse',12.4,35.00),('Beauzelle',342.10,23.00)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste,[('Essaie3', '<', 100),
                                                ('Essaie2','<',567.9)],'and')), 
                   "Erreur selection_multiple_float 1")

    liste_rajout_attendu = [('Toulouse',12.40,35.00),('Balma',0.34,123.34)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste,[('Essaie2', '<=', 124),
                                                ('Essaie3','<=',123.35)],'and')), 
                   "Erreur selection_multiple_float 2")

    liste_rajout_attendu = [('Toulouse',12.40,35.00),
                            ('Blagnac',156.0,456.00),('Balma',0.34,123.34),
                            ('Beauzelle',342.10,23.00)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])

    self.assertTrue(attendu.equals(selection_multiple(liste,[('Essaie2','<>',2000.56)],'and')), 
                   "Erreur selection_multiple_float 3")



  def test_selection_multiple_negatif(self):
    liste_rajout_liste = [['Toulouse',-12,35],
             ['Blagnac',156,-456],['Colomiers',2000,-600],
             ['Balma',-1,123],['Beauzelle',-342,-23]]
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Essaie1', 'Essaie2','Essaie3'])

    liste_rajout_attendu = [('Balma',-1,123)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste,[('Essaie3', '>', 100),
                                                ('Essaie2','>',-999)],'and')), 
                   "Erreur selection_multiple_négatif 1")

    liste_rajout_attendu = [('Toulouse',-12,35),('Balma',-1,123)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste,[('Essaie3', '>=', -12.8),
                                                ('Essaie2','>=',-12.1)],'and')), 
                   "Erreur selection_multiple_négatif 2")



  def test_selection_multiple_string(self):
    liste_rajout_liste = [['Toulouse',-12,35],
             ['Blagnac',156,-456],['Colomiers',2000,-600],
             ['Balma',-1,123],['Beauzelle',-342,-23],
             ['Quimper',34,1],['Montpellier',-1,-1]]
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Essaie1', 'Essaie2','Essaie3'])

    liste_rajout_attendu = [('Toulouse',-12,35),('Blagnac',156,-456),
                            ('Colomiers',2000,-600),('Quimper',34,1),('Montpellier',-1,-1)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste,
                  [('Essaie1', '>', 'Belgique')],'and')), 
                   "Erreur selection_multiple_string 1")

    liste_rajout_attendu = [('Toulouse',-12,35),('Quimper',34,1),('Montpellier',-1,-1)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste,[('Essaie1', '>=', 'Toulouse'),
                                                ('Essaie1','>=','Mondonville')],'or')), 
                   "Erreur selection_multiple_string 2")



  def test_selection_multiple_melange(self):
    liste_rajout_liste = [['Toulouse',-12.0,35.0],
             ['Blagnac',156.0,-456.0],['Colomiers',2000.5,-600.0],
             ['Balma',-0.3,123.3],['Beauzelle',-342.1,-23.0],
             ['Quimper',34.0,1.4],['Montpellier',-1.0,-1.0]]

    liste = pandas.DataFrame(liste_rajout_liste, columns=['Essaie1', 'Essaie2','Essaie3'])

    liste_rajout_attendu = [('Toulouse',-12.0,35.0),('Balma',-0.3,123.3),
                            ('Quimper',34.0,1.4)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste,
              [('Essaie3', '>', 0),('Essaie3','<',150),
                 ('Essaie2','<=',100)],'and')), 
                   "Erreur selection_multiple_melange 1")


    liste_rajout_attendu = [('Balma',-0.3,123.3)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste, [('Essaie3', '>=', -999),
                                                ('Essaie2','=',-0.3),
                                                ('Essaie1','<>','Auberville')],'and')), 
                   "Erreur selection_multiple_melange 2")

    liste_rajout_attendu = [('Toulouse',-12.0,35.0),('Balma',-0.3,123.3),
                            ('Quimper',34.0,1.4),('Montpellier',-1.0,-1.0),
                            ('Beauzelle',-342.1,-23.0)]
    attendu = pandas.DataFrame(liste_rajout_attendu, columns=['Essaie1', 'Essaie2','Essaie3'])
    self.assertTrue(attendu.equals(selection_multiple(liste, [('Essaie3', '>=', -12.8),
                                                ('Essaie2','<',43)],'or')), 
                   "Erreur selection_multiple_melange 3")



  
  """
  Étape 6 avec pandas
  """
  """
  FONCTION min(Si, nomDeColonne):
  """

  
  def test_min_base(self):
    attendu = 50
    self.assertEqual(min(S1_test,'montant'), attendu, "Erreur test_min")

  def test_min_negatif(self):

    attendu = -600
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',-600),
                          ('Moyen','Salut',-150),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min")


    attendu = -20394
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',-600),
                          ('Moyen','Salut',-150),('Present','Absent',-20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min")

  
  def test_min_zero(self):
    attendu = 0
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',9),
                            ('Moyen','Salut',0),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_zero")


    liste_rajout_liste = [('Simple','Bonjour',0),('Difficile','Aurevoir',0),
                            ('Moyen','Salut',0),('Present','Absent',0)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_zero")



  def test_min_un_ele(self):
    attendu = 53
    liste_rajout_liste = [('Simple','Bonjour',53)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_un_ele")


  def test_min_vide(self):
    attendu = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])

    liste = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(min(liste,'Montant')), 
                   "Erreur test_min_vide")


  def test_min_col_non_num(self):
    attendu = "La colonne 'libelle' n'est pas numérique"

    self.assertEqual(min(S3_test,'libelle'),attendu,
                   "Erreur test_min_col_non_num")



  def test_min_float(self):
    attendu = 0.445
    liste_rajout_liste = [('Simple','Bonjour',555.34),('Difficile','Aurevoir',9.6),
                            ('Moyen','Salut',0.445),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float")

    attendu = 0.2
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',9.1),
                            ('Moyen','Salut',0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float")

  def test_min_float_negatif(self):
    attendu = -9.1
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float_negatif")

    attendu = -20394.563
    liste_rajout_liste = [('Simple','Bonjour',-555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',-20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float")  


  
  """
  FONCTION max(Si, nomDeColonne):
  """
  
  def test_max_base(self):
    attendu = 2100
    self.assertEqual(max(S1_test,'montant'), attendu, "Erreur test_max de base")
  


  def test_max_negatif(self):
    attendu = 20394
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_negatif")

    attendu = -150
    liste_rajout_liste = [('Simple','Bonjour',-555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',-20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_negatif")




  def test_max_zero(self):
    attendu = 555
    liste_rajout_liste = [('Simple','Bonjour',0),('Difficile','Aurevoir',9),
                            ('Moyen','Salut',555),('Present','Absent',0)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_zero")

    attendu = 0
    liste_rajout_liste = [('Simple','Bonjour',0),('Difficile','Aurevoir',0),
                            ('Moyen','Salut',0),('Present','Absent',0)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_zero")


  def test_max_un_ele(self):
    attendu = 53
    liste_rajout_liste = [('Simple','Bonjour',53)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_un_ele")


  def test_max_vide(self):
    attendu = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])

    liste = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(max(liste,'Montant')), 
                   "Erreur test_max_vide")

  def test_max_col_non_num(self):
    attendu = "La colonne 'libelle' n'est pas numérique"

    self.assertEqual(max(S3_test,'libelle'),attendu,
                   "Erreur test_min_col_non_num")


  
  def test_max_float(self):
    attendu = 20394
    liste_rajout_liste = [('Simple','Bonjour',555.34),('Difficile','Aurevoir',9.6),
                            ('Moyen','Salut',0.445),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float")

    attendu = 20394.563
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',9.1),
                            ('Moyen','Salut',0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float")



  def test_max_float_negatif(self):
    attendu = 20394.563
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float_negatif")

    attendu = -0.2
    liste_rajout_liste = [('Simple','Bonjour',-555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',-20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float")

  
  


  
  """
  FONCTION compte(Si, nomDeColonne):
  """
  
  def test_compte_base(self):
    attendu = 9
    self.assertEqual(compte(S2_test,'copro'), attendu, "Erreur test_compte_base")
  

  def test_compte_negatif(self):
    attendu = 4
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_negatif")

    attendu = 4
    liste_rajout_liste = [('Simple','Bonjour',-555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_negatif")



  def test_compte_zero(self):
    attendu = 4
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',9),
                            ('Moyen','Salut',0),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_zero")

    liste_rajout_liste = [('Simple','Bonjour',0),('Difficile','Aurevoir',0),
                            ('Moyen','Salut',0),('Present','Absent',0)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_zero")

  
  

  def test_compte_un_ele(self):
    attendu = 1
    liste_rajout_liste = [('Simple','Bonjour',53)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_un_ele")


  def test_comtpe_vide(self):
    attendu = 0
    liste = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_videf")


  def test_compte_float(self):
    attendu = 4
    liste_rajout_liste = [('Simple','Bonjour',555.34),('Difficile','Aurevoir',9.6),
                            ('Moyen','Salut',0.445),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float")

    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',9.1),
                            ('Moyen','Salut',0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float")

  

  def test_compte_float_negatif(self):
    attendu = 4
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float_negatif")

    attendu = 4
    liste_rajout_liste = [('Simple','Bonjour',-555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',-20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float")

  


  """
  FONCTION somme(Si, nomDeColonne):
  """
  
  def test_somme_base(self):
    attendu = 5000
    self.assertEqual(somme(S1_test, 'montant'), attendu, "Erreur test_somme_base")
  
  def test_somme_negatif(self):
    attendu = 20199
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])

    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_negatif")

    attendu = -21699
    liste_rajout_liste = [('Simple','Bonjour',-555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',-20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_negatif")

  


  def test_somme_zero(self):
    attendu = 20403
    liste_rajout_liste = [('Simple','Bonjour',0),('Difficile','Aurevoir',9),
                            ('Moyen','Salut',0),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_zero")

    attendu = 0
    liste_rajout_liste = [('Simple','Bonjour',0),('Difficile','Aurevoir',0),
                            ('Moyen','Salut',0),('Present','Absent',0)] 
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_zero")

  

  def test_somme_un_ele(self):
    attendu = 53
    liste_rajout_liste = [('Simple','Bonjour',53)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_un_ele")

  

  def test_somme_vide(self):
    attendu = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(somme(liste,'Montant')), "Erreur test_somme_vide")

  def test_somme_col_non_num(self):
    attendu = "La colonne 'libelle' n'est pas numérique"

    self.assertEqual(somme(S3_test,'libelle'),attendu,
                   "Erreur test_somme_col_non_num")
  

  def test_somme_float(self):
    attendu = 20959.385
    liste_rajout_liste = [('Simple','Bonjour',555.34),('Difficile','Aurevoir',9.6),
                            ('Moyen','Salut',0.445),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float")

    attendu = 20959.363
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',9.1),
                            ('Moyen','Salut',0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float")




  def test_somme_float_negatif(self):
    attendu = 20940.763
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float_negatif")

    attendu = -20959.363
    liste_rajout_liste = [('Simple','Bonjour',-555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',-20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float")


  
  """
  FONCTION moyenne(Si, nomDeColonne):
  """
  
  def test_moyenne_base(self):
    attendu = 833.33
    self.assertEqual(moyenne(S1_test,'montant'), attendu, "Erreur test_moyenne_base")
  

  def test_moyenne_negatif(self):
    attendu = 5049.75
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_negatif")

    attendu = -5424.75
    liste_rajout_liste = [('Simple','Bonjour',-555),('Difficile','Aurevoir',-600),
                            ('Moyen','Salut',-150),('Present','Absent',-20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_negatif")


  def test_moyenne_zero(self):
    attendu = 5239.5
    liste_rajout_liste = [('Simple','Bonjour',555),('Difficile','Aurevoir',9),
                            ('Moyen','Salut',0),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_zero")

    attendu = 0
    liste_rajout_liste = [('Simple','Bonjour',0),('Difficile','Aurevoir',0),
                            ('Moyen','Salut',0),('Present','Absent',0)] 
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_zero")


  def test_moyenne_un_ele(self):
    attendu = 53
    liste_rajout_liste = [('Simple','Bonjour',53)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_un_ele")
    
  

  def test_moyenne_vide(self):
    attendu = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(moyenne(liste,'Montant')), "Erreur test_moyenne_vide")

  def test_moyenne_col_non_num(self):
    attendu = "La colonne 'libelle' n'est pas numérique"

    self.assertEqual(somme(S3_test,'libelle'),attendu,
                   "Erreur test_moyenne_col_non_num")
  



  def test_moyenne_float(self):
    attendu = 5239.85
    liste_rajout_liste = [('Simple','Bonjour',555.34),('Difficile','Aurevoir',9.6),
                            ('Moyen','Salut',0.445),('Present','Absent',20394)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_float")

    attendu = 5239.84
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',9.1),
                            ('Moyen','Salut',0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, 
                     "Erreur test_moyenne_float")

  

  def test_moyenne_float_negatif(self):
    attendu = 5235.19
    liste_rajout_liste = [('Simple','Bonjour',555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, 
                     "Erreur test_moyenne_float_negatif")

    attendu = -5239.84
    liste_rajout_liste = [('Simple','Bonjour',-555.5),('Difficile','Aurevoir',-9.1),
                            ('Moyen','Salut',-0.2),('Present','Absent',-20394.563)]          
    liste = pandas.DataFrame(liste_rajout_liste, columns=['Attendu','Capacité','Montant'])
    self.assertEqual(moyenne(liste,'Montant'), attendu, 
                     "Erreur test_moyenne_float")


  """
  Étape 7 avec pandas
  """
  """
  FONCTION ordonne(S i , nomDeColonne, sens)
  """
  def test_ordonne_base(self):
    liste_rajout = [('P01','Chaise',250),('P04','Lampe',100),('P05','Lit',250),
               ('P02','Table',1000),('P03','Tabouret',50)]
    attendu = pandas.DataFrame(liste_rajout, columns=["copro",'libelle',"pu"])
    self.assertTrue(attendu.equals(ordonne(S3_test,'libelle','croissant')), 
                    "Erreur ordonne S2")


  def test_ordonne_vide(self):
    liste = pandas.DataFrame(columns=["copro",'libelle',"pu"])
    attendu = pandas.DataFrame(columns=["copro",'libelle',"pu"])
    self.assertTrue(attendu.equals(ordonne(liste,'libelle','croissant')), 
                    "Erreur ordonne_vide 1")

    liste_rajout = [('','',''),('','',''),('','','')]
    liste = pandas.DataFrame(liste_rajout,columns=["copro",'libelle',"pu"])
    attendu = pandas.DataFrame(liste_rajout,columns=["copro",'libelle',"pu"])
    self.assertTrue(attendu.equals(ordonne(liste,'libelle','decroissant')), 
                    "Erreur ordonne_vide 2")



  def test_ordonne_mal_orthographié(self):
    attendu = 'Votre sens est faux ou mal orthographié'

    self.assertEqual(ordonne(S2_test,'qte','decrissant'), attendu,
                     "Erreur ordonne_mal_orthographié 1")


    attendu = "qt n'est pas présent dans la DataFrame d'entrée"
    self.assertEqual(ordonne(S2_test,'qt','decroissant'), attendu,
                     "Erreur ordonne_mal_orthographié 2")


  def test_ordonne_un_element(self):
    liste_rajout = [('Simple','Bonjour',53)]
    liste = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    attendu = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne(liste,'Attendu','decroissant')), 
                    "Erreur ordonne_un_element 1")



  def test_ordonne_meme_element(self):
    liste_rajout = [('Simple','Bonjour',53),('Difficile','Bonjour',53),
                    ('Facile','Bonjour',-53),('Simple','Bonjour',53.7),
                    ('Oui','Bonjour',123)]
    liste = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    attendu = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne(liste,'Capacité','croissant')), 
                    "Erreur ordonne_meme_element 1")



  def test_ordonne_int(self):
    liste_rajout = [('P02','Table',1000),('P01','Chaise',250),
               ('P05','Lit',250),('P04','Lampe',100),('P03','Tabouret',50)]
    attendu = pandas.DataFrame(liste_rajout,columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(ordonne(S3_test,'pu','decroissant')), 
                    "Erreur ordonne_int 1")

    liste_rajout = [(1,'P02',1),(1,'P04',1),(2,'P04',1),
                    (3,'P03',1),(6,'P01',1),(4,'P04',2),
               (5,'P02',2),(1,'P01',4),(2,'P03',6)]
    attendu = pandas.DataFrame(liste_rajout,columns=['nufact','copro','qte'])
    self.assertTrue(attendu.equals(ordonne(S2_test,'qte','croissant')), 
                    "Erreur ordonne_int 2")



  def test_ordonne_string(self):
    liste_rajout = [('P03','Tabouret',50),
               ('P02','Table',1000),('P05','Lit',250),
               ('P04','Lampe',100),('P01','Chaise',250)]
    attendu = pandas.DataFrame(liste_rajout,columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(ordonne(S3_test,'libelle','decroissant')), 
                    "Erreur ordonne_string S3")



  def test_ordonne_float(self):
    liste_rajout_attendu= [('Moyen','Salut',0.445),
               ('Toujours','Réfléchir',9.6),('Difficile','Aurevoir',12),
               ('Simple','Bonjour',555.34),('Present','Absent',20394)]
    liste_rajout_liste = [('Simple','Bonjour',555.34),
             ('Difficile','Aurevoir',12),('Moyen','Salut',0.445),
             ('Present','Absent',20394),('Toujours','Réfléchir',9.6)]
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne(liste,'Montant','croissant')), 
                    "Erreur ordonne_float 1")

    liste_rajout_attendu = [('Present','Absent',20394.563),
               ('Simple','Bonjour',555.5),('Difficile','Aurevoir',12),
             ('Toujours','Réfléchir',9.6),('Moyen','Salut',0.2)]
    liste_rajout_liste = [('Simple','Bonjour',555.5),
             ('Difficile','Aurevoir',12),('Moyen','Salut',0.2),
             ('Present','Absent',20394.563),('Toujours','Réfléchir',9.6)]
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne(liste,'Montant','decroissant')), 
                    "Erreur ordonne_float 2")



  def test_ordonne_negatif(self):
    liste_rajout_attendu = [('Present','Absent',20394),
               ('Simple','Bonjour',555),('Moyen','Salut',-150),
               ('Difficile','Aurevoir',-600)]
    liste_rajout_liste = [('Simple','Bonjour',555),
             ('Difficile','Aurevoir',-600),('Moyen','Salut',-150),
             ('Present','Absent',20394)]
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne(liste,'Montant','decroissant')), 
                    "Erreur ordonne_negatif 1")


    liste_rajout_attendu = [('Present','Absent',-20394),
               ('Difficile','Aurevoir',-600),('Simple','Bonjour',-555),
             ('Moyen','Salut',-150)]
    liste_rajout_liste = [('Simple','Bonjour',-555),
             ('Difficile','Aurevoir',-600),('Moyen','Salut',-150),
             ('Present','Absent',-20394)]
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne(liste,'Montant','croissant')), 
                    "Erreur ordonne_negatif 1")




  
  """
  FONCTION ordonne_multiple(S i , [liste de nomDeColonne], sens)
  """
  def test_ordonne_multiple_base(self):
    liste_rajout = [(2,'P03',6),(1,'P01',4),(4,'P04',2),
               (5,'P02',2),(1,'P04',1),(2,'P04',1),(3,'P03',1),(1,'P02',1),
               (6,'P01',1)]
    attendu = pandas.DataFrame(liste_rajout, columns=['nufact','copro','qte'])
    self.assertTrue(attendu.equals(ordonne_multiple(S2_test,['qte','copro'],'decroissant')), 
                    "Erreur ordonne_multiple_base S2")



  def test_ordonne_multiple_vide(self):
    liste = pandas.DataFrame(columns=["copro",'libelle',"pu"])
    attendu = pandas.DataFrame(columns=["copro",'libelle',"pu"])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['libelle'],'croissant')), 
                    "Erreur ordonne_multiple_vide 1")

    liste_rajout = [('','',''),('','',''),('','','')]
    liste = pandas.DataFrame(liste_rajout,columns=["copro",'libelle',"pu"])
    attendu = pandas.DataFrame(liste_rajout,columns=["copro",'libelle',"pu"])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['libelle','pu'],'decroissant')), 
                    "Erreur ordonne_vide 2")




  def test_ordonne_multiple_mal_orthographié(self):
    attendu = 'Votre sens est faux ou mal orthographié'
    self.assertEqual(ordonne_multiple(S2_test, ['qte','copro'],'decrissant'), attendu, 
    "Erreur test_ordonne_multiple_mal_orthographié S2")


  def test_ordonne_multiple_un_element(self):
    liste_rajout = [('Simple','Bonjour',53)]
    liste = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    attendu = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Capacité','Attendu'],'croissant')), 
                    "Erreur ordonne_multiple_un_element")


  def test_ordonne_multiple_meme_element(self):
    liste_rajout = [('Simple','Bonjour',53),('Difficile','Bonjour',53),('Facile','Bonjour',53),
             ('Simple','Bonjour',53),('Oui','Bonjour',53)]
    liste = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    attendu = pandas.DataFrame(liste_rajout,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Montant','Capacité'],'decroissant')), 
                    "Erreur ordonne_multiple_meme_element")


  def test_ordonne_multiple_int(self):
    liste_rajout = [('P02','Table',1000),('P05','Lit',250),('P01','Chaise',250),
             ('P04','Lampe',100),('P03','Tabouret',50)]
    attendu = pandas.DataFrame(liste_rajout,columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(ordonne_multiple(S3_test,['pu','copro'],'decroissant')), 
                    "Erreur ordonne_multiple_int S3")

    liste_rajout = [(6,'P01',1),(1,'P02',1),(3,'P03',1),
             (1,'P04',1),(2,'P04',1),(5,'P02',2),(4,'P04',2),
               (1,'P01',4),(2,'P03',6)]
    attendu = pandas.DataFrame(liste_rajout,columns=['nufact','copro','qte'])
    self.assertTrue(attendu.equals(ordonne_multiple(S2_test,['qte','copro'],'croissant')), 
                    "Erreur ordonne_multiple_int S2")



  def test_ordonne_multiple_string(self):
    liste_rajout = [('P03','Tabouret',50),('P02','Table',1000),('P05','Lit',250),
             ('P04','Lampe',100),('P01','Chaise',250)]
    attendu = pandas.DataFrame(liste_rajout,columns=['copro','libelle','pu'])
    self.assertTrue(attendu.equals(ordonne_multiple(S3_test,['libelle'],'decroissant')), 
                    "Erreur ordonne_multiple_int S3")


  def test_ordonne_multiple_float(self):
    liste_rajout_attendu= [('Present','Absent',20394.00),('Simple','Bonjour',555.34),
                           ('Toujours','Réfléchir',9.60),
                          ('Difficile','Salut',12.00),('Moyen','Salut',12.44)]
    liste_rajout_liste=[('Simple','Bonjour',555.34),
                        ('Difficile','Salut',12.00),
                        ('Moyen','Salut',12.44),
                        ('Present','Absent',20394.00),
                        ('Toujours','Réfléchir',9.60)]
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Capacité','Montant'],'croissant')), 
                    "Erreur ordonne_multiple_float 1")


    liste_rajout_attendu = [('Present','Absent',20394.56),
               ('Simple','Bonjour',555.50),('Difficile','Aurevoir',12.00),
             ('Toujours','Réfléchir',9.6),('Moyen','Salut',0.20)]

    liste_rajout_liste = [('Simple','Bonjour',555.50),
             ('Difficile','Aurevoir',12.00),('Moyen','Salut',0.20),
             ('Present','Absent',20394.56),('Toujours','Réfléchir',9.60)]

    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Montant'],'decroissant')), 
                    "Erreur ordonne_multiple_float 2")


  def test_ordonne_multiple_negatif(self):
    liste_rajout_attendu = [('Present','Absent',20394),
               ('Simple','Bonjour',555),('Moyen','Salut',-150),
               ('Difficile','Aurevoir',-600)]
    liste_rajout_liste = [('Simple','Bonjour',555),
             ('Difficile','Aurevoir',-600),('Moyen','Salut',-150),
             ('Present','Absent',20394)]

    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Montant','Attendu'],'decroissant')), 
                    "Erreur ordonne_multiple_negatif 1")


    liste_rajout_attendu = [('Present','Absent',-20394),
               ('Simple','Bonjour',-555),
               ('Moyen','Salut',-150)]
    liste_rajout_liste = [('Simple','Bonjour',-555),
             ('Moyen','Salut',-150),
             ('Present','Absent',-20394)]

    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Montant'],'croissant')), 
                    "Erreur ordonne_multiple_negatif 2")



  def test_ordonne_multiple_melange(self):
    liste_rajout_attendu = [('Present','Absent',20394.00),
               ('Simple','Bonjour',555.76),('Moyen','Salut',-150.00),
               ('Difficile','Aurevoir',-600.00)]
    liste_rajout_liste = [('Simple','Bonjour',555.76),
             ('Difficile','Aurevoir',-600.00),('Moyen','Salut',-150.00),
             ('Present','Absent',20394.00)]

    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Montant','Attendu'],'decroissant')), 
                    "Erreur ordonne_multiple_melange 1")


    liste_rajout_attendu = [('Simple','Bonjour',-555.00),
               ('Present','Absent',-20394.99),('Moyen','Merci',0.09),
               ('Moyen','Salut',-150.10),('Difficile','Aurevoir',-600.00)]

    liste_rajout_liste = [('Simple','Bonjour',-555.00),
             ('Difficile','Aurevoir',-600.00),('Moyen','Salut',-150.10),
             ('Moyen','Merci',0.09),('Present','Absent',-20394.99)]
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['Attendu','Capacité','Montant'])
    liste = pandas.DataFrame(liste_rajout_liste,columns=['Attendu','Capacité','Montant'])
    self.assertTrue(attendu.equals(ordonne_multiple(liste,['Attendu','Montant'],'decroissant')), 
                    "Erreur ordonne_multiple_melange 2")

  
  """
  Étape 8 avec pandas
  """
  """
  FONCTION jointure(S i , S j , nomDeColonne)
  """
  def test_jointure_base(self):
    liste_rajout = [(1,'04/04/2019',2100,'P02',1),
                    (1,'04/04/2019',2100,'P01',4),
                    (1,'04/04/2019',2100,'P04',1),
                    (2,'11/10/2019',400,'P03',6),
                    (2,'11/10/2019',400,'P04',1),
                    (3,'12/11/2019',50,'P03',1),
                    (4,'31/12/2019',200,'P04',2),
                    (5,'02/01/2020',2000,'P02',2),
                    (6,'12/02/2020',250,'P01',1)]
    attendu = pandas.DataFrame(liste_rajout,
                      columns=['nufact','datefact','montant','copro','qte'])
    self.assertTrue(attendu.equals(jointure(S1_test, S2_test,'nufact')), 
                   "Erreur test_jointure_base S1 S2")


    liste_rajout = [(1,'P02',1,'Table',1000),
               (1,'P01',4,'Chaise',250),
               (1,'P04',1,'Lampe',100),
               (2,'P03',6,'Tabouret',50),
               (2,'P04',1,'Lampe',100),
               (3,'P03',1,'Tabouret',50),
               (4,'P04',2,'Lampe',100),
               (5,'P02',2,'Table',1000),
               (6,'P01',1,'Chaise',250)]
    attendu = pandas.DataFrame(liste_rajout,
              columns=['nufact','copro','qte','libelle','pu'])
    self.assertTrue(attendu.equals(jointure(S2_test, S3_test,'copro')), 
                   "Erreur test_jointure_base S2 S3")



    liste_rajout = [(1,'04/04/2019',2100,'P02',1,'Table',1000),
               (1,'04/04/2019',2100,'P01',4,'Chaise',250),
               (1,'04/04/2019',2100,'P04',1,'Lampe',100),
               (2,'11/10/2019',400,'P03',6,'Tabouret',50),
               (2,'11/10/2019',400,'P04',1,'Lampe',100),
               (3,'12/11/2019',50,'P03',1,'Tabouret',50),
               (4,'31/12/2019',200,'P04',2,'Lampe',100),
               (5,'02/01/2020',2000,'P02',2,'Table',1000),
               (6,'12/02/2020',250,'P01',1,'Chaise',250)]

    attendu = pandas.DataFrame(liste_rajout,
              columns=['nufact','datefact','montant','copro','qte','libelle','pu'])
    self.assertTrue(attendu.equals(jointure(S1_test,
                    jointure(S2_test, S3_test,'copro'),'nufact')), 
                   "Erreur test_jointure_base S2 S3")



  def test_jointure_colonne_non_valide(self):
    attendu = "copo n'est pas présent dans la première DataFrame d'entrée"
    self.assertEqual(jointure(S2_test, S3_test,'copo'), attendu, 
                     "Erreur test_jointure_colonne_non_valide S2 S3 1")

    attendu = "qte n'est pas présent dans la deuxième DataFrame d'entrée"
    self.assertEqual(jointure(S2_test, S3_test,'qte'), attendu, 
                     "Erreur test_jointure_colonne_non_valide S2 S3 2")

  def test_jointure_vide(self):
    liste_1 = pandas.DataFrame(columns=[])
    liste_2 = pandas.DataFrame(columns=[])
    attendu = pandas.DataFrame(columns=[])
    self.assertTrue(attendu.equals(jointure(liste_1, liste_2,'copro')), 
                   "Erreur test_jointure_vide liste1 liste2 1")


    liste_2_rajout = [(1,'04/04/2019',2100),
               (1,'04/04/2019',2100),
               (1,'04/04/2019',2100),
               (2,'11/10/2019',400),
               (2,'11/10/2019',400),
               (3,'12/11/2019',50)]
    liste_rajout_attendu = [(1,'04/04/2019',2100),
               (1,'04/04/2019',2100),
               (1,'04/04/2019',2100),
               (2,'11/10/2019',400),
               (2,'11/10/2019',400),
               (3,'12/11/2019',50)]


    liste_2 = pandas.DataFrame(liste_2_rajout,
                      columns=['nufact','datefact','montant'])
    attendu = pandas.DataFrame(liste_rajout_attendu,
                      columns=['nufact','datefact','montant'])
    self.assertTrue(attendu.equals(jointure(liste_1, liste_2,'nufact')), 
                   "Erreur test_jointure_vide liste1 liste2 2")



    liste_2_rajout = [('','',''),('','',''),
               ('','',''),('','','')]

    liste_rajout_attendu = [('','',''),('','',''),
               ('','',''),('','','')]

    liste_2 = pandas.DataFrame(liste_2_rajout,columns=['','',''])
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['','',''])
    self.assertTrue(attendu.equals(jointure(liste_1, liste_2,'')), 
                   "Erreur test_jointure_vide liste1 liste2 3")



    liste_2_rajout = [('','',''),('','',''),
               ('','',''),('','','')]

    liste_rajout_attendu = [('','',''),('','',''),
               ('','',''),('','','')]

    liste_1 = pandas.DataFrame(columns=['archi','voiture'])
    liste_2 = pandas.DataFrame(liste_2_rajout,
                          columns=['nufact','base','archi'])
    attendu = pandas.DataFrame(liste_rajout_attendu,
                  columns=['nufact','base','archi'])

    self.assertTrue(attendu.equals(jointure(liste_1, liste_2,'archi')), 
                   "Erreur test_jointure_vide liste1 liste2 3")



  def test_jointure_random(self):
    liste_1_rajout = [(1,'04/04/2019',2100),
               (2,'11/10/2019',400),
               (3.78,'12/11/2019',50.9),
               (5,'02/01/2020',2000),
               (-7,'',-444)]
    liste_2_rajout = [(1,'P02',1),
               (1,'P01',4.8),
               (1,'P04',1),
               (2,'P03',6),
               (3.78,'P03',1),
               (5,'P02',2),
               (-7,'P04',2)]


    liste_rajout_attendu = [(1,'04/04/2019',2100,'P02',1),
               (1,'04/04/2019',2100,'P01',4.8),
               (1,'04/04/2019',2100,'P04',1),
               (2,'11/10/2019',400,'P03',6),
               (3.78,'12/11/2019',50.9,'P03',1),
               (5,'02/01/2020',2000,'P02',2),
               (-7,'',-444,'P04',2)]

    liste_1 = pandas.DataFrame(liste_1_rajout,
                columns=['nufact','datefact','montant'])
    liste_2 = pandas.DataFrame(liste_2_rajout,
                  columns=['nufact','copro','qte'])
    attendu = pandas.DataFrame(liste_rajout_attendu,
              columns=['nufact','datefact','montant','copro','qte'])

    self.assertTrue(attendu.equals(jointure(liste_1, liste_2,'nufact')), 
                   "Erreur test_jointure_vide liste1 liste2 3")




    liste_1_rajout = [(1,'04/04/2019',2100),
               (2,'11/10/2019',400),
               (3.78,'12/11/2019',50.9),
               (5,'02/01/2020',2000)]


    liste_3_rajout = [('04/04/2019','Natation'),
               ('11/10/2019','Volleyball'),
               ('11/10/2019','Tir à larc'),
               ('12/11/2019','Escalade'),
               ('02/01/2020','Judo'),
               ('02/01/2020','Gym')]

    liste_rajout_attendu = [(1,'04/04/2019',2100,'Natation'),
               (2,'11/10/2019',400,'Volleyball'),
               (2,'11/10/2019',400,'Tir à larc'),
               (3.78,'12/11/2019',50.9,'Escalade'),
               (5,'02/01/2020',2000,'Judo'),
               (5,'02/01/2020',2000,'Gym')]




    liste_1 = pandas.DataFrame(liste_1_rajout,
                    columns=['nufact','datefact','montant'])
    liste_3 = pandas.DataFrame(liste_3_rajout,
                    columns=['datefact','activités'])
    attendu = pandas.DataFrame(liste_rajout_attendu,
                    columns=['nufact','datefact','montant','activités'])

    self.assertTrue(attendu.equals(jointure(liste_1, liste_3,'datefact')), 
                   "Erreur test_jointure_vide liste1 liste2 3")


 
  """
  FONCTION selection_simple avec comme argument jointure (fiche etape)
  """
  def test_selection_simple_jointure_1(self):
    liste_rajout_attendu = [(1,'04/04/2019',2100,'P02',1,'Table',1000),
               (1,'04/04/2019',2100,'P01',4,'Chaise',250),
               (1,'04/04/2019',2100,'P04',1,'Lampe',100)]

    attendu = pandas.DataFrame(liste_rajout_attendu,
                      columns=['nufact','datefact','montant','copro','qte','libelle','pu'])
    self.assertTrue(attendu.equals(selection_simple(jointure(S1_test, jointure(S2_test, 
                                                                               S3_test,
                                                'copro'),'nufact'),
                                      'datefact','=','04/04/2019')), 
                   "Erreur test_selection_simple_jointure S1 S2 S3")
    
  """
  FONCTION projection_simple avec comme argument selection_simple et
  jointure (fiche etape)
  """
  def test_projection_selection_simple_jointure_2(self):
    liste_rajout_attendu = [('Table'),
               ('Chaise'),
               ('Lampe')]
    attendu = pandas.DataFrame(liste_rajout_attendu,columns=['libelle'])
    self.assertTrue(attendu.equals(projection_simple(selection_simple(jointure(S1_test, 
                                                        jointure(S2_test, S3_test,
                                                                 'copro'),
                                                        'nufact'),
                                                        'datefact','=','04/04/2019'),
                                                     'libelle' )), 
                   "Erreur test_selection_simple_jointure S1 S2 S3")





if __name__ == '__main__':

  if len(sys.argv) == 4:
    data_1,data_2,data_3=chargement_donnees(sys.argv[1],sys.argv[2],sys.argv[3])
    """Prompt"""

    """
    structures va permettre de faire le choix de structure lors du choix de fonction fait
    par l'utilisateur, car lors de la demande l'utilisateur va rentrer son choix et son
    choix va être sous forme de string alors que l'on souhaite que lorsqu'il choisit
    son choix fasse référence aux listes de structures déjà existante.
    """

    structures = [data_1, data_2, data_3]

    def affichage_choix_colonne(choix_structure):
      print("Vous avez le choix entre les colonnes suivantes:\n")
      if choix_structure == 0:
        for i in range(data_1.shape[1]):
          print(data_1.columns.values[i])

      elif choix_structure == 1:
        for i in range(data_2.shape[1]):
          print(data_2.columns.values[i])

      elif choix_structure == 2:
        for i in range(data_3.shape[1]):
          print(data_3.columns.values[i])
      print("\n")

    def isnumber(n):
      for i in range(len(n)):
        if ( n[i].isdecimal() or n[i] == '-'):
          continue 
        elif ( n[i] == '.' ):
            return "f"
        else:
            return 's'
      return 'i'

    choix_fonction = ['projection_simple','projection_multiple','projection_simple_distinct',
                    'projection_multiple_distinct','selection_simple','selection_multiple',
                    'min','max','compte','somme','moyenne','ordonne','ordonne_multiple',
                    'jointure']

    print("Voici les différentes fonctions possibles:")
    for i in range (len(choix_fonction)):
      print(choix_fonction[i])
    choix_utilisateur = input("Veuillez choisir une fonction (Q pour sortir): ")

    while choix_utilisateur != "Q":

      """On demande quel DataFrame on souhaite utilisé, nom_structure va renvoyer la
      structure demandé"""
      index_structure = input("Indice de la DataFrame (0 pour data_1, 1 pour data_2, 2 pour data_3): ")
      bien_rentre = isnumber(index_structure)

      while bien_rentre == 's' or bien_rentre == 'f' or  int(index_structure) < 0 or int(index_structure) >= 3:
        index_structure = input(
          "L'indice de votre DataFrame doit être égale à 0 pour data_1, 1 pour data_2 et 2 pour data_3: ")
        bien_rentre = isnumber(index_structure)

      index = int(index_structure)
      structure_utilise = structures[index] 
      affichage_choix_colonne(index)

      if choix_utilisateur == "projection_simple":
        choix_colonne = input("Choix de la colonne: ")

        resultat = projection_simple(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1) + ","
               + choix_colonne + "):\n", resultat)

      elif choix_utilisateur == "projection_multiple":
        liste_colonnes_choisis = []
        choix_colonne = input(
          "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
        while choix_colonne != 'S':
          liste_colonnes_choisis.append(choix_colonne)
          choix_colonne = input(
            "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
        resultat = projection_multiple(structure_utilise,liste_colonnes_choisis)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1) + ","
               + choix_colonne + "):\n", resultat)

      elif choix_utilisateur == "projection_simple_distinct":
        choix_colonne = input("Choix de la colonne: ")
        resultat = projection_simple_distinct(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1) + "," 
              + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "projection_multiple_distinct":
        liste_colonnes_choisis = []
        choix_colonne = input(
          "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
        while choix_colonne != 'S':
          liste_colonnes_choisis.append(choix_colonne)
          choix_colonne = input(
            "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
        resultat = projection_multiple_distinct(structure_utilise,liste_colonnes_choisis)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1) + ","
              + choix_colonne + "):\n", resultat)

      elif choix_utilisateur == "selection_simple":
        choix_colonne = input("Choix de la colonne: ")
        choix_operateur = input("Choix de l'opérateur: ")
        choix_valeur = input("Choix de la valeur qui servira pour la comparaison: ")
        if isnumber(choix_valeur) == 'i':
          choix_valeur = int(choix_valeur)
        elif isnumber(choix_valeur) == 'f':
          choix_valeur = float(choix_valeur)
        resultat = selection_simple(structure_utilise, choix_colonne, choix_operateur, choix_valeur)

        print("Résultat pour "+ choix_utilisateur + "(data_" + str(index+1) + ","
               + choix_colonne + ", " + choix_operateur + ", " + str(choix_valeur) +
               "):\n", resultat)

      elif choix_utilisateur == "selection_multiple":
        liste_comparaison = []
        choix_colonne = input(
          "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
        choix_operateur = input("Rentrer l'opérateur souhaitée: ")
        choix_valeur = input("Rentrer la valeur à comparer: ")

        if isnumber(choix_valeur) == 'i':
          choix_valeur = int(choix_valeur)
        elif isnumber(choix_valeur) == 'f':
          choix_valeur = float(choix_valeur)

        while choix_colonne != 'S':
          liste_comparaison.append((choix_colonne,choix_operateur,choix_valeur))
          choix_colonne = input(
            "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
          if choix_colonne == 'S':
            break
          choix_operateur = input("Rentrer l'opérateur souhaitée: ")
          choix_valeur = input("Rentrer la valeur à comparer: ")
          if isnumber(choix_valeur) == 'i':
            choix_valeur = int(choix_valeur)
          elif isnumber(choix_valeur) == 'f':
            choix_valeur = float(choix_valeur)
        operateur_booleen = input("Choix opérateur entre and et or: ")
        resultat = selection_multiple(structure_utilise, liste_comparaison, operateur_booleen)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
              + "," + str(liste_comparaison) + "," + str(operateur_booleen) + "):\n", resultat)


      elif choix_utilisateur == "min":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = min(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
              +"," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "max":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = max(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
              + "," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "compte":
        choix_colonne = input("Choix de la colonne: ")
        resultat = compte(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
              + ","+ choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "somme":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = somme(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
              + "," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "moyenne":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = moyenne(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
              + "," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "ordonne":
        choix_colonne = input("Choix de la colonne: ")
        sens = input("croissant ou decroissant: ")
        resultat = ordonne(structure_utilise,choix_colonne,sens)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
            + "," + choix_colonne + ", " + sens+ "):\n", resultat)

      elif choix_utilisateur == "ordonne_multiple":
        liste_colonne = []
        choix_colonne = input("Rentrer le nom d'une colonne: ")
        while choix_colonne != 'S':
          liste_colonne.append((choix_colonne))
          choix_colonne = input(
          "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
          if choix_colonne == 'S':
            break

        sens = input("croissant ou decroissant: ")
        resultat = ordonne_multiple(structure_utilise,liste_colonne,sens)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1) 
              + "," + choix_colonne + ", " + sens+ "):\n", resultat)

      elif choix_utilisateur == "jointure":

        index_structure_2 = input(
          "Indice de la 2ème DataFrame (0 pour data_1, 1 pour data_2, 2 pour data_3): ")
        bien_rentre_2 = isnumber(index_structure_2)
        while bien_rentre_2 == 's' or bien_rentre_2 == 'f' or int(index_structure_2) < 0 or int(index_structure_2) > 3:
          index_structure_2 = input(
            "L'indice de votre DataFrame doit être égale à 0 pour data_1, 1 pour data_2 et 2 pour data3: ")
          bien_rentre_2 = isnumber(index_structure_2)

        index_2 = int(index_structure_2)
        structure_utilise_2 = structures[index_2]
        affichage_choix_colonne(index_2)
        choix_colonne = input("Choix de la colonne: ")

        resultat = jointure(structure_utilise, structure_utilise_2, choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(data_" + str(index+1)
              + "," + "s" + str(index_2+1) + ", " 
              + choix_colonne +  "):\n", resultat)



      else:
        print("La fonction: "+ choix_utilisateur + " n'exsite pas.")
        print("Veuillez réitéré.")

      choix_utilisateur = input("Souhaitez-vous tester une autre fonction? (oui/non): ")
      if choix_utilisateur == 'non':
        break
      print("Voici les différentes fonctions possibles:")
      for i in range (len(choix_fonction)):
        print(choix_fonction[i])
      choix_utilisateur = input("Veuillez choisir une fonction(Q pour sortir): ") 

    unittest.main(argv=sys.argv[:1])

  elif len(sys.argv) != 1 :
    print("Vous devez rentrer 3 arguments ou alors aucun arguemnt")
  else:
    unittest.main()

