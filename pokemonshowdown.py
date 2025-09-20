import pandas as pd

file_path = "gen9ou-1825.txt"

rows = []
with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line.startswith("|") and not line.startswith("+"):
            parts = [p.strip() for p in line.split("|") if p.strip()]
            rows.append(parts)

columns = rows[0]   # header row
data = rows[1:]     # data rows
df = pd.DataFrame(data, columns=columns)


df.columns = ["Rank", "Pokemon", "Usage", "Raw", "Raw %", "Real", "Real %"]

df["Usage"]  = df["Usage"].astype(str).str.replace("%", "", regex=False).astype(float)
df["Raw %"]  = df["Raw %"].astype(str).str.replace("%", "", regex=False).astype(float)
df["Real %"] = df["Real %"].astype(str).str.replace("%", "", regex=False).astype(float)

df["Raw"]  = df["Raw"].astype(int)
df["Real"] = df["Real"].astype(int)


print("\nTop 10 Pokémon by Usage (Gen 9 OU 1825):")
top10 = df.sort_values(by="Real", ascending=False).head(10)
print(top10)
