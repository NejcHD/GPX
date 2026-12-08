from sport_activities_features.tcx_manipulation import TCXFile
from sport_activities_features.hill_identification import HillIdentification
from sport_activities_features.topographic_features import TopographicFeatures
from multiprocessing import Pool
import pandas as pd
from pathlib import Path
from PreveriGPX import obdelaj_gpx


bralnik = TCXFile()


def obdelaj_datoteko(datoteka):
    print("Obdelujem:", datoteka, flush=True)

    trening = bralnik.read_one_file(str(datoteka))  # bralnik
    metrike = bralnik.extract_integral_metrics(trening)  # shrani podatke

   # print("Sport:", metrike["activity_type"])
    #print("Razdalja:", metrike["distance"])
   # print("Trajanje:", metrike["duration"])

    aktivnost = bralnik.extract_activity_data(trening)       #shrani podrobnejse pdoatke
   # print("Prvih pet višin:", aktivnost["altitudes"][:5])

    if len(aktivnost["altitudes"]) >= 2 and None not in aktivnost["altitudes"]:   # vsaj 2 visini
        iskalnik = HillIdentification(aktivnost["altitudes"], ascent_threshold=30)  # iskalnik  kje so spremembe vec od 30
        iskalnik.identify_hills()  # izvedemo brskalnik
        hribi = iskalnik.return_hills()  # koliko elementu vsebuje ta seznam

        stevilo_hribov = len(hribi)
        topografija = TopographicFeatures(hribi)
        povprecna_visina = topografija.avg_altitude_of_hills(
            aktivnost["altitudes"])  # izracuna poda nadmorsko ter zracuna povprecje visine
    else:
        stevilo_hribov = None
        povprecna_visina = None


    vrstica = {
        "ime_aktivnosti": datoteka.name,
        "id_sportnika": datoteka.parent.name,
        "sport": metrike["activity_type"],
        "total_distance": metrike["distance"],
        "total_duration": metrike["duration"],
        "calories": metrike["calories"],
        "num_hills": stevilo_hribov,
        "avg_altitude":  povprecna_visina,


        "avg_heartrate": metrike["hr_avg"],
        "avg_speed": metrike["speed_avg"],
    }
    #print(vrstica)
    return vrstica

if __name__ == "__main__":  # se zazene na ob zagonu main

    mapa = Path("Data2/Sport5")
    datoteke = list(mapa.rglob("*.tcx")) #rglob isce tud podmape
    print("Skupna stevilo datotek:", len(datoteke))

    mapa_gpx = Path("Data2/Sport2")
    datoteke_gpx = list(mapa_gpx.rglob("*.gpx"))
    print("Število GPX datotek:", len(datoteke_gpx))

    with Pool(8) as bazen:  # razdelimo na 8 procesov
        vrstice = bazen.map(obdelaj_datoteko, datoteke) # izvedemo proces
        vrstice_gpx = bazen.map(obdelaj_gpx, datoteke_gpx)

    vrstice.extend(vrstice_gpx)  # dodamo GPX treninge k TCX treningom

    tabel = pd.DataFrame(vrstice)
    tabel.to_csv("aktivnosti.csv", index=False)

    for par in tabel.groupby("sport"):
        sport = par[0]
        skupina = par[1]
        skupina.to_csv(f"{sport}.csv", index=False)

    print("Končano. Shranjenih treningov:", len(vrstice))

