# import library yang dibutuhkan 
import pandas as pds 
from pathlib import Path 

# membaca data mentah 
df = pds.read_csv(Path("data_2") / "Sleep_health_and_lifestyle_dataset.csv")

# cek duplikat data 
jumlah_duplikat_data = df.duplicated().sum()
print(f"jumlah data duplikat = {jumlah_duplikat_data}")
print()

# menghapus duplikat data 
df = df.drop_duplicates()

# validasi duplikat data 
jumlah_duplikat_data = df.duplicated().sum()
print(f"jumlah data duplikat setelah dilakukan drop_duplicated = {jumlah_duplikat_data}")
print()

# simpan hasil 
df.to_csv(Path("data_2") / "Sleep_health_and_lifestyle_dataset_bersih_1.csv", index=False)