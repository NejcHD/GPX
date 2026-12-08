import pandas as pd

tabela = pd.read_csv('aktivnosti.csv')

print(tabela.head())
print("Število treningov:", len(tabela))


mediana_visine = tabela["avg_altitude"].median()
tabela["avg_altitude"] = tabela["avg_altitude"].fillna(mediana_visine)  # fillna nadomesti mankajoce z mediano

mediana_stHribov = tabela["num_hills"].median()
tabela["num_hills"] = tabela["num_hills"].fillna(mediana_stHribov)

mediana_utripa = tabela["avg_heartrate"].median()
tabela["avg_heartrate"] = tabela["avg_heartrate"].fillna(mediana_utripa)

mediana_kalorij = tabela["calories"].median()
tabela["calories"] = tabela["calories"].fillna(mediana_kalorij)

mediana_hitrosti = tabela["avg_speed"].median()
tabela["avg_speed"] = tabela["avg_speed"].fillna(mediana_hitrosti)

print("Manjkajoče vrednosti po stolpcih:")
print(tabela.isna().sum())  # lsna ce manka podatek


najmanjsa_razdalja = tabela["total_distance"].min()
najvecja_razdalja = tabela["total_distance"].max()

tabela["razdalja_minmax"] = (
    (tabela["total_distance"] - najmanjsa_razdalja)
    / (najvecja_razdalja - najmanjsa_razdalja)
)

print(tabela[["total_distance", "razdalja_minmax"]].head())

print("Najmanjša skalirana razdalja:", tabela["razdalja_minmax"].min())
print("Največja skalirana razdalja:", tabela["razdalja_minmax"].max())



# racunanje kalor  z score


povprecje_kalorij = tabela["calories"].mean()
odklon_kalorij = tabela["calories"].std()  # standardni odklon

tabela["kalorije_zscore"] = ( (tabela["calories"] - povprecje_kalorij) / odklon_kalorij)

print(tabela[["calories", "kalorije_zscore"]].head())

print("Povprečje Z-Score:", tabela["kalorije_zscore"].mean())
print("Standardni odklon Z-Score:", tabela["kalorije_zscore"].std())



#diskretizacija


tabela["razdalja_razred"] = pd.cut(
    tabela["total_distance"],
    bins=3,
    labels=["kratka", "srednja", "dolga"]
)

print(tabela[["total_distance", "razdalja_razred"]].head(10))

print(tabela["razdalja_razred"].value_counts(sort=False))


# one hot
tabela = pd.get_dummies(tabela, columns=["sport"], dtype=int)
print(tabela[["sport_Biking", "sport_Running", "sport_Other", "sport_Unknown"]].head())

tabela.to_csv("aktivnosti_pripravljene.csv", index=False)

print("Pripravljeni podatki so shranjeni.")
