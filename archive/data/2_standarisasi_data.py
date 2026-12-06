import pandas as pd
from pathlib import Path 

# membaca hasil data 
df = pd.read_csv(Path("data_2") / "Sleep_health_and_lifestyle_dataset_bersih_1.csv")

# standarisasi data teks 
if 'Occupation' in df.columns:
    df['Occupation'] = df['Occupation'].astype(str).str.strip().str.title()
if 'Gender'in df.columns:
    df['Gender'] = df['Gender'].astype(str).str.strip().str.title()
print("Proses standarisasi teks (strip and title) selesai!")

# simpan hasil 
df.to_csv(Path("data_2") / "Sleep_helath_and_lifestyle_dataset_bersih_2.csv", index=False)