import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import re

st.set_page_config(page_title="Графики рейтинга", layout="wide")

st.title("📈 Графики рейтинга по нескольким файлам")

st.write("Загрузите несколько .txt файлов с очками, и программа построит графики.")

uploaded_files = st.file_uploader(
    "Выберите файлы",
    type=["txt"],
    accept_multiple_files=True
)


def parse_numbers_from_text(text: str):
    clean = re.sub(r"[,\t;]", " ", text.replace("\r", ""))
    tokens = re.split(r"\s+", clean.strip())
    nums = []
    for t in tokens:
        if not t:
            continue
        nums.append(float(t))
    return nums


if uploaded_files:

    # ЛЕВАЯ ЧАСТЬ — график
    col_plot, col_checks = st.columns([4, 1])

    series_data = {}

    for f in uploaded_files:
        name = f.name
        raw = f.read().decode("utf-8")
        nums = parse_numbers_from_text(raw)
        series_data[name] = np.array(nums, dtype=float)

    # ЧЕКБОКСЫ
    col_checks.subheader("Графики")

    visible = {}
    for name in series_data.keys():
        visible[name] = col_checks.checkbox(name, value=True)

    # РИСУЕМ ГРАФИК
    fig, ax = plt.subplots(figsize=(13, 6))
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.set_xlabel("Игра")
    ax.set_ylabel("Очки")

    colors = [
        "tab:blue", "tab:orange", "tab:green", "tab:red",
        "tab:purple", "tab:brown", "tab:pink", "tab:gray",
        "tab:olive", "tab:cyan"
    ]

    legend_items = []

    for idx, (name, y) in enumerate(series_data.items()):
        if not visible[name]:
            continue

        x = np.arange(1, len(y) + 1)
        color = colors[idx % len(colors)]

        # Линия графика
        ax.plot(x, y, marker="o", linewidth=1.5, color=color)

        # Максимум
        i_max = int(np.argmax(y))
        y_max = y[i_max]
        ax.annotate(
            f"max {y_max:g}",
            xy=(i_max + 1, y_max),
            xytext=(i_max + 2, y_max + 5),
            arrowprops=dict(arrowstyle="->", color=color),
            fontsize=9,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.7)
        )

        # Для легенды
        legend_items.append(f"{name} (тек: {y[-1]:g})")

    if legend_items:
        ax.legend(legend_items, fontsize=9)

    col_plot.pyplot(fig)

else:
    st.info("Загрузите хотя бы один файл, чтобы увидеть графики.")
