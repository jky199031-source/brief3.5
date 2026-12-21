import pandas as pd

lecteurs = pd.read_csv("lecteurs.csv")
emprunts = pd.read_csv("emprunts.csv")
livres = pd.read_csv("livres.csv")

# 1)
print(len(lecteurs))


# 2)
print(len(emprunts["date_emprunt"]))

# 3)
