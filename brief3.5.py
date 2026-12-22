import pandas as pd

lecteurs = pd.read_csv("lecteurs.csv")
emprunts = pd.read_csv("emprunts.csv")
livres = pd.read_csv("livres.csv")

# 1)
print(len(lecteurs))


# 2)
print(len(emprunts["date_emprunt"]))

# 3)
lecteurs_name = lecteurs.merge(emprunts, left_on="id", right_on="lecteur_id")
print(lecteurs_name)
lecteurs_by_emprunts= lecteurs_name.groupby("nom").size()
print(lecteurs_by_emprunts)

# 4)
