import csv


def load_games(filepath="data/source.csv"):
    """Читает CSV с продажами видеоигр и возвращает список словарей."""
    games = []
    with open(filepath, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            year_raw = row["Year"].strip()
            year = int(year_raw) if year_raw.isdigit() else None

            game = {
                "rank": int(row["Rank"]),
                "name": row["Name"].strip(),
                "platform": row["Platform"].strip(),
                "year": year,
                "genre": row["Genre"].strip(),
                "publisher": row["Publisher"].strip(),
                "na_sales": float(row["NA_Sales"]),
                "eu_sales": float(row["EU_Sales"]),
                "jp_sales": float(row["JP_Sales"]),
                "other_sales": float(row["Other_Sales"]),
                "global_sales": float(row["Global_Sales"]),
            }
            games.append(game)
    return games


