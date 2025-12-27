import pandas as pd

input_csv = "input.csv"
output_excel = "cleaned_report.xlsx"

df = pd.read_csv(input_csv)

df = df.dropna()
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
df = df.drop_duplicates()

df.to_excel(output_excel, index=False)

print("Cleaned Excel report generated successfully.")
