import pandas as pd
from pathlib import Path

data_dir = Path("Data")

buildings = ["Applied_physics_", "Arch_", "Aula_", "Bouwcampus_",
             "campus_total_", "DREAM_hall_", "Echo_", "EEMCS_",
             "Green_village_", "Hortus_", "International_child_centre_",
             "IO_", "Library_", "Pulse_", "Robovalley_", "TPM_", "3mE_", "Education_building_35_", "EEMCS(2)_",
             "X_", "WKC_", "Wind_tunnel_", "Reactor_", "Applied_sciences_", "Logistics_environment_",
             "Aerospace_laboratory_", "Aerospace_engineering_", "SIMONA_", "Aerodynamics_laboratory_",
             "Fellowship_", "Industrial_catalysis_lab_"]

kolommen = {
    "elec": "Elektra Totaal - Energy Monitor (kWh)",
    "gas": "Aardgas Totaal - Energy Monitor (m³)",
    "heat": "Warmte Totaal - Energy Monitor (MWh)",
    "water": "Water Totaal - Energy Monitor (m³)",
}

for b in buildings:
    dfs = []

    for t, kolom in kolommen.items():
        path = data_dir / f"{b}{t}.csv"
        if not path.exists():
            continue

        df = pd.read_csv(path, encoding="cp1252")

        if kolom not in df.columns:
            print(f"{path.name}: '{kolom}' ontbreekt. Wel aanwezig: {list(df.columns)}")
            continue

        dfs.append(df.set_index("Moment")[kolom])

    if not dfs:
        print(b, "geen data")
        continue

    result = pd.concat(dfs, axis=1)
    result.to_csv(data_dir / f"{b}data.csv", encoding="utf-8-sig")
    print(b, "done")