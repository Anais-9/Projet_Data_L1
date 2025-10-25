import csv
import unittest
import sys

"""Étape 3"""

"""
  Cette fonction va charger les données de 3 fichiers dans 3 structures de
  liste de liste.

  Paramètre(s) :
      chemin_fichier_csv1 (string): fichier csv qui va être chargé dans une structure
                                     de liste de liste
      chemin_fichier_csv2 (string): fichier csv qui va être chargé dans une structure 
                                    de liste de liste
      chemin_fichier_csv3 (string): fichier csv qui va être chargé dans une structure 
                                    de liste de liste

  Résultat :
      S_1 (list): structure qui a chargé un fichier csv
      S_2 (list): structure qui a chargé un fichier csv
      S_3 (list): structure qui a chargé un fichier csv
"""

def chargement_donnees(chemin_fichier_csv1,chemin_fichier_csv2,chemin_fichier_csv3):
    """Ouvre le fichier en mode lecture"""
    fichier_1 = open(chemin_fichier_csv1,'r',newline='',encoding='utf-8-sig')
    """lit les lignes du fichier et les renvoie sous forme de liste"""
    reader_1 = csv.reader(fichier_1, delimiter=';')
    """permet de mettre sous forme de liste"""
    S_1 = list(reader_1)

    fichier_2 = open(chemin_fichier_csv2,'r',newline='',encoding='utf-8-sig')
    reader_2 = csv.reader(fichier_2, delimiter=';') 
    S_2 = list(reader_2)


    fichier_3 = open(chemin_fichier_csv3,'r',newline='',encoding='utf-8-sig')
    reader_3 = csv.reader(fichier_3, delimiter=';') 
    S_3 = list(reader_3) 

    return S_1,S_2,S_3




"""Étape 4"""

"""
  Cette fonction va renvoyer l'indice/index de l'entete qui est dans la liste

  Paramètre(s) :
      liste (list): liste contenant seulement des entêtes
      entete (string): chaine de caractère dont on souhaite connaître l'indice
                    dans la liste

  Résultat :
      i (int): indice de l'entête dans la liste
"""

def demande_index(liste,entete):
  """La boucle for va parcourir la liste d'entete jusqu'à trouvé l'entếte recherchée."""
  for i in range(len(liste)):
    if liste[i] == entete:
      return i


"""
  Cette fonction va renvoyer S, où S est une structure composée de la colonne passée
  en paramètre, avec toutes les données correspondantes.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                  colonne(s) dont on souhaite récupérer une unique colonne
      nomDeColonne (string): nom de la colonne que l'on souhaite récupérer de la liste

  Résultat :
      liste_renvoie (list): renvoie la liste de la colonne voulue.
"""

def projection_simple(Si ,nomDeColonne): 
  liste_renvoie = []

  """On vérifie que le nom de la colonne existe bien dans la liste
  donnée et que Si n'est pas vide"""
  if Si == liste_renvoie:
    return liste_renvoie
  if nomDeColonne == '' or nomDeColonne not in Si[0]:
     return "L'entete '" + nomDeColonne + "' n'existe pas dans la liste donné en paramètre"


  """Cette boucle creer l'ensemble des sous listes necessaires"""
  for i in range(len(Si)):
    liste_renvoie.append([])

  """on va chercher l'index du nom de la colonne afin d'aller chercher tout les
    éléments de cette colonnes dans les autres sous listes"""
  index = demande_index(Si[0],nomDeColonne)

  """on va parcourir chacune des listes présente dans Si afin de récupérer les
  données de la colonne nomDeColonne"""
  for i in range(len(Si)):
    liste_renvoie[i].append(Si[i][index])

  return liste_renvoie



"""
  Cette fonction va renvoyer S, où S est une structure composée des colonnes passées
  en paramètres, avec toutes les données correspondantes.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                  colonne(s) dont on souhaite récupérer plusieurs ou une seule
                 colonne(s).
      liste_de_nomDeColonnes (list): liste de nom de colonne(s) que l'on souhaite
                                        récupérer de la liste.

  Résultat :
      liste_renvoie (list): renvoie la liste de colonne(s) voulue.

"""


def projection_multiple(Si,liste_de_nomDeColonnes):
  liste_renvoie = []


  """On vérifie que la liste de nom de colonne n'est pas vide"""
  if liste_de_nomDeColonnes == []:
    return liste_renvoie

  """Cette boucle crée l'ensemble des sous listes necessaires"""
  for i in range(len(Si)):
    liste_renvoie.append([])

  indice = 0
  """on va completer la liste à renvoyer colonne par colonne, c-a-d que d'abord
    on y met la colonne 1 puis la 2 puis la 3..."""
  while indice < len(liste_de_nomDeColonnes):
    """on va chercher les elements de la colonnes 1 à 1 dans les listes de 
    liste de Si"""
    liste_stock = projection_simple(Si,liste_de_nomDeColonnes[indice])

    """On vérifie que l'entete rentré dans la liste de nom de colonnes 
    existe bien"""
    if type(liste_stock) == str:
      return liste_stock

    """On ajoute chaque ligne de la colonne récupérer pzs liste_stock dans
    liste_renvoie"""
    for i in range(len(Si)):
      liste_renvoie[i] = liste_renvoie[i]+liste_stock[i]

    indice += 1

  return liste_renvoie


"""
  Cette fonction va renvoyer S, où S est une structure composée de la colonne passé
  en paramètre, avec toutes les données uniques correspondantes.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) dont on souhaite récupérer une unique colonne, avec
                 les données présentes une seule fois.
      nomDeColonne (string): nom de la colonne que l'on souhaite récupérer de la liste.

  Résultat :
      liste_renvoie (list): renvoie la liste avec les données unique de la
      colonne voulue.
"""

def projection_simple_distinct(Si , nomDeColonne):
  """on effectue une projection simple pour ensuite, avec le résultat obtenu éliminer
  les doublons"""
  Si = projection_simple(Si,nomDeColonne)

  if type(Si) == str:
    return Si

  liste_existant = []
  liste_renvoie = []

  """on va parcourir la liste produite avec projection simple et si la sous-liste n'est
  pas présente dans liste_existante alors la sous liste est ajouté à liste_renvoie"""
  for i in range(len(Si)):

    if Si[i][0] == '':
      continue 
    
    elif Si[i][0] not in liste_existant:
      if Si[i][0].upper() not in liste_existant:
        liste_renvoie.append(Si[i])
        liste_existant.append(Si[i][0])

  return liste_renvoie


"""
  Cette fonction va renvoyer S, où S est une structure composée des colonnes passées
  en paramètres, avec les données uniques correspondantes (lignes uniques).

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) dont on souhaite récupérer une ou plusieurs colonne(s),
                 avec les données présentes une seule fois.
      liste_de_nomDeColonne (list): liste de nom de colonne(s) que l'on souhaite
                                    récupérer de la liste.

  Résultat :
      liste_renvoie (list): renvoie la liste, avec les données unique, de(s)
      colonne(s) voulue.
"""

def projection_multiple_distinct(Si ,liste_de_nomDeColonnes):
  """on effectue une projection multiple pour ensuite, avec le résultat obtenu,
  éliminer les doublons"""
  Si = projection_multiple(Si,liste_de_nomDeColonnes)

  """On vérifie que la liste n'est pas vide et que les entetes sont bien présentes 
  dans Si"""
  if Si == []:
    return []
  elif type(Si) == str:
    return  Si


  """on va parcourir la liste produite avec projection multiple et si la sous-liste
  n'est pas présente dans liste_renvoie alors la sous liste est ajouté à 
  liste_renvoie"""
  liste_renvoie = []
  for i in range(len(Si)):
    if Si[i] not in liste_renvoie:
      liste_renvoie.append(Si[i])

  return liste_renvoie




"""Étape 5"""
"""
  Cette fonction va renvoyer S, où S est une structure composée de toutes les colonnes
  de Si mais ne possédant que les lignes correspondant à la sélection
  (nomDeColonne, opérateur, valeur).
  Les valeurs possibles de operateur sont : =, >, >=, <=, <>

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) dont on va comparer les éléments d'une colonne avec
                 une valeur et un opérateur rentrer eux aussi en paramètre.
      nomDeColonne (string): nom de la colonne sur laquelle on va effectuer
                             les comparaisons
      operateur (string): opérateur de comparaison entre les valeurs de la
                          colonne et la valeur passée en paramètre.
      valeur (string): valeur que l'on souhaite comparer aux éléments de la colonne.

  Résultat :
      liste_renvoie (list): renvoie la liste, avec les éléments de la colonnes
                            correspondant à valeur.
"""

def selection_simple(Si, nomDeColonne, operateur, valeur):
  """On place d'abord les entetes dans la liste"""
  liste_renvoie = [Si[0]]

  """On récupère l'index pour chercher les valeurs de la colonne voulue"""
  index = demande_index(Si[0], nomDeColonne)

  """Si il index = None alors l'entete est mal orthographié ou n'existe pas"""
  if index == None:
    return "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié"

  """On parcours les lignes de la liste en partant de 1 pour ne pas commencer par 
  les entetes"""
  for i in range(1,len(Si)):

    """Durant la comparaison, si on doit comparer des entiers ou des floats il faut 
    mettre les entiers venant de la liste en entier et les float venant de la liste
    en float"""
    if type(valeur) == int or type(valeur) == float:

      """On vérifie les différents opérateurs
       On verifie si l'opérateur est égal"""
      if operateur == "=":
        if float(Si[i][index]):
          if float(Si[i][index]) == valeur:
            liste_renvoie.append(Si[i])

        elif int(Si[i][index]):
           if int(Si[i][index]) == valeur:
            liste_renvoie.append(Si[i])

      #On verifie si l'opérateur est supérieur
      elif operateur == '>':
        if float(Si[i][index]):
          if float(Si[i][index]) > valeur:
            liste_renvoie.append(Si[i])

        elif int(Si[i][index]):
          if int(Si[i][index]) > valeur:
            liste_renvoie.append(Si[i])

      #On verifie si l'opérateur est supérieur ou égal
      elif operateur == '>=':
        if float(Si[i][index]):
          if float(Si[i][index]) >= valeur:
            liste_renvoie.append(Si[i])

        elif int(Si[i][index]):
          if int(Si[i][index]) >= valeur:
            liste_renvoie.append(Si[i])

      #On verifie si l'opérateur est inférieur
      elif operateur == '<':
        if float(Si[i][index]):
          if float(Si[i][index]) < valeur:
            liste_renvoie.append(Si[i])

        elif int(Si[i][index]):
          if int(Si[i][index]) < valeur:
            liste_renvoie.append(Si[i])

      #On verifie si l'opérateur est inférieur ou égal
      elif operateur == '<=':
        if float(Si[i][index]):
          if float(Si[i][index]) <= valeur:
            liste_renvoie.append(Si[i])

        elif int(Si[i][index]):
          if int(Si[i][index]) <= valeur:
            liste_renvoie.append(Si[i])

      #On verifie si l'opérateur est différent
      elif operateur == '<>':
        if float(Si[i][index]):
          if float(Si[i][index]) != valeur:
            liste_renvoie.append(Si[i])

        elif int(Si[i][index]):
          if int(Si[i][index]) != valeur:
            liste_renvoie.append(Si[i])

      else:
        return "Votre opérateur est incorrect"

    #Si ce l'element qu'on va comparer n'est ni un entier ni un float alors c'est un string
    else:
      if operateur == "=":
        if Si[i][index] == valeur:
          liste_renvoie.append(Si[i])

      elif operateur == '>':
        if Si[i][index] > valeur:
          liste_renvoie.append(Si[i])

      elif operateur == '>=':
        if Si[i][index] >= valeur:
           liste_renvoie.append(Si[i])


      elif operateur == '<':
        if Si[i][index] < valeur:
          liste_renvoie.append(Si[i])

      elif operateur == '<=':
        if Si[i][index] <= valeur:
          liste_renvoie.append(Si[i])


      elif operateur == '<>':
        if Si[i][index] != valeur:  
          liste_renvoie.append(Si[i])

      else:
        return "Votre opérateur est incorrect"

  return liste_renvoie

"""
  Cette fonction va renvoyer S, où S est une structure composée de toutes les colonnes
  de Si mais ne possédant que les lignes correspondant à l'opérateur booléen appliqué 
  aux différentes sélections expriméesentre [ ].
  Les valeurs possibles de opérateurbooléen sont : and, or

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) dont on va comparer les valeurs présentes.
      liste (list): liste contenant les entetes, les opérateurs ainsi que les valeurs à
                utiliser pour la comparaison.
      operateurbooleen (string): nous indique si c'est un or ou un and qu'il faut 
                                utiliser.

  Résultat :
      liste_renvoie (list): renvoie la liste ayant subi les différentes comparaisons
                            souhaitées
"""

def selection_multiple(Si, liste, operateurbooleen):
  liste_renvoie = [Si[0]]
  liste_inter=[]

  if operateurbooleen == 'or':
    """On creer des sous-listes dans la liste à renvoyer"""
    for i in range (len(Si)):
      liste_renvoie.append([])
      
    for i in range(len(liste)):

      """On fait un selection_simple pour chaque 'critères' de la liste"""
      liste_inter = selection_simple(Si,liste[i][0],liste[i][1],liste[i][2])

      """Renvoie un message d'erreur si un des opérateurs (=,<,>,<=,>=,<>) est
      incorrect ou si une des entetes est mal orthographié ou n'existe pas"""
      if liste_inter == "Votre opérateur est incorrect":
        return "Un de vos opérateurs est incorrect"
      elif liste_inter == "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié":
        return "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié"

      for j in range(1,len(liste_inter)):
        """On vérifie que chaque ligne (sous-liste) n'est pas présente dans la liste 
        à renvoyer"""
        if liste_inter[j] not in liste_renvoie:
          for x in range(1,len(Si)):
            """"On va mettre la ligne (sous-liste) à la même place qu'elle aavit dans 
            Si"""
            if liste_inter[j] == Si[x]:
              liste_renvoie[x] = liste_inter[j]

    """On a creer le même nombre de [] dans liste_renvoie que dans Si mais pas toutes
    les lignes respctaient conditions de liste, il faut donc supprimer les [] qui 
    restent"""
    while [] in liste_renvoie:
      liste_renvoie.remove([])


  elif operateurbooleen == 'and':
    """On fait une première selection des valeurs avec la premières sous liste de 
    liste et sa condition dans sa  colonne voulu"""
    liste_renvoie = selection_simple(Si, liste[0][0], liste[0][1], liste[0][2])

    if liste_renvoie == "Votre opérateur est incorrect":
        return "Un de vos opérateurs est incorrect"
    elif liste_renvoie == "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié":
        return "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié"

    for i in range (1,len(liste)):
      """Dans la première liste_renvoie répondant à la première condition de liste,
      on veut garder seulement les lignes (sous-listes) répondant aux autres conditions,
      on va donc mettre liste_renvoie pour le paramètre liste de selection_simple"""
      liste_renvoie = selection_simple(liste_renvoie, liste[i][0], liste[i][1], 
                                       liste[i][2])

      if liste_renvoie == "Votre opérateur est incorrect":
        return "Un de vos opérateurs est incorrect"
      elif liste_renvoie == "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié":
        return "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié"

  else:
    return "Votre opérateur booleen n'est pas bon, veuillez entrer 'and' ou 'or' "

  return liste_renvoie



"""Etape 6"""
"""
  Cette fonction permet de determiner le minimum d'une colonne.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va récupérer l'élément le plus petit de la 
                 colonne voulue.
      nomDeColonne (string): nom de la colonne où l'on veut récupérer le minimum.

  Résultat :
      valeur_min (int): renvoie la valeur minimum de la colonne voulue.
"""

def min(Si, nomDeColonne):
  if len(Si) == 1 or Si == [] or Si == [[]]:
    return []

  index = demande_index(Si[0], nomDeColonne)

  """Dans la liste les éléments sont sous formes de string il faut donc les mettres en 
  float ou int"""
  if float(Si[1][index]):
    valeur_min = float(Si[1][index])
  elif int(Si[1][index]) or int(Si[1][index]) == 0:
    valeur_min = int(Si[1][index])

  """On effectue les comparaisons des différents éléments de la liste afin de trouver 
  le plus petit"""
  for i in range(2, len(Si)):
    if float(Si[i][index]):
      if float(Si[i][index]) < valeur_min:
        valeur_min = float(Si[i][index])
    elif int(Si[i][index]) or int(Si[i][index]) == 0:
      if int(Si[i][index]) < valeur_min:
        valeur_min = int(Si[i][index])

  return valeur_min


"""
  Cette fonction permet de determiner le maximum d'une colonne.

   Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va récupérer l'élément le plus grand de la 
                 colonne voulue.
      nomDeColonne (string): nom de la colonne où l'on veut récupérer le maximum.


  Résultat :
      valeur_max (int): renvoie la valeur maximum de la colonne voulue.
"""

def max(Si, nomDeColonne):
  if len(Si) == 1 or Si == [] or Si == [[]]:
    return []

  index = demande_index(Si[0], nomDeColonne)

  """Dans la liste les éléments sont sous formes de string il faut donc les mettres en 
  float ou int"""
  if float(Si[1][index]):
    valeur_max = float(Si[1][index])
  elif int(Si[1][index]) or int(Si[1][index]) == 0:
    valeur_max = int(Si[1][index])

  """On effectue les comparaisons des différents éléments de la liste afin de trouver 
  le plus grand"""
  for i in range(2,len(Si)):
    if float(Si[i][index]):
      if float(Si[i][index]) > valeur_max:
        valeur_max = float(Si[i][index])
    elif int(Si[i][index]) or int(Si[i][index]) == 0:
      if int(Si[i][index]) > valeur_max:
        valeur_max = int(Si[i][index])

  return valeur_max


"""
  Cette fonction permet de compter le nombre de valeurs non nulles dans une colonne.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va compter le nombre de valeurs non nulles.
      nomDeColonne (string): nom de la colonne où l'on va effectuer le comptage.

  Résultat :
      compteur (int): renvoie le nombre de valeurs non nulles de la colonne voulue.
"""

def compte(Si, nomDeColonne):
 if len(Si) == 1 or Si == [] or Si == [[]]:
    return 0

 index = demande_index(Si[0], nomDeColonne)
 compteur = 0

 for i in range(1,len(Si)):
   if Si[i][index] != '':
     compteur += 1

 return compteur

"""
  Cette fonction permet de calculer la somme des valeurs d'une colonne.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va faire la somme d'une colonne.
      nomDeColonne (string): nom de la colonne où l'on va faire la somme.

  Résultat :
      somme (int): renvoie la somme des valeurs de la colonne voulue.
"""

def somme(Si, nomDeColonne):
  if len(Si) == 1 or Si == [] or Si == [[]]:
    return 0

  index = demande_index(Si[0], nomDeColonne)
  somme = 0

  for i in range(1,len(Si)):
    if Si[i][index] != '':
      if float(Si[i][index]):
        somme += float(Si[i][index])

      elif int(Si[i][index]):
        somme += int(Si[i][index])

  return round(somme,3)


"""
  Cette fonction permet de calculer la moyenne des valeurs d'une colonne.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), où l'on va faire la moyenne d'une colonne.
      nomDeColonne (string): nom de la colonne où l'on va faire la moyenne.

  Résultat :
      moyenne (int): renvoie la moyenne des valeurs de la colonne voulue.
"""

def moyenne(Si, nomDeColonne):
  if len(Si) == 1 or Si == [] or Si == [[]]:
    return 0

  index = demande_index(Si[0], nomDeColonne)
  somme = 0
  compteur = 0

  for i in range(1,len(Si)):
    if Si[i][index] != '':
      if float(Si[i][index]):
        somme += float(Si[i][index])

      elif int(Si[i][index]):
        somme += int(Si[i][index])
      compteur += 1

  moyenne = somme / compteur

  return round(moyenne, 2)



"""Etape 7"""

"""
  Cette fonction va renvoyer S, où S est une structure composée des lignes et des 
  colonnes de Si, avec les lignes ordonnées selon la colonne passée en paramètre.
  Le paramètre sens peut prendre les valeurs {'croissant', 'decroissant'}. Il permet 
  de savoir si le tri sur la colonne doit être fait par ordre croissant ou décroissant. 

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) que l'on va ordonnées selon la colonne passée en paramètre.
      nomDeColonne (string): nom de la colonne qui va être ordonnée.
      sens (string): peut prendre la valeur croissant ou decroissant et va déterminer le
                    sens de rangement des lignes de la liste.

  Résultat :
      liste_renvoie (list): correspond à la liste avec les lignes ordonnées selon la 
                            colonne passée en paramètre.
"""

def ordonne(Si, nomDeColonne, sens):

  if sens != 'croissant' and sens != 'decroissant':
    return 'Votre sens est faux ou mal orthographié'
    
  # Vérification que la liste n'est pas vide
  if not Si:
      return []

  # Récupération de l'indice de la colonne à trier
  index_colonne = demande_index(Si[0], nomDeColonne)

  # Conversion des valeurs en nombres (si possible)
  def convertir_en_nombre(valeur):
      try:
          return float(valeur)
      except ValueError:
          return valeur

  # Tri de la liste en utilisant l'algorithme de tri rapide
  def tri_rapide(liste):
      if len(liste) <= 1:
          return liste
      pivot = convertir_en_nombre(liste[len(liste) // 2][index_colonne])
      moins, egal, plus = [], [], []
      for element in liste:
          valeur = convertir_en_nombre(element[index_colonne])
          if (sens == 'croissant' and valeur < pivot) or (sens == 'decroissant' and valeur > pivot):
              moins.append(element)
          elif valeur == pivot:
              egal.append(element)
          else:
              plus.append(element)
      return tri_rapide(moins) + egal + tri_rapide(plus)

  # Appel de l'algorithme de tri rapide
  liste_triee = tri_rapide(Si[1:])

  # Ajout de la première sous-liste (en-tête) à la liste triée
  liste_triee.insert(0, Si[0])

  return liste_triee

"""
  Cette fonction renvoie S où S est une structure composée des lignes et des
  colonnes de Si, avec les lignes ordonnées selon la liste des colonnes passées
  en paramètre. On ordonne d'abord sur la première colonne, puis en cas d'égalité sur
  la deuxième, puis en cas d'égalité….

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s) que l'on va ordonnées selon la / les colonne(s) passée(s)
                 en paramètre.
      liste_nomDeColonne (list): liste du / des nom(s) de la/les colonne(s) qui va être
                                 ordonnée(s).
      sens (string): peut prendre la valeur croissant ou decroissant et va déterminer le
                    sens de rangement des lignes de la liste.

  Résultat :
      liste_renvoie (list): correspond à la liste avec les lignes ordonnées selon la
      colonne passée en paramètre.
"""

def ordonne_multiple(Si, liste_nomDeColonne, sens):
  # Vérification que la liste n'est pas vide
  if not Si:
      return []

  #on tri une premiere fois la liste selon la première colonne de liste_nomDeColonne
  liste = ordonne(Si, liste_nomDeColonne[0], sens)

  #sens non correct
  if liste == 'Votre sens est faux ou mal orthographié':
    return liste

  #on va faire une boucle pour chaque colonne a trier
  for i in range (1,len(liste_nomDeColonne)):

    """ca va nous servir à savoir si les elements de la colonne précédente sont égaux
    et si c'est le cas il faut les trier"""
    index_1 = demande_index(liste[0],liste_nomDeColonne[i-1])

    for j in range(1,len(liste)-1):
      indice = j
      """
      Mettre les mêmes éléments pour le debut et la fin maintenant va permettre de
      savoir plus tard si il doit y avoir un trie à effectué
      """
      element_debut = liste[indice]
      element_fin = liste[indice]

      """
      On regarde si x ne depasse la longueur de la liste pour ne pas faire de out of
      range et on compare les valeurs de la colonnes précédemment trié pour savoir si
      on doit trier.
      """
      while indice < (len(liste)-1) and liste[indice][index_1] == liste[indice+1][index_1]: 
        indice = indice+1
        """
        On va regarder combien d'élément de la colonne déjà trier sont égaux, pour
        connaitre le début et la fin du trie à faire
        """
        if indice < (len(liste)) or liste[indice][index_1] != liste[indice+1][index_1]:
          element_fin = liste[indice]


      """Si les éléments debut et fin sont différents alors on doit trier"""
      if element_debut != element_fin:
        sous_liste = [liste[0]]
        """On ajoute les sous liste (les liste de liste) qui sont à trier la première
        se trouvant à l'indice de j car element_debut à pour indice j dans liste et
        element_debut est le premier élément à comparer. Et le dernier élément à
        comparer se trouve à l'indice indice, c'est le while qui nous a permis de savoir
        l'endroit du dernier element egal"""
        for y in range(j,indice+1):
          sous_liste.append(liste[y])

        """On trie la sous-liste grâce à ordonne"""
        sous_liste = ordonne(sous_liste,liste_nomDeColonne[i],sens)

        longueur = 1
        """On met les éléments qui sont maintenant triées dans la même partie de la
        sous-liste où ces même éléments n'étaient pas triées """
        for y in range(j,indice+1):
          liste[y] = sous_liste[longueur]
          longueur +=1

      """
      Si lors de la dernière comparaison on est arrivé à la fin ou à l'avant dernier
      élément de la liste, alors il n'y a pas d'autre élément à comparé pour cette
      colonne et on peut passer à la suivante
      """
      if indice >= (len(liste)-1):
        break

  return liste



"""Etape 8"""

"""
  Cette fonction renvoie S, où S est une structure composée des colonnes de Si et Sj,
  avec les lignes mises en correspondance sur la colonne passée en paramètre.

  Paramètre(s) :
      Si (list): structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), qui va être jointe a Sj.
      Sj (list):structure sous forme de liste, contenant plusieurs ou une seule
                 colonne(s), qui va être jointe a Si.
      nomDeColonne (string): Nom de la colonne qui va permettre la jointure.

  Résultat :
      liste_renvoie (list): correspond à la liste avec les colonnes jointes selon la
      colonne passée en paramètre.
"""


def jointure(Si, Sj, nomDeColonne):

  liste_renvoie = []

  #si les deux listes sont vides on renvois une liste vide
  if len(Si) == 0 and len(Sj) == 0:
    return []

  #si une des deux listes est vides on renvois l'autre
  elif len(Si) == 0:
    return Sj
  elif len(Sj) == 0:
    return Si

  #on regarde qu'elle est la liste la plus longue
  elif len(Si) >= len(Sj):
    longueur = len(Si)
    plus_long = 'i'
  elif len(Sj) > len(Si):
    longueur = len(Sj)
    plus_long = 'j'

  #on créé le meme nombre de sous-liste que la liste la plus grande
  for i in range (longueur):
    liste_renvoie.append([])

  #on ajoute les entetes des deux listes
  liste_renvoie[0] = Si[0] + Sj[0]

  #on récupère les index des deux listes
  index_i = demande_index(Si[0], nomDeColonne)
  index_j = demande_index(Sj[0], nomDeColonne)

  """si l'un des 2 index = None alors cela veut dire que l'un des deux ne possède pas
  l'entête entrer en paramètre"""
  if index_i == None or index_j == None:
    return "La colonne n'est pas présente dans la liste i ou j"


  if plus_long == 'i':
    for i in range(1, longueur):
      liste_renvoie[i] = Si[i]
      """on va chercher la ligne (sous-liste) où Si et Sj sont égal afin que les 
      informations de la ligne en commun renvoies les bonnes informations"""
      for j in range (1, len(Sj)):
        if Si[i][index_i] == Sj[j][index_j]:
          liste_renvoie[i] = liste_renvoie[i] + Sj[j]
          #une fois trouver on peut stopper la boucle for j
          break
          
  elif plus_long == 'j':
    for i in range(1, longueur):
      liste_renvoie[i] = Sj[i]
      """on va chercher la ligne (sous-liste) où Si et Sj sont égal afin que les 
      informations de la ligne en commun renvoies les bonnes informations"""
      for j in range (1, len(Si)):
        if Sj[i][index_j] == Si[j][index_i]:
          liste_renvoie[i] = Si[j] + liste_renvoie[i] 
          #une fois trouver on peut stopper la boucle for j
          break

  return liste_renvoie


"""Chargement des données des trois structure d'exemple présent dans le fichier 
expliquant les différentes étapes"""
S1_test,S2_test,S3_test=chargement_donnees('S1.csv','S2.csv','S3.csv')


class Test(unittest.TestCase):  

  """
  Étape 4
  FONCTION demande_index(liste,entete)
  """

  def test_demande_index(self):
    liste = ['A','B','C']
    attendu = 1
    self.assertEqual(demande_index(liste,'B'),attendu,
                     "Erreur demande_index")

  def test_demande_index_non_present(self):
    liste = ['A', 'B', 'C']
    attendu = None
    self.assertEqual(demande_index(liste, 'D'),attendu,
                     "Erreur demande index non present")

  def test_demande_index_entier(self):
    liste = ['0', '1', '2', '3']
    attendu = 2
    self.assertEqual(demande_index(liste,'2'),attendu,
                     "Erreur demande index entier")

  def test_demande_index_float(self):
    liste = ['1.0', '3.5', '8,67', '56.0', '23.7', '2,3']
    attendu = 4
    self.assertEqual(demande_index(liste,'23.7'),attendu,
                     "Erreur demande index float")

  def test_demande_index_negatif(self):
    liste = ['-1', '-3', '-8', '-56', '-23', '-2','-99']
    attendu = 6
    self.assertEqual(demande_index(liste,'-99'),attendu,
                     "Erreur demande index negatif")

  def test_demande_index_extreme(self):
    liste = ['100000000000000', '0000000', '-800000000', '-10000000']
    attendu = 2
    self.assertEqual(demande_index(liste,'-800000000'),attendu,
                     "Erreur demande index extreme")

  def test_demande_index_vide(self):
    liste = []
    attendu = None
    self.assertEqual(demande_index(liste,None),attendu,
                     "Erreur demande index vide")

  def test_demande_index_pas_contenu(self):
    liste = ['', '', '', '']
    attendu = 0
    self.assertEqual(demande_index(liste,''),attendu,
                     "Erreur demande index pas de contenu")

  def test_demande_index_espace(self):
    liste = ['', '', '', '', ' ']
    attendu = 4
    self.assertEqual(demande_index(liste,' '),attendu,
                     "Erreur demande index espace")

  def test_demande_index_melange(self):
    liste = ['100000000000000', '1.0004505', '-8000.67', '-10000000.5422', '0', '', ' ']
    attendu = 4
    self.assertEqual(demande_index(liste,'0'),attendu,
                     "Erreur demande index melange")

  """
  FONCTION projection_simple(Si ,nomDeColonne)
  """

  def test_projection_simple(self):
    attendu = [['copro'],['P02'],['P01'],['P04'],['P03'],['P04'],['P03'],
               ['P04'],['P02'],['P01']]
    self.assertEqual(projection_simple(S2_test,'copro'),attendu,
                     "Erreur projection simple")

    attendu = [['datefact'],['04/04/2019'],['11/10/2019'],['12/11/2019'],
               ['31/12/2019'],['02/01/2020'],['12/02/2020']]
    self.assertEqual(projection_simple(S1_test,'datefact'),attendu,
                     "Erreur projection simple")

    attendu = [['pu'],['250'],['1000'],['50'],['100'],['250']]
    self.assertEqual(projection_simple(S3_test,'pu'),attendu,
                     "Erreur projection simple")

  def test_projection_simple_vide_inexistant(self):
    attendu = "L'entete '' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_simple(S2_test,''),attendu,
                     "Erreur projection simple vide inexistant")

    attendu = "L'entete 'existe' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_simple(S2_test,'existe'),attendu, 
                     "Erreur projection simple vide inexistant")

    attendu = []
    self.assertEqual(projection_simple([],'existe'),attendu, 
                     "Erreur projection simple vide inexistant")
  """
  FONCTION projection_multiple(Si,liste_de_nomDeColonnes):
  """

  def test_projection_multiple(self):
    attendu = [['nufact','copro'],['1','P02'],['1','P01'],['1','P04'],
               ['2','P03'],['2','P04'],['3','P03'],['4','P04'],
               ['5','P02'],['6','P01']]
    self.assertEqual(projection_multiple(S2_test,['nufact', 'copro']),
                     attendu,"Erreur projection multiple")

    attendu = [['datefact','nufact'],['04/04/2019','1'],['11/10/2019','2'],
               ['12/11/2019','3'],['31/12/2019','4'],['02/01/2020','5'],
               ['12/02/2020','6']]
    self.assertEqual(projection_multiple(S1_test,['datefact','nufact']),
                     attendu,"Erreur projection multiple")

    attendu = [['libelle','pu'],['Chaise','250'],['Table','1000'],
               ['Tabouret','50'],['Lampe','100'],['Lit','250']]
    self.assertEqual(projection_multiple(S3_test,['libelle','pu']),attendu,
                     "Erreur projection multiple")

  def test_projection_multiple_vide_inexistant(self):
    attendu = "L'entete '' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_multiple(S2_test,['']),attendu,
                     "Erreur projection multiple vide inexistant")


    attendu = "L'entete 'existe' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_multiple(S2_test,['existe']),attendu,
                     "Erreur projection multiple vide inexistant")

    attendu = []
    self.assertEqual(projection_multiple([],['existe']),attendu,
                     "Erreur projection multiple vide inexistant")

  """
  FONCTION projection_simple_distinct(Si , nomDeColonne):
  """

  def test_projection_simple_distinct(self):
    attendu = [['copro'],['P02'],['P01'],['P04'],['P03']]
    self.assertEqual(projection_simple_distinct(S2_test, 'copro'),attendu,
                     "Erreur projection simple distinct")

    attendu = [['datefact'],['04/04/2019'],['11/10/2019'],['12/11/2019'],
               ['31/12/2019'],['02/01/2020'],['12/02/2020']]
    self.assertEqual(projection_simple_distinct(S1_test,'datefact'),attendu,
                     "Erreur projection simple distinct")

    attendu = [['libelle'],['Chaise'],['Table'],['Tabouret'],['Lampe'],
               ['Lit']]
    self.assertEqual(projection_simple_distinct(S3_test,'libelle'),attendu,
                     "Erreur projection simple distinct")

  def test_projection_simple_distinct_vide_inexistant(self):
    attendu = "L'entete '' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_simple_distinct(S2_test,''),attendu,
                     "Erreur projection simple distinct vide inexistant")

    attendu = "L'entete 'existe' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_simple_distinct(S2_test,'existe'),attendu,
                     "Erreur projection simple distinct vide inexistant")

    attendu = []
    self.assertEqual(projection_simple_distinct([],'existe'),attendu,
                     "Erreur projection simple distinct vide inexistant")

  """
  FONCTION projection_multiple_distinct(Si ,liste_de_nomDeColonnes):
  """

  def test_projection_multiple_distinct(self):
    attendu = [['copro','qte'],['P02','1'],['P01','4'],['P04','1'],
               ['P03','6'],['P03','1'],['P04','2'],['P02','2'],
               ['P01','1']]
    self.assertEqual(projection_multiple_distinct(S2_test,['copro', 'qte']),
                     attendu,"Erreur projection multiple distinct")

    attendu = [['datefact','nufact'],['04/04/2019','1'],['11/10/2019','2'],
               ['12/11/2019','3'],['31/12/2019','4'],['02/01/2020','5'],
               ['12/02/2020','6']]
    self.assertEqual(projection_multiple_distinct(S1_test,['datefact','nufact']),
                     attendu,"Erreur projection multiple distinct")

    attendu = [['libelle','pu'],['Chaise','250'],['Table','1000'],
               ['Tabouret','50'],['Lampe','100'],['Lit','250']]
    self.assertEqual(projection_multiple_distinct(S3_test,['libelle','pu']),
                     attendu,"Erreur projection multiple distinct")

  def test_projection_multiple_distinct_vide_inexistant(self):
    attendu = "L'entete '' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_multiple_distinct(S2_test,['']),attendu,
                     "Erreur projection multiple distinct vide inexistant")

    attendu = "L'entete 'existe' n'existe pas dans la liste donné en paramètre"
    self.assertEqual(projection_multiple_distinct(S2_test,['existe']),attendu,
                     "Erreur projection multiple distinct vide inexistant")

    attendu = []
    self.assertEqual(projection_multiple_distinct([],['existe']),attendu,
                     "Erreur projection multiple distinct vide inexistant")


  """Étape 5"""
  """
  FONCTION selection_simple(Si, nomDeColonne, operateur, valeur)
  """


  def test_selection_simple_base(self):
    attendu = [['nufact', 'datefact', 'montant'],['1','04/04/2019','2100'],
                ['2','11/10/2019','400'], ['3','12/11/2019','50']]
    self.assertEqual(selection_simple(S1_test, 'nufact', '<', 4), attendu,
                     "Erreur selection_simple_base S1")

    attendu = [['nufact','copro','qte'],['1','P01','4'],
               ['2','P03','6']]
    self.assertEqual(selection_simple(S2_test,'qte','>',2), attendu,
                     "Erreur selection_simple_base S2" )

    attendu = [['copro','libelle','pu'],['P01','Chaise','250']]
    self.assertEqual(selection_simple(S3_test,'libelle','=','Chaise'),
                     attendu, "Erreur selection_simple_base S3")

  def test_selection_simple_condition_pas_remplie(self):
    attendu = [['nufact', 'datefact', 'montant']]
    self.assertEqual(selection_simple(S1_test, 'montant', '<=', 10), attendu,
                     "Erreur selection_simple_condition_pas_remplie S1")

    attendu = [['nufact', 'copro', 'qte']]
    self.assertEqual(selection_simple(S2_test, 'copro', '=', 'P06'), attendu,
                     "Erreur selection_simple_condition_pas_remplie S2")

    attendu = [['copro', 'libelle', 'pu']]
    self.assertEqual(selection_simple(S3_test, 'libelle', '>', 'Tobogan'), attendu,
                     "Erreur selection_simple_condition_pas_remplie S3")


  def test_selection_simple_argument_invalide(self):
    attendu = "Votre opérateur est incorrect"

    self.assertEqual(selection_simple(S3_test, 'libelle', '!=', 'Tobogan'), attendu,
                     "Erreur selection_simple_argument_invalide S3 operateur")
    self.assertEqual(selection_simple(S2_test,'nufact','',4),attendu,
                     "Erreur selection_simple_argument_invalide S2 operateur")

    attendu = "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié"
    self.assertEqual(selection_simple(S3_test, 'libel', '=', 'Tobogan'),attendu,
                     "Erreur selection_simple_argument_invalide S3 entete")
    self.assertEqual(selection_simple(S2_test,'','<',4),attendu,
                     "Erreur selection_simple_argument_invalide S2 entete")

  def test_selection_simple_egal(self):
    attendu = [['nufact', 'datefact', 'montant'],['3','12/11/2019','50'] ]
    self.assertEqual(selection_simple(S1_test, 'nufact', '=', 3), attendu,
                     "Erreur selection_simple_egal S1")

    attendu = [['nufact','copro','qte'],['4','P04','2'],
               ['5','P02','2']]
    self.assertEqual(selection_simple(S2_test,'qte','=',2), attendu,
                     "Erreur selection_simple_egal S2" )

    attendu = [['copro','libelle','pu'],['P01','Chaise','250']]
    self.assertEqual(selection_simple(S3_test,'libelle','=','Chaise'),
                     attendu, "Erreur selection_simple_egal S3")

  def test_selection_simple_superieur(self):
    attendu = [['nufact', 'datefact', 'montant'],['5','02/01/2020','2000'],
               ['6','12/02/2020','250']]
    self.assertEqual(selection_simple(S1_test, 'nufact', '>', 4), attendu, 
                     "Erreur selection_simple_superieur S1")

    attendu = [['nufact','copro','qte'],['1','P04','1'],
               ['2','P04','1'],['4','P04','2']]
    self.assertEqual(selection_simple(S2_test,'copro','>','P03'), attendu,
                     "Erreur selection_simple_superieur S2" )

    attendu = [['copro','libelle','pu'],['P02','Table','1000']]
    self.assertEqual(selection_simple(S3_test,'pu','>',250),attendu,
                     "Erreur selection_simple_superieur S3")

  def test_selection_simple_inferieur(self):
    attendu = [['nufact', 'datefact', 'montant'],['3','12/11/2019','50'],
               ['4','31/12/2019','200'],['6','12/02/2020','250']]
    self.assertEqual(selection_simple(S1_test, 'montant', '<', 300), attendu,
                     "Erreur selection_simple_inferieur S1")

    attendu = [['nufact','copro','qte'],['1','P02','1'],
               ['1','P04','1'],['2','P04','1'],['3','P03','1'],
               ['4','P04','2'],['5','P02','2'],['6','P01','1']]
    self.assertEqual(selection_simple(S2_test,'qte','<',3), attendu, 
                     "Erreur selection_simple_inferieur S2" )

    attendu = [['copro','libelle','pu'],['P03','Tabouret','50'],
               ['P04','Lampe','100']]
    self.assertEqual(selection_simple(S3_test,'pu','<',200),attendu,
                     "Erreur selection_simple_inferieur S3")

  def test_selection_simple_inferieur_egal(self):
    attendu = [['nufact', 'datefact', 'montant'],['1','04/04/2019','2100'],
               ['2','11/10/2019','400'],['3','12/11/2019','50']]
    self.assertEqual(selection_simple(S1_test, 'nufact', '<=', 3), attendu, 
                     "Erreur selection_simple_inferieur_egal S1")

    attendu = [['nufact','copro','qte'],['1','P02','1'],
               ['1','P04','1'],['2','P04','1'],['3','P03','1'],
               ['4','P04','2'],['5','P02','2'],['6','P01','1']]
    self.assertEqual(selection_simple(S2_test,'qte','<=',2), attendu, 
                     "Erreur selection_simple_inferieur_egal S2" )

    attendu = [['copro','libelle','pu'],['P01','Chaise','250'],
               ['P02','Table','1000'],['P03','Tabouret','50'],
               ['P04','Lampe','100'],['P05','Lit','250']]
    self.assertEqual(selection_simple(S3_test,'pu','<=',1000),attendu, 
                     "Erreur selection_simple_inferieur_egal S3")


  def test_selection_simple_superieur_egal(self):
    attendu = [['nufact', 'datefact', 'montant'],['4','31/12/2019','200'],
               ['5','02/01/2020','2000'],['6','12/02/2020','250']]
    self.assertEqual(selection_simple(S1_test, 'nufact', '>=', 4), attendu,
                     "Erreur selection_simple_superieur_egal S1")

    attendu = [['nufact','copro','qte'],['1','P01','4'],['2','P03','6']]
    self.assertEqual(selection_simple(S2_test,'qte','>=',4), attendu,
                     "Erreur selection_simple_superieur_egal S2" )

    attendu = [['copro','libelle','pu'],['P02','Table','1000']]
    self.assertEqual(selection_simple(S3_test,'pu','>=',600),attendu,
                     "Erreur selection_simple_superieur_egal S3")

  def test_selection_simple_different(self):
    attendu = [['nufact', 'datefact', 'montant'],['1','04/04/2019','2100'],
               ['2','11/10/2019','400'],['4','31/12/2019','200'],
               ['5','02/01/2020','2000'],['6','12/02/2020','250']]
    self.assertEqual(selection_simple(S1_test, 'nufact', '<>', 3), attendu,
                     "Erreur selection_simple_different S1")

    attendu = [['nufact','copro','qte'],['1','P01','4'],['2','P03','6'],
               ['4','P04','2'],['5','P02','2']]
    self.assertEqual(selection_simple(S2_test,'qte','<>',1), attendu,
                     "Erreur selection_simple_different S2" )

    attendu = [['copro','libelle','pu'],['P01','Chaise','250'],
               ['P02','Table','1000'],['P03','Tabouret','50'],
               ['P05','Lit','250']]
    self.assertEqual(selection_simple(S3_test,'libelle','<>','Lampe'),
                     attendu, "Erreur selection_simple_different S3")


  def test_selection_simple_float(self):
    liste = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
             ['Blagnac','156','456'],['Colomiers','2000.566','600'],
             ['Balma','0.34','123.34'],['Beauzelle','342.1','23']]

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '=', 12.4),attendu,
                     "Erreur selection_simple_float 1")  

    attendu = [['Essaie1', 'Essaie2','Essaie3'],
               ['Colomiers','2000.566','600']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '=', 600),attendu,
                     "Erreur selection_simple_float 2")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Blagnac','156','456'],['Balma','0.34','123.34'],
               ['Beauzelle','342.1','23']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '<', 350),attendu,
                     "Erreur selection_simple_float 3")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Beauzelle','342.1','23']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '<', 100),attendu,
                     "Erreur selection_simple_float 4")

    attendu = [['Essaie1', 'Essaie2','Essaie3'], 
               ['Colomiers','2000.566','600']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '>', 500.5),attendu, 
                     "Erreur selection_simple_float 5")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','456'],
               ['Colomiers','2000.566','600'],['Balma','0.34','123.34']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '>', 100.34),attendu,
                     "Erreur selection_simple_float 6")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Balma','0.34','123.34']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '<=', 124),attendu,
                     "Erreur selection_simple_float 7")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Blagnac','156','456'],['Colomiers','2000.566','600'],
               ['Balma','0.34','123.34'],['Beauzelle','342.1','23']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '<=', 600),attendu,
                     "Erreur selection_simple_float 8")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','456'],
               ['Colomiers','2000.566','600'],['Beauzelle','342.1','23']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '>=', 120),attendu,
                     "Erreur selection_simple_float 9")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','456'],
               ['Colomiers','2000.566','600']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '>=', 126.8),attendu,
                     "Erreur selection_simple_float 10")
    
    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
       ['Blagnac','156','456'],['Colomiers','2000.566','600'],
       ['Balma','0.34','123.34'],['Beauzelle','342.1','23']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '<>', 120.12345),attendu,
               "Erreur selection_simple_float 11")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
       ['Blagnac','156','456'],['Colomiers','2000.566','600'],
       ['Beauzelle','342.1','23']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '<>', 123.34),attendu,
               "Erreur selection_simple_float 12")

  def test_selection_simple_negatif(self):
    liste = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23']]

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '=', -12),attendu,
                     "Erreur selection_simple_negatif 1")  

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '=', -456),attendu,
                     "Erreur selection_simple_negatif 2")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Blagnac','156','-456'],['Balma','-0.34','123.34'],
               ['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '<', 350),attendu,
                     "Erreur selection_simple_negatif 3")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '<', -50),attendu,
                     "Erreur selection_simple_negatif 4")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600'],['Balma','-0.34','123.34']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '>', -5),attendu,
                     "Erreur selection_simple_negatif 5")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Balma','-0.34','123.34']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '>', 100.34),attendu,
                     "Erreur selection_simple_negatif 6")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '<=', -1),attendu,
                     "Erreur selection_simple_negatif 7")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
               ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '<=', 1500),attendu,
                     "Erreur selection_simple_negatif 8")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '>=', 120),attendu,
                     "Erreur selection_simple_negatif 9")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Balma','-0.34','123.34']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '>=', -12.8),attendu,
                     "Erreur selection_simple_negatif 10")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
       ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
       ['Balma','-0.34','123.34']]
    self.assertEqual(selection_simple(liste, 'Essaie2', '<>', -342.1),attendu,
               "Erreur selection_simple_negatif 11")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
       ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
       ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '<>', -12234.8),attendu,
               "Erreur selection_simple_negatif 12")

  
  def test_selection_simple_string(self):
    liste = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '=', 'Toulouse'),attendu,
                     "Erreur selection_simple_string 1")  

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '=', 'Blagnac'),attendu,
                     "Erreur selection_simple_string 2")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600'],['Balma','-0.34','123.34'],
               ['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '<', 'Facile'),attendu,
                     "Erreur selection_simple_string 3")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_simple(liste, 'Essaie3', '<', 'Wazabi'),attendu,
                     "Erreur selection_simple_string 4")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Colomiers','2000.566','-600'],['Quimper','34','1.4'],
               ['Montpellier','-1','-1']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '>', 'Boomerang'),attendu,
                     "Erreur selection_simple_string 5")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '>', 'Belgique'),attendu,
                     "Erreur selection_simple_string 6")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600'],['Balma','-0.34','123.34'],
               ['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '<=', 'Colomiers'),attendu,
                     "Erreur selection_simple_string 7")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '<=', 'Valence'),attendu,
                     "Erreur selection_simple_string 8")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '>=', 'Toulouse'),attendu,
                     "Erreur selection_simple_string 9")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '>=', 'Balance'),attendu,
                     "Erreur selection_simple_string 10")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600'],['Balma','-0.34','123.34'],
               ['Beauzelle','-342.1','-23'],['Quimper','34','1.4'],
             ['Montpellier','-1','-1']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '<>', 'Toulouse'),attendu,
                     "Erreur selection_simple_string 11")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_simple(liste, 'Essaie1', '<>', 'Banane'),attendu,
                     "Erreur selection_simple_string 12")



  """ 
  FONCTION selection_multiple(Si, liste, operateurbooleen)
  """


  def test_selection_multiple_base(self):
    attendu = [['nufact','datefact','montant'],['1','04/04/2019','2100'],
               ['3','12/11/2019','50'],['4','31/12/2019','200']]
    self.assertEqual(selection_multiple(S1_test,[('datefact', '=' ,'04/04/2019'),
                                                 ('montant', '<=',200)], 'or'),
                     attendu,"Erreur selection_multiple_base S1" )

    attendu = [['nufact','copro','qte'],['6','P01','1']]
    self.assertEqual(selection_multiple(S2_test,[('copro','=','P01'),('qte', '=','1')], 
                                        'and'), 
                     attendu,"Erreur selection_multiple_base S2")

  def test_selection_multiple_condition_pas_remplie(self):
    attendu = [['nufact', 'datefact', 'montant']]
    self.assertEqual(selection_multiple(S1_test, [('montant', '<=', 10)], 'and'),
                     attendu, "Erreur selection_multiple_condition_pas_remplie S1")

    attendu = [['nufact', 'copro', 'qte']]
    self.assertEqual(selection_multiple(S2_test, [('copro', '=', 'P06')], 'or'), 
                     attendu, "Erreur selection_multiple_condition_pas_remplie S2")

    attendu = [['copro', 'libelle', 'pu']]
    self.assertEqual(selection_multiple(S3_test, [('libelle', '>', 'Tobogan')], 'and'), 
                     attendu,"Erreur selection_multiple_condition_pas_remplie S3")


  def test_selection_multiple_argument_invalide(self):
    attendu = "Un de vos opérateurs est incorrect"

    self.assertEqual(selection_multiple(S3_test, [('libelle', '!=', 'Tobogan'),
                                                  ('copro', '=', 'P06')],'or'), 
                     attendu,"Erreur selection_multiple_argument_invalide S3 operateur")
    self.assertEqual(selection_multiple(S2_test,[('qte','=',2),('nufact','',4)],'and'),attendu,
                     "Erreur selection_multiple_argument_invalide S2 operateur")

    attendu = "Votre entete n'est pas présente dans la liste ou n'est pas bien orthographié"
    self.assertEqual(selection_multiple(S3_test, [('copro', '=', 'P06'),
                                                  ('libel', '=', 'Tobogan')],'and'), 
                     attendu,"Erreur selection_multiple_argument_invalide S3 entete")
    self.assertEqual(selection_multiple(S2_test,[('','<',4),('qte','=',2)],'and'),attendu,
                     "Erreur selection_multiple_argument_invalide S2 entete")

    attendu = "Votre opérateur booleen n'est pas bon, veuillez entrer 'and' ou 'or' "
    self.assertEqual(selection_multiple(S3_test, [('copro', '=', 'P06'),
                                                  ('libelle', '=', 'Tobogan')],'AND'),
                     attendu,"Erreur selection_multiple_argument_invalide S3 bool")
    self.assertEqual(selection_multiple(S2_test,[('nufact','<',4),('qte','=',2)],'ore'),attendu,
                     "Erreur selection_multiple_argument_invalide S2 entete bool")



  def test_selection_multiple_egal(self):
    attendu = [['nufact', 'datefact', 'montant'],['3','12/11/2019','50'],
               ['5','02/01/2020','2000']]
    self.assertEqual(selection_multiple(S1_test, [('nufact','=',3),
                                                  ('datefact','=','02/01/2020'),
                                                  ('nufact','=','5')],'or'),
                     attendu, "Erreur selection_multiple_egal S1")

    attendu = [['nufact','copro','qte'],['4','P04','2']]
    self.assertEqual(selection_multiple(S2_test,[('qte','=',2),
                                                 ('nufact','=',4)],'and'),attendu, 
                     "Erreur selection_multiple_egal S2" )

    attendu = [['copro','libelle','pu'],['P01','Chaise','250'],['P02','Table','1000'],
               ['P03','Tabouret','50']]
    self.assertEqual(selection_multiple(S3_test,[('libelle','=','Chaise'),
                                                 ('libelle','=','Table'), 
                                                 ('pu', '=', 50),
                                                 ('copro','=','P01')],'or'),
                     attendu, "Erreur selection_multiple_egal S3")


  def test_selection_multiple_superieur(self):
    attendu = [['nufact', 'datefact', 'montant'],['5','02/01/2020','2000'],
               ['6','12/02/2020','250']]
    self.assertEqual(selection_multiple(S1_test, [('nufact', '>', 4),
                                                  ('montant', '>', '0')], 'and'),
                     attendu,"Erreur selection_multiple_superieur S1")


    attendu = [['nufact','copro','qte'],['1','P01','4'],['1','P04','1'],['2','P03','6'],
               ['2','P04','1'],['4','P04','2'],['5','P02','2']]
    self.assertEqual(selection_multiple(S2_test,[('copro','>','P03'),
                                                 ('qte','>','1')],'or'),
                     attendu,"Erreur selection_multiple_superieur S2" )

    attendu = [['copro','libelle','pu'],['P05','Lit','250']]
    self.assertEqual(selection_multiple(S3_test,[('pu','>',100),('copro','>','P02')],'and'),attendu, 
                     "Erreur selection_multiple_superieur S3")


  def test_selection_multiple_inferieur(self):
    attendu = [['nufact', 'datefact', 'montant'],['1','04/04/2019','2100'],
               ['3','12/11/2019','50'],['4','31/12/2019','200'],
               ['6','12/02/2020','250']]
    self.assertEqual(selection_multiple(S1_test, [('montant', '<', 300),
                                                  ('nufact','<','2')], 'or'),
                     attendu,"Erreur selection_multiple_inferieur S1")

    attendu = [['nufact','copro','qte'],['1','P02','1'],['1','P04','1'],['2','P04','1'],
               ['3','P03','1'],['4','P04','2'],['5','P02','2'],['6','P01','1']]
    self.assertEqual(selection_multiple(S2_test,[('qte','<',3)],'or'), attendu,
                     "Erreur selection_multiple_inferieur S2" )

    attendu = [['copro','libelle','pu'],['P03','Tabouret','50'],['P04','Lampe','100']]
    self.assertEqual(selection_multiple(S3_test,[('pu','<',200),('copro','<','P05')],'and'),attendu, 
                     "Erreur selection_multiple_inferieur S3")


  def test_selection_multiple_inferieur_egal(self):
    attendu = [['nufact', 'datefact', 'montant'],['1','04/04/2019','2100'],
               ['2','11/10/2019','400'],['3','12/11/2019','50']]
    self.assertEqual(selection_multiple(S1_test, [('nufact', '<=', 3)],'and'), attendu, 
                     "Erreur selection_multiple_inferieur_egal S1")

    attendu = [['nufact','copro','qte'],['1','P02','1'],['1','P04','1'],
               ['2','P04','1'],['3','P03','1']]
    self.assertEqual(selection_multiple(S2_test,[('qte','<=',2),('nufact','<=',3)],
                                        'and'), attendu,
                     "Erreur selection_multiple_inferieur_egal S2" )

    attendu = [['copro','libelle','pu'],['P01','Chaise','250'],['P02','Table','1000'],
               ['P03','Tabouret','50'],['P04','Lampe','100'],['P05','Lit','250']]
    self.assertEqual(selection_multiple(S3_test,[('pu','<=',1000)],'or'),attendu,
                     "Erreur selection_multiple_inferieur_egal S3")


  def test_selection_multiple_superieur_egal(self):
    attendu = [['nufact', 'datefact', 'montant'],['4','31/12/2019','200'],
               ['5','02/01/2020','2000'],['6','12/02/2020','250']]
    self.assertEqual(selection_multiple(S1_test, [('nufact', '>=', 4),
                                                  ('montant','>=','0')],'and'),
                     attendu,"Erreur selection_multiple_superieur_egal S1")

    attendu = [['nufact','copro','qte'],['1','P01','4'],['2','P03','6'],
               ['3','P03','1'],['4','P04','2'],
               ['5','P02','2'],['6','P01','1']]
    self.assertEqual(selection_multiple(S2_test,[('qte','>=',4),
                                                 ('nufact','>=',3)],'or'), attendu, 
                     "Erreur selection_multiple_superieur_egal S2" )

    attendu = [['copro','libelle','pu'],['P02','Table','1000']]
    self.assertEqual(selection_multiple(S3_test,[('pu','>=',600)],'or'),attendu,
                     "Erreur selection_multiple_superieur_egal S3")

  def test_selection_multiple_different(self):
    attendu = [['nufact', 'datefact', 'montant'],['1','04/04/2019','2100'],
               ['4','31/12/2019','200'],['5','02/01/2020','2000'],
               ['6','12/02/2020','250']]
    self.assertEqual(selection_multiple(S1_test, [('nufact', '<>', 3),
                                                  ('montant','<>','400')],'and'),
                                      attendu,"Erreur selection_multiple_different S1")

    attendu = [['nufact','copro','qte'],['1','P02','1'],['1','P01','4'],
               ['1','P04','1'],['2','P03','6'],['3','P03','1'],
               ['4','P04','2'],['5','P02','2'],['6','P01','1']]
    self.assertEqual(selection_multiple(S2_test,[('qte','<>',1),('nufact','<>','2')],'or'),
                     attendu,"Erreur selection_multiple_different S2" )

    attendu = [['copro','libelle','pu'],['P01','Chaise','250'],
               ['P02','Table','1000'],['P03','Tabouret','50']]
    self.assertEqual(selection_multiple(S3_test,[('libelle','<>','Lampe'),('libelle','<>','Lit'),
                                                 ('copro','<>','P06'),('pu','<>','333')],'and'),
                     attendu, "Erreur selection_multiple_different S3")


  def test_selection_multiple_float(self):
    liste = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
             ['Blagnac','156','456'],['Colomiers','2000.566','600'],
             ['Balma','0.34','123.34'],['Beauzelle','342.1','23']]


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Beauzelle','342.1','23']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '=', 12.4),
                                                ('Essaie1','=','Beauzelle'),
                                                ('Essaie3','=',14.7)],'or'),
                     attendu, "Erreur selection_multiple_float 1")  

    attendu = [['Essaie1', 'Essaie2','Essaie3']]
    self.assertEqual(selection_multiple(liste,  [('Essaie3', '=', 600),
                                                 ('Essaie1','=','Toulouse')],'and'),
                     attendu,"Erreur selection_multiple_float 2")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Blagnac','156','456'],['Balma','0.34','123.34'],
               ['Beauzelle','342.1','23']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '<', 350),
                                                ('Essaie3','<',8.5)],'or'),attendu, 
                     "Erreur selection_multiple_float 3")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Beauzelle','342.1','23']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '<', 100),
                                                ('Essaie2','<',567.9)],'and'),attendu, 
                     "Erreur selection_multiple_float 4")


    attendu = [['Essaie1', 'Essaie2','Essaie3'], ['Colomiers','2000.566','600']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '>', 500.5),
                                                ('Essaie3','>',599.9)],'and'),attendu, 
                     "Erreur selection_multiple_float 5")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','456'],
               ['Colomiers','2000.566','600'],['Balma','0.34','123.34'],
               ['Beauzelle','342.1','23']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>', 100.34),
                                                ('Essaie2','>',42.4)],'or'),attendu, 
                     "Erreur selection_multiple_float 6")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Balma','0.34','123.34']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '<=', 124),
                                                ('Essaie3','<=',123.35)],'and'),attendu,
                     "Erreur selection_multiple_float 7")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
               ['Blagnac','156','456'],['Colomiers','2000.566','600'],
               ['Balma','0.34','123.34'],['Beauzelle','342.1','23']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '<=', 600),
                                                ('Essaie2','<=',0.4)],'or'),attendu, 
                     "Erreur selection_multiple_float 8")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','456'],
               ['Colomiers','2000.566','600']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '>=', 120),
                                                ('Essaie3','>=',269.3)],'and'),attendu, 
                     "Erreur selection_multiple_float 9")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','456'],
               ['Colomiers','2000.566','600']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', 126.8),
                                                ('Essaie2','>=',156)],'and'),attendu,
                     "Erreur selection_multiple_float 10")
    
    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','456'],
       ['Balma','0.34','123.34'],['Beauzelle','342.1','23']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '<>', 12.4),
                                        ('Essaie3','<>',600),
                                        ('Essaie2','<>',0)],'and'),attendu, 
             "Erreur selection_multiple_float 11")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','12.4','35'],
     ['Blagnac','156','456'],['Colomiers','2000.566','600'],
     ['Balma','0.34','123.34'],['Beauzelle','342.1','23']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '<>', 126.8),
                                        ('Essaie2','<>',156)],'or'),attendu,
             "Erreur selection_multiple_float 12")



  def test_selection_multiple_negatif(self):
    liste = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23']]

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '=', -12),
                                                ('Essaie3','=',-599.9)],'or'),attendu, 
                     "Erreur selection_multiple_negatif 1")  

    attendu = [['Essaie1', 'Essaie2','Essaie3']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '=', -456),
                                                ('Essaie2','=',-0.1)],'and'),attendu, 
                     "Erreur selection_multiple_negatif 2")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '<', 350),
                                                ('Essaie3','<',-1)],'and'),attendu, 
                     "Erreur selection_multiple_negatif 3")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '<', -50),
                                                ('Essaie2','<',9000)],'and'),attendu, 
                     "Erreur selection_multiple_negatif 4")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600'],
               ['Balma','-0.34','123.34']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '>', -5),
                                                ('Essaie3','>',9999)],'or'),attendu,
                      "Erreur selection_multiple_negatif 5")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Balma','-0.34','123.34']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>', 100.34),
                                                ('Essaie2','>',-999)],'and'),attendu, 
                     "Erreur selection_multiple_negatif 6")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
               ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '<=', -1),
                                                ('Essaie3','<=',333)],'or'),attendu, 
                     "Erreur selection_multiple_negatif 7")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '<=', 1500),
                                                ('Essaie2','<=',0.545)],'and'),attendu,
                      "Erreur selection_multiple_negatif 8")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '>=', 120),
                                                ('Essaie3','>=',-457.9)],'and'),attendu,
                     "Erreur selection_multiple_negatif 9")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Balma','-0.34','123.34']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', -12.8),
                                                ('Essaie2','>=',-12.1)],'and'),attendu, 
                     "Erreur selection_multiple_negatif 10")

    
    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
       ['Colomiers','2000.566','-600'],['Balma','-0.34','123.34'],
       ['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_multiple(liste, [('Essaie2', '<>', -342.9),
                                          ('Essaie3','<>',-456)],'and'),attendu,
               "Erreur selection_multiple_negatif 11")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
       ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
       ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '<>', -12.8),
                                          ('Essaie2','<>',-121.098)],'or'),attendu, 
               "Erreur selection_multiple_negatif 12")

  
  def test_selection_multiple_string(self):
    liste = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '=', 'Toulouse'),
                                                ('Essaie1','=','Montpellier')],'or'),
                     attendu,"Erreur selection_multiple_string 1")  

    attendu = [['Essaie1', 'Essaie2','Essaie3']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '=', 'Blagna')],'or'),attendu,
                     "Erreur selection_multiple_string 2")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600'],['Balma','-0.34','123.34'],
               ['Beauzelle','-342.1','-23']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '<', 'Facile')],'or'),attendu,
                     "Erreur selection_multiple_string 3")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '<', 'Wazabi'),
                                                ('Essaie1','<','Touristes')],'and'),
                     attendu,"Erreur selection_multiple_string 4")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '>', 'Boomerang'),
                                                ('Essaie1','>','Ananas')],'or'),
                     attendu, "Erreur selection_multiple_string 5")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '>', 'Belgique')],'and'),attendu,
                     "Erreur selection_multiple_string 6")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '<=', 'Colomiers'),
                                                ('Essaie1','<=','Quimper')],'or'),
                    attendu,"Erreur selection_multiple_string 7")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '<=', 'Valence'),
                                                ('Essaie1','<=','Auberville')],'or'),
                      attendu,"Erreur selection_multiple_string 8")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
               ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '>=', 'Toulouse'),
                                                ('Essaie1','>=','Mondonville')],'or'),
                      attendu,"Erreur selection_multiple_string 9")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '>=', 'Balance'),
                                                ('Essaie1','>=','Folgoët')],'and'),
                      attendu,"Erreur selection_multiple_string 10")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Blagnac','156','-456'],
               ['Colomiers','2000.566','-600'],['Balma','-0.34','123.34'],
               ['Beauzelle','-342.1','-23'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '<>', 'Toulouse'),
                                                ('Essaie1','<>','Quimper'),
                                                ('Essaie1','<>','Bla')],'and'),
                      attendu,"Erreur selection_multiple_string 11")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
             ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
             ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie1', '<>', 'Banane'),
                                                ('Essaie1','<>',' '),
                                                ('Essaie1','<>','Colomiers')],'or'),
                     attendu,"Erreur selection_multiple_string 12")


  
  
  def test_selection_multiple_melange(self):
    liste = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
             ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
            ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
            ['Quimper','34','1.4'],['Montpellier','-1','-1']]


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
                 ['Balma','-0.34','123.34'],['Quimper','34','1.4']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>', 0),('Essaie3','<',150),
                                                  ('Essaie2','<=',100)],'and'),attendu, 
                       "Erreur selection_multiple_melange 1")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Balma','-0.34','123.34']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', -999),
                                                  ('Essaie2','=',-0.34),
                                                  ('Essaie1','<>','Auberville')],'and'),attendu, 
                       "Erreur selection_multiple_melange 2")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
                 ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
                 ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', -12.8),
                                                  ('Essaie2','<',43)],'or'),attendu, 
                       "Erreur selection_multiple_melange 3")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
                 ['Blagnac','156','-456'],['Colomiers','2000.566','-600'],
                 ['Balma','-0.34','123.34'],['Beauzelle','-342.1','-23'],
                 ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', -12.8),
                                                  ('Essaie2','=',-12.1),
                                                  ('Essaie2','=',-342.1),
                                                  ('Essaie1','<','Toulon')],'or'),
                       attendu, "Erreur selection_multiple_melange 4")


    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
                 ['Blagnac','156','-456'],['Balma','-0.34','123.34'],
                 ['Beauzelle','-342.1','-23'],['Quimper','34','1.4'],
                 ['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', -12.8),
                                                  ('Essaie2','=',-12.1),
                                                  ('Essaie1','>','Folgoët'),
                                                  ('Essaie1','<>','Colomiers')],'or'),
                       attendu, "Erreur selection_multiple_melange 5")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Balma','-0.34','123.34'],
                 ['Quimper','34','1.4'],]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', -12.8),
                                                  ('Essaie2','<>',-342.1),
                                                  ('Essaie1','<>','Colomiers'),
                                                  ('Essaie3','<>',-1),
                                                  ('Essaie1','<=','Séville')],'and'),
                       attendu, "Erreur selection_multiple_melange 6")

    attendu = [['Essaie1', 'Essaie2','Essaie3'],['Toulouse','-12','35'],
                 ['Quimper','34','1.4'],['Montpellier','-1','-1']]
    self.assertEqual(selection_multiple(liste, [('Essaie3', '>=', -23.1),
                                                  ('Essaie2','<=',121),
                                                  ('Essaie1','<>','Blagnac'),
                                                  ('Essaie1','>=','Fons')],'and'),
                       attendu, "Erreur selection_multiple_melange 7")



  """
  Étape 6
  """
  """
  FONCTION min(Si, nomDeColonne):
  """


  def test_min_base(self):
    attendu = 50
    self.assertEqual(min(S1_test,'montant'), attendu, "Erreur test_min")

  def test_min_negatif(self):
    attendu = -600
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','20394']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_negatif")

    attendu = -20394
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','-20394']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_negatif")

  def test_min_zero(self):
    attendu = 0
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','9'],['Moyen','Salut','0'],
           ['Present','Absent','20394']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_zero")

    liste=[['Attendu','Capacité','Montant'],['Simple','Bonjour','0'],
           ['Difficile','Aurevoir','0'],['Moyen','Salut','0'],
           ['Present','Absent','0']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_zero")

  def test_min_un_ele(self):
    attendu = 53
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_un_ele")

  def test_min_vide(self):
    attendu = []
    liste = [['Attendu','Capacité','Montant']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_vide")

  def test_min_float(self):
    attendu = 0.445
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.34'],
             ['Difficile','Aurevoir','9.6'],['Moyen','Salut','0.445'],
           ['Present','Absent','20394']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float")

    attendu = 0.2
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','9.1'],['Moyen','Salut','0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float")

  def test_min_float_negatif(self):
    attendu = -9.1
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float_negatif")

    attendu = -20394.563
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','-20394.563']]
    self.assertEqual(min(liste,'Montant'), attendu, "Erreur test_min_float")  


  """
  FONCTION max(Si, nomDeColonne):
  """

  def test_max_base(self):
    attendu = 2100
    self.assertEqual(max(S1_test,'montant'), attendu, "Erreur test_max de base")

  def test_max_negatif(self):
    attendu = 20394
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','20394']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_negatif")

    attendu = -150
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555']
             ,['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','-20394']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_negatif")

  def test_max_zero(self):
    attendu = 555
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','0'],
             ['Difficile','Aurevoir','9'],['Moyen','Salut','555'],
           ['Present','Absent','0']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_zero")

    attendu = 0
    liste=[['Attendu','Capacité','Montant'],['Simple','Bonjour','0'],
           ['Difficile','Aurevoir','0'],['Moyen','Salut','0'],
           ['Present','Absent','0']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_zero")

  def test_max_un_ele(self):
    attendu = 53
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_un_ele")

  def test_max_vide(self):
    attendu = []
    liste = [['Attendu','Capacité','Montant']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_vide")

  def test_max_float(self):
    attendu = 20394
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.34'],
             ['Difficile','Aurevoir','9.6'],['Moyen','Salut','0.445'],
           ['Present','Absent','20394']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float")

    attendu = 20394.563
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','9.1'],['Moyen','Salut','0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float")

  def test_max_float_negatif(self):
    attendu = 20394.563
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float_negatif")

    attendu = -0.2
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','-20394.563']]
    self.assertEqual(max(liste,'Montant'), attendu, "Erreur test_max_float")



  """
  FONCTION compte(Si, nomDeColonne):
  """

  def test_compte_base(self):
    attendu = 9
    self.assertEqual(compte(S2_test,'copro'), attendu, "Erreur test_compte_base")

  def test_compte_negatif(self):
    attendu = 4
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','20394']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_negatif")

    attendu = 4
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','-20394']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_negatif")

  def test_compte_zero(self):
    attendu = 4
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','9'],['Moyen','Salut','0'],
           ['Present','Absent','20394']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_zero")

    liste=[['Attendu','Capacité','Montant'],['Simple','Bonjour','0'],
           ['Difficile','Aurevoir','0'],['Moyen','Salut','0'],
           ['Present','Absent','0']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_zero")

  def test_compte_un_ele(self):
    attendu = 1
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_un_ele")

  def test_comtpe_vide(self):
    attendu = 0
    liste = [['Attendu','Capacité','Montant']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_videf")

  def test_compte_float(self):
    attendu = 4
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.34'],
             ['Difficile','Aurevoir','9.6'],['Moyen','Salut','0.445'],
           ['Present','Absent','20394']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float")

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','9.1'],['Moyen','Salut','0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float")

  def test_compte_float_negatif(self):
    attendu = 4
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float_negatif")

    attendu = 4
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','-20394.563']]
    self.assertEqual(compte(liste,'Montant'), attendu, "Erreur test_compte_float")



  """
  FONCTION somme(Si, nomDeColonne):
  """

  def test_somme_base(self):
    attendu = 5000
    self.assertEqual(somme(S1_test, 'montant'), attendu, "Erreur test_somme_base")

  def test_somme_negatif(self):
    attendu = 20199
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','20394']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_negatif")

    attendu = -21699
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','-20394']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_negatif")

  def test_somme_zero(self):
    attendu = 20403
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','0'],
             ['Difficile','Aurevoir','9'],['Moyen','Salut','0'],
           ['Present','Absent','20394']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_zero")

    attendu = 0
    liste=[['Attendu','Capacité','Montant'],['Simple','Bonjour','0'],
           ['Difficile','Aurevoir','0'],['Moyen','Salut','0'],
           ['Present','Absent','0']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_zero")

  def test_somme_un_ele(self):
    attendu = 53
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_un_ele")

  def test_somme_vide(self):
    attendu = 0
    liste = [['Attendu','Capacité','Montant']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_vide")

  def test_somme_float(self):
    attendu = 20959.385
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.34'],
             ['Difficile','Aurevoir','9.6'],['Moyen','Salut','0.445'],
           ['Present','Absent','20394']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float")

    attendu = 20959.363
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','9.1'],['Moyen','Salut','0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float")

  def test_somme_float_negatif(self):
    attendu = 20940.763
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float_negatif")

    attendu = -20959.363
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','-20394.563']]
    self.assertEqual(somme(liste,'Montant'), attendu, "Erreur test_somme_float")



  """
  FONCTION moyenne(Si, nomDeColonne):
  """
  def test_moyenne_base(self):
    attendu = 833.33
    self.assertEqual(moyenne(S1_test,'montant'), attendu, "Erreur test_moyenne_base")

  def test_moyenne_negatif(self):
    attendu = 5049.75
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','20394']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_negatif")

    attendu = -5424.75
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
           ['Present','Absent','-20394']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_negatif")

  def test_moyenne_zero(self):
    attendu = 5239.5
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','9'],['Moyen','Salut','0'],
           ['Present','Absent','20394']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_zero")

    attendu = 0
    liste=[['Attendu','Capacité','Montant'],['Simple','Bonjour','0'],
           ['Difficile','Aurevoir','0'],['Moyen','Salut','0'],
           ['Present','Absent','0']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_zero")

  def test_moyenne_un_ele(self):
    attendu = 53
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_un_ele")

  def test_moyenne_vide(self):
    attendu = 0
    liste = [['Attendu','Capacité','Montant']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_vide")

  def test_moyenne_float(self):
    attendu = 5239.85
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.34'],
             ['Difficile','Aurevoir','9.6'],['Moyen','Salut','0.445'],
           ['Present','Absent','20394']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_float")

    attendu = 5239.84
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','9.1'],['Moyen','Salut','0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_float")

  def test_moyenne_float_negatif(self):
    attendu = 5235.19
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','20394.563']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_float_negatif")

    attendu = -5239.84
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555.5'],
             ['Difficile','Aurevoir','-9.1'],['Moyen','Salut','-0.2'],
           ['Present','Absent','-20394.563']]
    self.assertEqual(moyenne(liste,'Montant'), attendu, "Erreur test_moyenne_float")

  """
  Étape 7
  """
  """
  FONCTION ordonne(S i , nomDeColonne, sens)
  """


  def test_ordonne_base(self):
    attendu = [['copro','libelle','pu'],['P01','Chaise','250'],['P04','Lampe','100'],['P05','Lit','250'],
               ['P02','Table','1000'],['P03','Tabouret','50']]
    self.assertEqual(ordonne(S3_test,'libelle','croissant'), attendu, 
                       "Erreur test_ordonne_base S3")

  def test_ordonne_vide(self):
    liste = []
    attendu = []
    self.assertEqual(ordonne(liste,'libelle','croissant'), attendu, 
                     "Erreur test_ordonne_vide 1")

    liste = [['copro','libelle','pu']]
    attendu = [['copro','libelle','pu']]
    self.assertEqual(ordonne(liste,'libelle','croissant'), attendu, 
                       "Erreur test_ordonne_vide 2")

    liste = [['copro','libelle','pu'],['','',''],['','',''],['','','']]
    attendu = [['copro','libelle','pu'],['','',''],['','',''],['','','']]
    self.assertEqual(ordonne(liste,'libelle','decroissant'), attendu, 
                       "Erreur test_ordonne_vide 3")


  def test_ordonne_mal_orthographié(self):
    attendu = 'Votre sens est faux ou mal orthographié'
    self.assertEqual(ordonne(S2_test, 'qte','decrissant'), attendu, 
    "Erreur test_ordonne_mal_orthographié S2")

  def test_ordonne_un_element(self):
    attendu = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    self.assertEqual(ordonne(liste,'Capacité','croissant'), attendu, 
                     "Erreur test_ordonne_un_element")

  def test_ordonne_meme_element(self):
    attendu = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53'],
               ['Difficile','Bonjour','53'],['Facile','Bonjour','-53'],
               ['Simple','Bonjour','53.7'],['Oui','Bonjour','123']]

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53'],
               ['Difficile','Bonjour','53'],['Facile','Bonjour','-53'],
               ['Simple','Bonjour','53.7'],['Oui','Bonjour','123']]
    self.assertEqual(ordonne(liste,'Capacité','croissant'), attendu, 
                     "Erreur test_ordonne_meme_element")


  def test_ordonne_int(self):
    attendu = [['copro','libelle','pu'],['P02','Table','1000'],['P01','Chaise','250'],
                 ['P05','Lit','250'],['P04','Lampe','100'],['P03','Tabouret','50']]
    self.assertEqual(ordonne(S3_test,'pu','decroissant'), attendu, 
                       "Erreur test_ordonne_int S3")

    attendu = [['nufact','copro','qte'],['1','P02','1'],['1','P04','1'],
                 ['2','P04','1'],['3','P03','1'],['6','P01','1'],['4','P04','2'],
                 ['5','P02','2'],['1','P01','4'],['2','P03','6']]
    self.assertEqual(ordonne(S2_test,'qte','croissant'), attendu, 
                       "Erreur test_ordonne_int S2")

  def test_ordonne_string(self):
    attendu = [['copro','libelle','pu'],['P03','Tabouret','50'],
                 ['P02','Table','1000'],['P05','Lit','250'],
                 ['P04','Lampe','100'],['P01','Chaise','250']]
    self.assertEqual(ordonne(S3_test,'libelle','decroissant'), attendu, 
                       "Erreur test_ordonne_base S3")

  def test_ordonne_float(self):
    attendu = [['Attendu','Capacité','Montant'],['Moyen','Salut','0.445'],
                 ['Toujours','Réfléchir','9.6'],['Difficile','Aurevoir','12'],
                 ['Simple','Bonjour','555.34'],['Present','Absent','20394']]

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.34'],
               ['Difficile','Aurevoir','12'],['Moyen','Salut','0.445'],
               ['Present','Absent','20394'],['Toujours','Réfléchir','9.6']]
    self.assertEqual(ordonne(liste,'Montant','croissant'), attendu,
                       "Erreur test_ordonne_float 1")

    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','20394.563'],
                 ['Simple','Bonjour','555.5'],['Difficile','Aurevoir','12'],
               ['Toujours','Réfléchir','9.6'],['Moyen','Salut','0.2']]

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
               ['Difficile','Aurevoir','12'],['Moyen','Salut','0.2'],
               ['Present','Absent','20394.563'],['Toujours','Réfléchir','9.6']]
    self.assertEqual(ordonne(liste,'Montant','decroissant'), attendu, 
                       "Erreur test_ordonne_float 2")

  def test_ordonne_negatif(self):
    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','20394'],
               ['Simple','Bonjour','555'],['Moyen','Salut','-150'],
                 ['Difficile','Aurevoir','-600']]
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
               ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
               ['Present','Absent','20394']]
    self.assertEqual(ordonne(liste,'Montant','decroissant'), attendu,
                       "Erreur test_ordonne_negatif 1")


    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','-20394'],
                 ['Difficile','Aurevoir','-600'],['Simple','Bonjour','-555'],
                 ['Moyen','Salut','-150']]
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
               ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
               ['Present','Absent','-20394']]
    self.assertEqual(ordonne(liste,'Montant','croissant'), attendu, 
                       "Erreur test_ordonne_negatif 2")

  
  
  """
  FONCTION ordonne_multiple(S i , [liste de nomDeColonne], sens)
  """

  def test_ordonne_multiple_base(self):
    attendu = [['nufact','copro','qte'],['2','P03','6'],['1','P01','4'],['4','P04','2'],
               ['5','P02','2'],['1','P04','1'],['2','P04','1'],['3','P03','1'],['1','P02','1'],
               ['6','P01','1']]
    self.assertEqual(ordonne_multiple(S2_test, ['qte','copro'],'decroissant'), attendu, 
    "Erreur test_ordonne_multiple_base S2")

  def test_ordonne_multiple_vide(self):
    liste = []
    attendu = []
    self.assertEqual(ordonne_multiple(liste,['libelle','nufact'],'croissant'), attendu, 
                     "Erreur test_ordonne_multiple_vide 1")

    liste = [['copro','libelle','pu']]
    attendu = [['copro','libelle','pu']]
    self.assertEqual(ordonne_multiple(liste,['libelle'],'croissant'), attendu, 
                     "Erreur test_ordonne_multiple_vide 2")

    liste = [['copro','libelle','pu'],['','',''],['','',''],['','','']]
    attendu = [['copro','libelle','pu'],['','',''],['','',''],['','','']]
    self.assertEqual(ordonne_multiple(liste, ['libelle','pu'],'decroissant'), attendu, 
                     "Erreur test_ordonne_multiple_vide 3")

  def test_ordonne_multiple_mal_orthographié(self):
    attendu = 'Votre sens est faux ou mal orthographié'
    self.assertEqual(ordonne_multiple(S2_test, ['qte','copro'],'decrissant'), attendu, 
    "Erreur test_ordonne_multiple_mal_orthographié S2")


  def test_ordonne_multiple_un_element(self):
    attendu = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53']]
    self.assertEqual(ordonne_multiple(liste,['Capacité','Attendu'],'croissant'), attendu,
                     "Erreur test_ordonne_multiple_un_element")

  def test_ordonne_multiple_meme_element(self):
    attendu = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53'],
             ['Difficile','Bonjour','53'],['Facile','Bonjour','53'],
             ['Simple','Bonjour','53'],['Oui','Bonjour','53']]

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','53'],
             ['Difficile','Bonjour','53'],['Facile','Bonjour','53'],
             ['Simple','Bonjour','53'],['Oui','Bonjour','53']]
    self.assertEqual(ordonne_multiple(liste,['Montant','Capacité'],'decroissant'), attendu, 
                     "Erreur test_ordonne_multiple_meme_element")


  def test_ordonne_multiple_int(self):
    attendu = [['copro','libelle','pu'],['P02','Table','1000'],['P05','Lit','250'],
               ['P01','Chaise','250'],['P04','Lampe','100'],['P03','Tabouret','50']]
    self.assertEqual(ordonne_multiple(S3_test,['pu','copro'],'decroissant'), attendu, 
                     "Erreur test_ordonne_multiple_int S3")

    attendu = [['nufact','copro','qte'],['6','P01','1'],['1','P02','1'],['3','P03','1'],
               ['1','P04','1'],['2','P04','1'],['5','P02','2'],['4','P04','2'],
               ['1','P01','4'],['2','P03','6']]
    self.assertEqual(ordonne_multiple(S2_test,['qte','copro'],'croissant'), attendu, 
                     "Erreur test_ordonne_multiple_int S2")

  def test_ordonne_multiple_string(self):
    attendu = [['copro','libelle','pu'],['P03','Tabouret','50'],
               ['P02','Table','1000'],['P05','Lit','250'],
               ['P04','Lampe','100'],['P01','Chaise','250']]
    self.assertEqual(ordonne_multiple(S3_test,['libelle'],'decroissant'), attendu, 
                     "Erreur test_ordonne_base S3")

  def test_ordonne_multiple_float(self):
    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','20394'],
               ['Simple','Bonjour','555.34'],['Toujours','Réfléchir','9.6'],
               ['Difficile','Salut','12'],['Moyen','Salut','12.445']]

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.34'],
             ['Difficile','Salut','12'],['Moyen','Salut','12.445'],
             ['Present','Absent','20394'],['Toujours','Réfléchir','9.6']]
    self.assertEqual(ordonne_multiple(liste,['Capacité','Montant'],'croissant'), attendu,
                     "Erreur test_ordonne_multiple_float 1")

    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','20394.563'],
               ['Simple','Bonjour','555.5'],['Difficile','Aurevoir','12'],
             ['Toujours','Réfléchir','9.6'],['Moyen','Salut','0.2']]

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.5'],
             ['Difficile','Aurevoir','12'],['Moyen','Salut','0.2'],
             ['Present','Absent','20394.563'],['Toujours','Réfléchir','9.6']]
    self.assertEqual(ordonne_multiple(liste,['Montant'],'decroissant'), attendu, 
                     "Erreur test_ordonne_multiple_float 2")

  def test_ordonne_multiple_negatif(self):
    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','20394'],
               ['Simple','Bonjour','555'],['Moyen','Salut','-150'],
               ['Difficile','Aurevoir','-600']]
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
             ['Present','Absent','20394']]
    self.assertEqual(ordonne_multiple(liste,['Montant','Attendu'],'decroissant'), attendu,
                     "Erreur test_ordonne_multiple_negatif 1")


    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','-20394'],
               ['Difficile','Aurevoir','-600'],['Simple','Bonjour','-555'],
               ['Moyen','Salut','-150']]
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
             ['Present','Absent','-20394']]
    self.assertEqual(ordonne_multiple(liste,['Montant'],'croissant'), attendu, 
                     "Erreur test_ordonne_multiple_negatif 2")

  def test_ordonne_multiple_melange(self):
    attendu = [['Attendu','Capacité','Montant'],['Present','Absent','20394'],
               ['Simple','Bonjour','555.76'],['Moyen','Salut','-150'],
               ['Difficile','Aurevoir','-600']]
    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','555.76'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150'],
             ['Present','Absent','20394']]
    self.assertEqual(ordonne_multiple(liste,['Montant','Attendu'],'decroissant'), attendu,
                     "Erreur test_ordonne_multiple_melange 1")


    attendu = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
               ['Present','Absent','-20394.999'],['Moyen','Merci','0.09'],
               ['Moyen','Salut','-150.1'],['Difficile','Aurevoir','-600']]

    liste = [['Attendu','Capacité','Montant'],['Simple','Bonjour','-555'],
             ['Difficile','Aurevoir','-600'],['Moyen','Salut','-150.1'],
             ['Moyen','Merci','0.09'],['Present','Absent','-20394.999']]
    self.assertEqual(ordonne_multiple(liste,['Attendu','Montant'],'decroissant'), attendu, 
                     "Erreur test_ordonne_multiple_melange 2")



  """
  Étape 8
  """
  """
  FONCTION jointure(S i , S j , nomDeColonne)
  """


  def test_jointure_base(self):
    attendu = [['nufact','datefact','montant','nufact','copro','qte'],
               ['1','04/04/2019','2100','1','P02','1'],
               ['1','04/04/2019','2100','1','P01','4'],
               ['1','04/04/2019','2100','1','P04','1'],
               ['2','11/10/2019','400','2','P03','6'],
               ['2','11/10/2019','400','2','P04','1'],
               ['3','12/11/2019','50','3','P03','1'],
               ['4','31/12/2019','200','4','P04','2'],
               ['5','02/01/2020','2000','5','P02','2'],
               ['6','12/02/2020','250','6','P01','1']]
    self.assertEqual(jointure(S1_test, S2_test,'nufact'), attendu, 
                     "Erreur test_jointure_base S1 S2")

    attendu = [['nufact','copro','qte','copro','libelle','pu'],
               ['1','P02','1','P02','Table','1000'],
               ['1','P01','4','P01','Chaise','250'],
               ['1','P04','1','P04','Lampe','100'],
               ['2','P03','6','P03','Tabouret','50'],
               ['2','P04','1','P04','Lampe','100'],
               ['3','P03','1','P03','Tabouret','50'],
               ['4','P04','2','P04','Lampe','100'],
               ['5','P02','2','P02','Table','1000'],
               ['6','P01','1','P01','Chaise','250']]
    self.assertEqual(jointure(S2_test, S3_test,'copro'), attendu, 
                     "Erreur test_jointure_base S2 S3")




    attendu = [['nufact','datefact','montant','nufact','copro','qte','copro','libelle','pu'],
               ['1','04/04/2019','2100','1','P02','1','P02','Table','1000'],
               ['1','04/04/2019','2100','1','P01','4','P01','Chaise','250'],
               ['1','04/04/2019','2100','1','P04','1','P04','Lampe','100'],
               ['2','11/10/2019','400','2','P03','6','P03','Tabouret','50'],
               ['2','11/10/2019','400','2','P04','1','P04','Lampe','100'],
               ['3','12/11/2019','50','3','P03','1','P03','Tabouret','50'],
               ['4','31/12/2019','200','4','P04','2','P04','Lampe','100'],
               ['5','02/01/2020','2000','5','P02','2','P02','Table','1000'],
               ['6','12/02/2020','250','6','P01','1','P01','Chaise','250']]
    self.assertEqual(jointure(S1_test,jointure(S2_test, S3_test,'copro'),'nufact'), 
                     attendu, "Erreur test_jointure_base S1 (S2 S3)")

  def test_jointure_colonne_non_valide(self):
    attendu = "La colonne n'est pas présente dans la liste i ou j"
    self.assertEqual(jointure(S2_test, S3_test,'copo'), attendu, 
                     "Erreur test_jointure_colonne_non_valide S2 S3")

  def test_jointure_vide(self):
    liste_1 = []
    liste_2 = []
    attendu = []
    self.assertEqual(jointure(liste_1, liste_2,'copro'), attendu, 
                     "Erreur test_jointure_vide liste_1 liste_2")


    liste_2 = [['nufact','datefact','montant'],
               ['1','04/04/2019','2100'],
               ['1','04/04/2019','2100'],
               ['1','04/04/2019','2100'],
               ['2','11/10/2019','400'],
               ['2','11/10/2019','400'],
               ['3','12/11/2019','50']]
    attendu = [['nufact','datefact','montant'],
               ['1','04/04/2019','2100'],
               ['1','04/04/2019','2100'],
               ['1','04/04/2019','2100'],
               ['2','11/10/2019','400'],
               ['2','11/10/2019','400'],
               ['3','12/11/2019','50']]
    self.assertEqual(jointure(liste_1, liste_2,'nufact'), attendu, 
                     "Erreur test_jointure_vide liste_1 liste_2")

    liste_2 = [['','',''],['','',''],['','',''],
               ['','',''],['','','']]

    attendu = [['','',''],['','',''],['','',''],
               ['','',''],['','','']]
    self.assertEqual(jointure(liste_1, liste_2,''), attendu,
                     "Erreur test_jointure_vide liste_1 liste_2")

    liste_1 = [['archi','voiture']]
    liste_2 = [['nufact','base','archi'],['','',''],['','',''],
               ['','',''],['','','']]

    attendu = [['archi','voiture','nufact','base','archi'],['','',''],['','',''],
               ['','',''],['','','']]
    self.assertEqual(jointure(liste_1, liste_2,'archi'), attendu, 
                   "Erreur test_jointure_vide liste_1 liste_2")



  def test_jointure_random(self):
    liste_1 = [['nufact','datefact','montant'],
               ['1','04/04/2019','2100'],
               ['2','11/10/2019','400'],
               ['3.78','12/11/2019','50.9'],
               ['5','02/01/2020','2000'],
               ['-7','','']]
    liste_2 = [['nufact','copro','qte'],
                 ['1','P02','1'],
                 ['1','P01','4.8'],
                 ['1','P04','1'],
                 ['2','P03','6'],
                 ['3.78','P03','1'],
                 ['5','P02','2'],
                 ['-7','P04','2']]


    attendu = [['nufact','datefact','montant','nufact','copro','qte'],
                 ['1','04/04/2019','2100','1','P02','1'],
                 ['1','04/04/2019','2100','1','P01','4.8'],
                 ['1','04/04/2019','2100','1','P04','1'],
                 ['2','11/10/2019','400','2','P03','6'],
                 ['3.78','12/11/2019','50.9','3.78','P03','1'],
                 ['5','02/01/2020','2000','5','P02','2'],
                 ['-7','','','-7','P04','2']]
    self.assertEqual(jointure(liste_1, liste_2,'nufact'), attendu, 
                     "Erreur test_jointure_random liste_1 liste_2")




    liste_1 = [['nufact','datefact','montant'],
                 ['1','04/04/2019','2100'],
                 ['2','11/10/2019','400'],
                 ['3.78','12/11/2019','50.9'],
                 ['5','02/01/2020','2000']]

    liste_3 = [['datefact','activités'],
                 ['04/04/2019','Natation'],
                 ['11/10/2019','Volleyball'],
                 ['11/10/2019','Tir à larc'],
                 ['12/11/2019','Escalade'],
                 ['02/01/2020','Judo'],
                 ['02/01/2020','Gym']]

    attendu = [['nufact','datefact','montant','datefact','activités'],
                 ['1','04/04/2019','2100','04/04/2019','Natation'],
                 ['2','11/10/2019','400','11/10/2019','Volleyball'],
                 ['2','11/10/2019','400','11/10/2019','Tir à larc'],
                 ['3.78','12/11/2019','50.9','12/11/2019','Escalade'],
                 ['5','02/01/2020','2000','02/01/2020','Judo'],
                 ['5','02/01/2020','2000','02/01/2020','Gym']]
    self.assertEqual(jointure(liste_1, liste_3,'datefact'), attendu, 
                       "Erreur test_jointure_random liste_1 liste_3")



  """
  FONCTION selection_simple avec comme argument jointure (fiche etape)
  """
  def test_selection_simple_jointure(self):
    attendu = [['nufact','datefact','montant','nufact','copro','qte','copro','libelle',
                'pu'],
               ['1','04/04/2019','2100','1','P02','1','P02','Table','1000'],
               ['1','04/04/2019','2100','1','P01','4','P01','Chaise','250'],
               ['1','04/04/2019','2100','1','P04','1','P04','Lampe','100']]
    self.assertEqual(selection_simple(jointure(S1_test,jointure(S2_test, S3_test,
                                              'copro'),'nufact'),
                                      'datefact','=','04/04/2019'), attendu, 
                                      "Erreur test_selection_simple_jointure &S S2 S3")


  """
  FONCTION projection_simple avec comme argument selection_simple et 
  jointure (fiche etape)
  """
  def test_projection_selection_simple_jointure(self):
    attendu = [['libelle'],
                 ['Table'],
                 ['Chaise'],
                 ['Lampe']]
    self.assertEqual(projection_simple(selection_simple(jointure(S1_test, 
                            jointure(S2_test, S3_test,'copro'),'nufact'),
                            'datefact','=','04/04/2019'),'libelle' ),
                            attendu,
                            "Erreur test_projection_selection_simple_jointure S1 S2 S3")







if __name__ == '__main__':
  if len(sys.argv) == 4:
    s1,s2,s3=chargement_donnees(sys.argv[1],sys.argv[2],sys.argv[3])


    """Prompt"""

    """
    structures va permettre de faire le choix de structure lors du choix de fonction fait
    par l'utilisateur, car lors de la demande l'utilisateur va rentrer son choix et son
    choix va être sous forme de string alors que l'on souhaite que lorsqu'il choisit
    son choix fasse référence aux listes de structures déjà existante.
    """

    structures = [s1, s2, s3]

    def affichage_choix_colonne(choix_structure):
      print("Vous avez le choix entre les colonnes suivantes:\n")
      if choix_structure == 0:
        for i in range(len(s1[0])):
          print(s1[0][i])

      elif choix_structure == 1:
        for i in range(len(s2[0])):
          print(s2[0][i])

      elif choix_structure == 2:
         for i in range(len(s3[0])):
           print(s3[0][i])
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

    choix_fonction = ['projection_simple','projection_multiple',
                    'projection_simple_distinct',
                    'projection_multiple_distinct','selection_simple','selection_multiple',
                    'min','max','compte','somme','moyenne','ordonne','ordonne_multiple',
                    'jointure']

    print("Voici les différentes fonctions possibles:")
    for i in range (len(choix_fonction)):
      print(choix_fonction[i])
    choix_utilisateur = input("Veuillez choisir une fonction (Q pour sortir): ")

    while choix_utilisateur != "Q":

      """On demande quel structure on souhaite utilisé, nom_structure va renvoyer la
      structure demandé"""
      index_structure = input(
        "Indice de la structure (0 pour s1, 1 pour s2, 2 pour s3): ")
      bien_rentre = isnumber(index_structure)

      while bien_rentre == 's' or bien_rentre == 'f' or int(index_structure) < 0 or int(index_structure) >= 3 :
        index_structure = input(
          "L'indice de votre structure doit être égale à 0 pour s1, 1 pour s2 et 2 pour s3: ")
        bien_rentre = isnumber(index_structure)

      index = int(index_structure)
      structure_utilise = structures[index] 
      affichage_choix_colonne(index)

      if choix_utilisateur == "projection_simple":
        choix_colonne = input("Choix de la colonne: ")

        resultat = projection_simple(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1) + ","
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
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1) + ","
               + choix_colonne + "):\n", resultat)

      elif choix_utilisateur == "projection_simple_distinct":
        choix_colonne = input("Choix de la colonne: ")
        resultat = projection_simple_distinct(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1) + "," 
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
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1) + ","
              + choix_colonne + "):\n", resultat)

      elif choix_utilisateur == "selection_simple":
        choix_colonne = input("Choix de la colonne: ")
        choix_operateur = input("Choix de l'opérateur: ")
        choix_valeur = input("Choix de la valeur qui servira pour la comparaison: ")
        resultat = selection_simple(structure_utilise, choix_colonne, choix_operateur,
                                  choix_valeur)
        print("Résultat pour "+ choix_utilisateur + "(s" + str(index+1) + ","
             + choix_colonne + ", " + choix_operateur + ", " + choix_valeur +
             "):\n", resultat)

      elif choix_utilisateur == "selection_multiple":
        liste_comparaison = []
        choix_colonne = input(
          "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
        choix_operateur = input("Rentrer l'opérateur souhaitée: ")
        choix_valeur = input("Rentrer la valeur à comparer: ")
        while choix_colonne != 'S':
          liste_comparaison.append((choix_colonne,choix_operateur,choix_valeur))
          choix_colonne = input(
            "Rentrer le nom d'une colonne (S si vous n'avez plus de colonnes à rentrer): ")
          if choix_colonne == 'S':
            break
          choix_operateur = input("Rentrer l'opérateur souhaitée: ")
          choix_valeur = input("Rentrer la valeur à comparer: ")
        operateur_booleen = input("Choix opérateur entre and et or: ")
        resultat = selection_multiple(structure_utilise, liste_comparaison,
                                    operateur_booleen)
        print("Résultat pour " + choix_utilisateur + "((s" + str(index+1)
              + "," + str(liste_comparaison) + "," + str(operateur_booleen) + "):\n",
              resultat)


      elif choix_utilisateur == "min":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = min(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1)
              +"," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "max":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = max(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1)
              + "," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "compte":
        choix_colonne = input("Choix de la colonne: ")
        resultat = compte(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1)
              + ","+ choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "somme":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = somme(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1)
              + "," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "moyenne":
        choix_colonne = input("Veuillez choisir une colonne de type numérique: ")
        resultat = moyenne(structure_utilise,choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1)
              + "," + choix_colonne + "):\n", resultat)


      elif choix_utilisateur == "ordonne":
        choix_colonne = input("Choix de la colonne: ")
        sens = input("croissant ou decroissant: ")
        resultat = ordonne(structure_utilise,choix_colonne,sens)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1)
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
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1) 
              + "," + choix_colonne + ", " + sens+ "):\n", resultat)

      elif choix_utilisateur == "jointure":
        index_structure_2 = input(
          "Indice de la 2ème structure (0 pour s1, 1 pour s2, 2 pour s3): ")
        bien_rentre_2 = isnumber(index_structure_2)
        while bien_rentre_2 == 's' or bien_rentre_2 == 'f' or int(index_structure_2) < 0 or int(index_structure_2) > 3:
          index_structure_2 = input(
          "L'indice de votre structure doit être égale à 0 pour s1, 1 pour s2 et 2 pour s3: ")
          bien_rentre_2 = isnumber(index_structure_2)

        index_2 = int(index_structure_2)
        structure_utilise_2 = structures[index_2]
        affichage_choix_colonne(index_2)
        choix_colonne = input("Choix de la colonne: ")

        resultat = jointure(structure_utilise, structure_utilise_2, choix_colonne)
        print("Résultat pour " + choix_utilisateur + "(s" + str(index+1)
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


