from pathlib import Path
import matplotlib.pyplot as plt
from load_data import load_games
from analysis import sum_by_field


def plot_sales_by_genre(games, output_path="charts/sales_by_genre_bar.png"):
    """Строит столбчатый график мировых продаж по жанрам."""
    totals = sum_by_field(games, "genre")
    sorted_items = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    genres = [item[0] for item in sorted_items]
    sales = [item[1] for item in sorted_items]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(genres, sales, color="steelblue")
    ax.set_title("Мировые продажи по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Мировые продажи, млн копий")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_sales_by_year(games, output_path="charts/sales_by_year_plot.png"):
    """Строит линейный график мировых продаж по годам."""
    totals = sum_by_field(games, "year")
    years = sorted(totals.keys())
    sales = [totals[year] for year in years]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(years, sales, marker="o", linewidth=2, color="teal")
    ax.set_title("Динамика мировых продаж по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Мировые продажи, млн копий")
    ax.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_global_sales_hist(games, output_path="charts/global_sales_hist.png"):
    """Строит гистограмму распределения мировых продаж."""
    sales = [game["global_sales"] for game in games]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(sales, bins=40, color="darkorange", edgecolor="black", alpha=0.85)
    ax.set_title("Распределение мировых продаж игр")
    ax.set_xlabel("Мировые продажи, млн копий")
    ax.set_ylabel("Количество игр")
    plt.tight_layout()

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_na_vs_global_scatter(games, output_path="charts/na_vs_global_scatter.png"):
    """Строит scatter-график связи продаж в Северной Америке и мировых продаж."""
    na_sales = [game["na_sales"] for game in games]
    global_sales = [game["global_sales"] for game in games]

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(na_sales, global_sales, alpha=0.4, s=15, color="crimson")
    ax.set_title("Связь продаж в Северной Америке и мировых продаж")
    ax.set_xlabel("Продажи в Северной Америке (NA_Sales), млн копий")
    ax.set_ylabel("Мировые продажи (Global_Sales), млн копий")
    ax.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    games = load_games("data/source.csv")
    plot_sales_by_genre(games)
    plot_sales_by_year(games)
    plot_global_sales_hist(games)
    plot_na_vs_global_scatter(games)
    print("4 графика сохранены в папку charts")


if __name__ == "__main__":
    main()
