import pandas as pd
df = pd.read_excel("employee_dataset.xlsx")
print("Original Data:")
print(df.head())
df = df.drop_duplicates()
if "salary" in df.columns:
   df["salary"] = df["salary"].fillna(df["salary"].mean())
str_cols = df.select_dtypes(include="object").columns
df[str_cols] = df[str_cols].apply(lambda col: col.str.strip())
df = df.dropna(how="all")
print("\nCleaned Data:")
print(df.head())
df.to_hdf("cleaned_data.h5", key="employees", mode="w")
print("\nCleaned data saved to cleaned_data.h5")
df = pd.read_hdf("cleaned_data.h5")
print(df)
