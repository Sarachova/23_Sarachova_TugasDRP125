# membaca data bersih
import pandas as pd
from pathlib import Path 

print("1. Persiapan Data")
# membaca data bersih
df = pd.read_csv(Path("data_2") / "Sleep_helath_and_lifestyle_dataset_bersih_2.csv")
# membuat folder hasil analisis
folder_output = Path("hasil_analisis")
folder_output.mkdir(parents=True, exist_ok=True)
print(f"Data berhasil dimuat: Total baris: {df.shape[0]}, Total kolom: {df.shape[1]}")

print("2. Pemetaan Kolom")
kolom_identitas = ['Person ID']
kolom_kategori = ['Gender', 'Occupation', 'BMI Category', 'Sleep Disorder']
kolom_numerik = ['Age', 'Sleep Duration', 'Quality of Sleep', 'Physical Activity Level', 'Stress Level', 'Heart Rate', 'Daily Steps', 'Systolic', 'Diastolic']

print("3. Kolom Turunan")
dummy_dates = pd.date_range(start="2025-01-01", periods = len(df), freq = "h")
df['kolom_tanggal'] = dummy_dates 
# membuat komlom turnan dari tanggal 
df['tahun'] = pd.to_datetime(df['kolom_tanggal']).dt.year
df['bulan'] = pd.to_datetime(df['kolom_tanggal']).dt.to_period("M").astype(str)
df['hari'] = pd.to_datetime(df['kolom_tanggal']).dt.day_name()

print("4. Perhitungan KPI")
total_durasi_tidur = df["Sleep Duration"].sum()
total_langkah = df["Daily Steps"].sum()
jumlah_responden = df["Person ID"].nunique()
rata_kualitas_tidur = df["Quality of Sleep"].mean()
rata_tingkat_stres = df["Stress Level"].mean()
# menyimpan ringkasan 
df_kpi = pd.DataFrame({'KPI': ['Total Durasi Tidur', 'Total Langkah', 'Jumlah Responden', 'Rata-rata Kualitas Tidur', 'Rata-rata Tingkat Stres'],
                       'Nilai': [total_durasi_tidur, total_langkah, jumlah_responden, rata_kualitas_tidur, rata_tingkat_stres]})
df_kpi.to_csv(folder_output / "1_kpi_summary.csv", index=False)

print("5. Pengelompokkan")
group_occupation = df.groupby("Occupation").agg({
    'Person ID': 'count',
    'Sleep Duration': 'mean',
    'Quality of Sleep': 'mean',
    'Stress Level': 'mean'}).reset_index()
group_occupation = group_occupation.rename(columns={'Person ID': 'Total_Responden', 'Sleep Duration': 'Rata_Durasi_Tidur', 'Quality of Sleep': 'Rata_Kualitas_Tidur', 'Stress Level': 'Rata_Stres'})
group_occupation.to_csv(folder_output / "2_pengelompokkan_occupation.csv", index=False)

print("6. Analisis Tren dan Peringkat")
tren_bulan = df.groupby("bulan").agg(
    Total_responden=('Person ID', 'count'), 
    Rata_Kualitas_Tidur=('Sleep Duration', 'mean')).reset_index()
tren_bulan.to_csv(folder_output / "3_tren_bulanan.csv", index=False)

rangking_tidur = df.groupby('Occupation')['Quality of Sleep'].mean().reset_index()
rangking_tidur = rangking_tidur.rename(columns={'Quality of Sleep': 'Rata_Kualitas_Tidur'})
rangking_tidur = rangking_tidur.sort_values(by='Rata_Kualitas_Tidur', ascending=False)
rangking_tidur.to_csv(folder_output / "4_rangking_Kualitas_Tidur.csv", index=False)

print("\nAnalisis selesai")
print(f"Semua file hasil analisis(.csv) telah tersimpan di dalam folder: '{folder_output.resolve()}'")