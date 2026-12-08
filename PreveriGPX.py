from pathlib import Path
from sport_activities_features.gpx_manipulation import GPXFile
import pandas as pd



def obdelaj_gpx(datoteka):
    bralnik = GPXFile()
    trening = bralnik.read_one_file(str(datoteka))
    aktivnost = bralnik.extract_activity_data(trening)

    razdalja = aktivnost["total_distance"]

    casi = aktivnost["timestamps"]
    trajanje = (casi[-1] - casi[0]).total_seconds()
    povprecni_utrip = pd.Series(aktivnost["heartrates"]).mean()
    povprecna_visina = pd.Series(aktivnost["altitudes"]).mean()

    if trajanje > 0:
        povprecna_hitrost = razdalja / trajanje * 3.6
    else:
        povprecna_hitrost = None

    vrstica = {
        "ime_aktivnosti": datoteka.name,
        "id_sportnika": datoteka.parent.name,
        "sport": aktivnost["activity_type"] or "Unknown",
        "total_distance": razdalja,
        "total_duration": trajanje,
        "calories": None,
        "num_hills": None,
        "avg_altitude": povprecna_visina,
        "avg_heartrate": povprecni_utrip,
        "avg_speed": povprecna_hitrost,
    }

    return vrstica

if __name__ == "__main__":
    datoteka = Path("Data2/Sport2/Athlete1/1.gpx")
    rezultat = obdelaj_gpx(datoteka)
    print(rezultat)

