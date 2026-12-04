import pandas as pd 

df = pd.read_csv("Sleep_health_and_lifestyle_dataset.csv", sep=",")
print(df.shape)
print(df.head())

print()

#cek kesehatan data
df.info()
print(df.isna().sum())

print()

#cek duplikasi data
print("Jumlah data duplikat:", df.duplicated().sum())
print("Duplikat Person ID:", df["Person ID"].duplicated().sum())

print()

#cek penulisan data
print(df["Gender"].value_counts())
print(df["Occupation"].value_counts())
print(df["BMI Category"].value_counts())
print(df["Sleep Disorder"].value_counts(dropna=False))

print()

#cek kolom dengan type float atau int
print(df[["Age", "Sleep Duration", "Quality of Sleep", "Physical Activity Level", "Stress Level", "Heart Rate", "Daily Steps"]].describe())

print()

#telusuri dan perbaiki missing value di kolom Sleep Disorder
print(df.loc[df["Sleep Disorder"].isna(), ["Person ID", "Sleep Disorder"]].head())
print()
#missing hanya ada di Sleep Disorder. Ternyata nilainya adalah teks "None" (tidak ada gangguan tidur). Karena "None" termasuk nilai missing bawaan pandas, maka pandas membacanya sebagai NaN. Jadi, nilainya dikembalikan menjadi teks "None".
df["Sleep Disorder"] = df["Sleep Disorder"].fillna("None")
print(df.isna().sum())
print(df["Sleep Disorder"].value_counts()) 

print()

#memperbaiki penulisan
teks = ["Gender", "Occupation", "BMI Category", "Blood Pressure", "Sleep Disorder"]
for col in teks:
    print(col, "whitespace:", (df[col] != df[col].str.strip()).sum())
    df[col] = df[col].str.strip()

#"Normal Weight" dan "Normal" artinya sama (disatukan)
df["BMI Category"] = df["BMI Category"].replace("Normal Weight", "Normal")
#"Sales Representative" dan "Salesperson" artinya sama, disatukan
df["Occupation"] = df["Occupation"].replace("Sales Representative", "Salesperson")
print(df["BMI Category"].value_counts())

print()

#pisahkan Blood Pressure menjadi dua kolom angka
df[["Systolic", "Diastolic"]] = df["Blood Pressure"].str.split("/", expand=True).astype(int)
df = df.drop(columns=["Blood Pressure"])

print()

#nilai yang tidak masuk akal
print("Quality of Sleep di luar 1-10:", ((df["Quality of Sleep"] < 1) | (df["Quality of Sleep"] > 10)).sum())
print("Stress Level di luar 1-10:", ((df["Stress Level"] < 1) | (df["Stress Level"] > 10)).sum())
print("Systolic <= Diastolic:", (df["Systolic"] <= df["Diastolic"]).sum())
#semua 0, tidak ada yang perlu dibuang

print()

#cek akhir dari data
print("Missing total:", df.isna().sum().sum())
print("Duplikat total:", df.duplicated().sum())
df.info()