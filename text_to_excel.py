import pandas as pd

rows = []

with open("output.txt") as f:
    for line in f:
        if line.strip():
            rows.append(line.split())

df = pd.DataFrame(rows)
df.to_excel("financial_statement.xlsx", index=False)

print("Excel file created")
