from pathlib import Path
import numpy as np
from load_data import load_games


def total_and_mean_global_sales(games):
    """Считает суммарные и средние мировые продажи по всем записям."""
    total = sum(game["global_sales"] for game in games)
    mean = total / len(games) if games else 0.0
    return total, mean


def sum_by_field(games, field):
    """Суммирует global_sales по указанному категориальному или порядковому полю."""
    totals = {}
    for game in games:
        key = game[field]
        if key is None or key == "":
            continue
        totals[key] = totals.get(key, 0.0) + game["global_sales"]
    return totals


def top_category(totals):
    """Возвращает пару (ключ, значение) с наибольшим значением."""
    return max(totals.items(), key=lambda item: item[1])


def compare_two_groups(games, field, group_a, group_b):
    """Сравнивает суммарные мировые продажи двух групп по заданному полю."""
    totals = sum_by_field(games, field)
    sales_a = totals.get(group_a, 0.0)
    sales_b = totals.get(group_b, 0.0)
    return sales_a, sales_b


def mean_jp_share(games):
    """Считает среднюю долю продаж в Японии (JP_Sales / Global_Sales) для игр с Global_Sales > 0."""
    shares = [
        game["jp_sales"] / game["global_sales"]
        for game in games
        if game["global_sales"] > 0
    ]
    return sum(shares) / len(shares) if shares else 0.0


def run_numpy_analysis(games):
    """Выполняет расчёты с массивами NumPy по столбцам продаж."""
    values = np.array([game["global_sales"] for game in games], dtype=float)
    above_average = values[values > values.mean()]
    table = np.array(
        [[game["na_sales"], game["global_sales"]] for game in games],
        dtype=float,
    )

    numpy_lines = [
        "",
        "--- NumPy ---",
        f"values.shape: {values.shape}",
        f"values.mean(): {values.mean():.4f}, values.max(): {values.max():.2f}",
        f"Количество значений выше среднего: {len(above_average)}",
        f"table.shape: {table.shape}",
        "table[:3, :2]:",
        str(table[:3, :2]),
    ]
    return "\n".join(numpy_lines)


def format_report(games):
    """Формирует итоговый текст отчёта по всем пунктам задания."""
    row_count = len(games)
    total_sales, mean_sales = total_and_mean_global_sales(games)

    by_genre = sum_by_field(games, "genre")
    best_genre, best_genre_sales = top_category(by_genre)

    by_platform = sum_by_field(games, "platform")
    best_platform, best_platform_sales = top_category(by_platform)

    by_year = sum_by_field(games, "year")
    sorted_years = sorted(by_year.keys())
    year_lines = [f"  {year}: {by_year[year]:.2f} млн" for year in sorted_years]

    action_sales, sports_sales = compare_two_groups(games, "genre", "Action", "Sports")
    jp_share_avg = mean_jp_share(games)
    numpy_block = run_numpy_analysis(games)

    lines = [
        f"Строк в файле: {row_count}",
        f"Суммарные мировые продажи: {total_sales:.2f} млн копий",
        f"Средние мировые продажи на игру: {mean_sales:.4f} млн копий",
        f"Самый прибыльный жанр: {best_genre} ({best_genre_sales:.2f} млн копий)",
        f"Самая прибыльная платформа: {best_platform} ({best_platform_sales:.2f} млн копий)",
        "Мировые продажи по годам (без строк с пустым годом):",
        *year_lines,
        f"Сравнение жанров Action и Sports: Action = {action_sales:.2f} млн, Sports = {sports_sales:.2f} млн",
        f"Средняя доля Японии в мировых продажах (JP_Sales / Global_Sales): {jp_share_avg:.4f} ({jp_share_avg * 100:.2f}%)",
        numpy_block,
    ]
    return "\n".join(lines)


def save_answers(text, output_path="results/answers.txt"):
    """Сохраняет текст результатов в файл results/answers.txt."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main():
    games = load_games("data/source.csv")
    report = format_report(games)
    print(report)
    save_answers(report, "results/answers.txt")


if __name__ == "__main__":
    main()
