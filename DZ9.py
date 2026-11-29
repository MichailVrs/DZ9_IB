import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    folder = Path(__file__).resolve().parent
    with (folder / "events.json").open(encoding="utf-8") as source:
        data = json.load(source)

    # В JSON список событий хранится под ключом events.
    events = pd.DataFrame(data["events"])
    counts = events["signature"].value_counts()
    print(f"Всего событий: {len(events)}. Различных сигнатур: {len(counts)}.")
    print(counts.rename("Количество").to_string())

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(12, 5.6), layout="constrained")
    bars = ax.barh(counts.index, counts.values, color="#36738b")
    ax.invert_yaxis()  # Самая частая сигнатура будет сверху.
    ax.bar_label(bars, padding=4)
    ax.set_xlim(0, counts.max() * 1.12)
    ax.set_xlabel("Количество событий")
    ax.set_title("Распределение событий ИБ по сигнатурам", pad=15)
    ax.grid(axis="y", visible=False)
    sns.despine(ax=ax)
    fig.savefig(folder / "distribution.png", dpi=150)
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
