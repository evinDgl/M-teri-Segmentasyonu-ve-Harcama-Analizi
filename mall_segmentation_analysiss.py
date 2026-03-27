import os

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_and_clean_data(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("(", "", regex=False)
        .str.replace(")", "", regex=False)
    )

    # Basic cleaning
    df = df.drop_duplicates()
    df = df.dropna()

    # Make column names easier to use
    rename_map = {
        "annual_income_k$": "annual_income_k",
        "spending_score_1-100": "spending_score",
    }
    df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

    return df


def add_derived_columns(df: pd.DataFrame) -> pd.DataFrame:
    # Age groups
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 24, 34, 44, 54, 100],
        labels=["18-24", "25-34", "35-44", "45-54", "55+"],
        include_lowest=True,
    )

    # Income buckets
    df["income_segment"] = pd.cut(
        df["annual_income_k"],
        bins=[0, 30, 60, 90, df["annual_income_k"].max() + 1],
        labels=["Low (<=30k)", "Mid (30-60k)", "Upper-mid (60-90k)", "High (90k+)"],
        include_lowest=True,
    )

    # Spending buckets (as proxy for value / sales intensity)
    df["spending_segment"] = pd.cut(
        df["spending_score"],
        bins=[0, 40, 70, 100],
        labels=["Low", "Medium", "High"],
        include_lowest=True,
    )

    return df


def ensure_output_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def plot_and_save(fig, filename: str, output_dir: str = "figures") -> None:
    ensure_output_dir(output_dir)
    out_path = os.path.join(output_dir, filename)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120, bbox_inches="tight")
    plt.close(fig)


def analyze_and_plot(df: pd.DataFrame) -> None:
    sns.set(style="whitegrid")

    # 1) "Satış trendi" yerine müşteri değer trendi:
    # Gelir segmentine göre ortalama harcama skoru
    income_spending = (
        df.groupby("income_segment")["spending_score"]
        .agg(["count", "mean"])
        .reset_index()
        .sort_values("mean", ascending=False)
    )

    print("Gelir segmentine göre harcama özeti:")
    print(income_spending)
    print()

    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(
        data=income_spending,
        x="income_segment",
        y="mean",
        hue="income_segment",
        legend=False,
        palette="viridis",
        ax=ax,
    )
    ax.set_title("Gelir Segmentine Göre Ortalama Harcama Skoru")
    ax.set_xlabel("Gelir Segmenti (Yıllık Gelir, k$)")
    ax.set_ylabel("Ortalama Harcama Skoru (1-100)")
    plot_and_save(fig, "income_segment_vs_spending_score.png")

    # 2) Yaş dağılımı ve yaşa göre harcama
    age_summary = (
        df.groupby("age_group")["spending_score"]
        .agg(["count", "mean"])
        .reset_index()
        .sort_values("mean", ascending=False)
    )

    print("Yaş grubuna göre harcama özeti:")
    print(age_summary)
    print()

    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(
        data=age_summary,
        x="age_group",
        y="mean",
        hue="age_group",
        legend=False,
        palette="magma",
        ax=ax,
    )
    ax.set_title("Yaş Grubuna Göre Ortalama Harcama Skoru")
    ax.set_xlabel("Yaş Grubu")
    ax.set_ylabel("Ortalama Harcama Skoru (1-100)")
    plot_and_save(fig, "age_group_vs_spending_score.png")

    # 3) Gelir & harcama ilişkisi (müşteri segmentasyonu için temel)
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.scatterplot(
        data=df,
        x="annual_income_k",
        y="spending_score",
        hue="gender",
        palette="Set1",
        alpha=0.8,
        ax=ax,
    )
    ax.set_title("Yıllık Gelir vs Harcama Skoru (Cinsiyete Göre)")
    ax.set_xlabel("Yıllık Gelir (k$)")
    ax.set_ylabel("Harcama Skoru (1-100)")
    plot_and_save(fig, "income_vs_spending_by_gender.png")

    # 4) Harcama segmentlerine göre müşteri dağılımı (kategori dağılımına benzer)
    spending_counts = (
        df["spending_segment"].value_counts().rename_axis("spending_segment").reset_index(name="count")
    )

    print("Harcama segmentlerine göre müşteri sayısı:")
    print(spending_counts)
    print()

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(
        data=spending_counts,
        x="spending_segment",
        y="count",
        palette="cubehelix",
        ax=ax,
    )
    ax.set_title("Harcama Segmentlerine Göre Müşteri Dağılımı")
    ax.set_xlabel("Harcama Segmenti")
    ax.set_ylabel("Müşteri Sayısı")
    plot_and_save(fig, "spending_segment_distribution.png")

    # 5) Yaş grubu & harcama segmenti ısı haritası (segmentasyon için faydalı)
    heat = (
        df.pivot_table(
            index="age_group",
            columns="spending_segment",
            values="customerid",
            aggfunc="count",
        )
        .fillna(0)
    )

    print("Yaş grubu x Harcama segmenti müşteri sayısı (ısı haritası için):")
    print(heat)
    print()

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(
        heat,
        annot=True,
        fmt=".0f",
        cmap="YlGnBu",
        ax=ax,
    )
    ax.set_title("Yaş Grubu x Harcama Segmenti Isı Haritası")
    ax.set_xlabel("Harcama Segmenti")
    ax.set_ylabel("Yaş Grubu")
    plot_and_save(fig, "age_group_vs_spending_segment_heatmap.png")


def main():
    csv_path = "Mall_Customers.csv"

    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Veri seti bulunamadı: {csv_path}")

    df = load_and_clean_data(csv_path)
    df = add_derived_columns(df)

    print("Veri kümesi ilk 5 satır:")
    print(df.head())
    print()

    analyze_and_plot(df)

    print("Analiz tamamlandı.")
    print("Oluşturulan grafikler 'figures' klasörü altında PNG olarak kaydedildi.")


if __name__ == "__main__":
    main()

