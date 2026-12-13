import pandas as pd

df = pd.read_csv("sharing_services.csv")

for col in ["sharing_veicoli", "sharing_veicoli_tipologia", "sharing_veicoli_indicatori"]:
    df[col] = df[col].astype(str).str.strip()

mappa_servizi = {
    "bike sharing": "Bike Sharing",
    "car sharing": "Car Sharing",
    "scooter sharing": "Scooter Sharing",
    "monopattini": "E-Scooters",
}
df["service_type"] = df["sharing_veicoli"].replace(mappa_servizi)

mappa_tipologia = {
    "Free floating": "Free Floating",
    "Free Floating": "Free Floating",
    "Station Based": "Station Based",
    "Free Floating+Station Based": "Free Floating + Station Based",
}
df["operating_model"] = df["sharing_veicoli_tipologia"].replace(mappa_tipologia)

mappa_indicatori = {
    "Abbonati annuali": "Annual Subscribers",
    "biciclette totale": "Total Bicycles",
    "Noleggi medi giornalieri totale": "Avg. Daily Rentals (Total)",
    "Numero stazioni": "Number of Stations",
    "Aree di sosta": "Parking Areas",
    "Autovetture totale": "Total Cars",
    "autovetture totale": "Total Cars",
    "Numero di iscritti": "Registered Users",
    "Stalli di sosta": "Parking Stalls",
    "Autovetture elettriche": "Electric Cars",
    "biciclette elettriche": "Electric Bicycles",
    "scooter totale": "Total Mopeds/Scooters",
    "Scooter totale": "Total Mopeds/Scooters",
    "scooter elettrici": "Electric Mopeds/Scooters",
    "Percorrenze annue": "Annual Mileage (km)",
    "Monopattini totale": "Total E-Scooters",
    "Noleggi medi giornalieri bike": "Avg. Daily Rentals (Bike)",
    "Noleggi medi giornalieri ebike": "Avg. Daily Rentals (E-Bike)",
    "Noleggi medi giornalieri ebike with child seat": "Avg. Daily Rentals (E-Bike w/ Child Seat)",
    "Autovetture Ibride": "Hybrid Cars",
}
df["indicator"] = df["sharing_veicoli_indicatori"].replace(mappa_indicatori)

df["has_note"] = df["note"].notna()
nota_lower = df["note"].fillna("").str.lower()
df["data_quality"] = "Standard"
df.loc[nota_lower.str.contains("parziale|attivo dal|non attivo dal|settembre|agosto|luglio"), "data_quality"] = "Partial Coverage/Period"
df.loc[nota_lower.str.contains("stimato"), "data_quality"] = "Estimated"

df_en = df[[
    "_id",
    "anno",
    "service_type",
    "operating_model",
    "indicator",
    "sharing_veicoli_valore",
    "has_note",
    "data_quality",
    "note",
]].rename(columns={
    "_id": "id",
    "anno": "year",
    "sharing_veicoli_valore": "value",
})

df_en.to_csv("sharing_services_clean_en.csv", index=False)
print("Saved: sharing_services_clean_en.csv")
print("Services:", df_en["service_type"].unique())
print("Operating models:", df_en["operating_model"].unique())
print("Unique indicators:", df_en["indicator"].nunique())
