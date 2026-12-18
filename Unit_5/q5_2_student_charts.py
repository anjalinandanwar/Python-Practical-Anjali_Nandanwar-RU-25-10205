"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 5
Question Number: 5.2
"""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).parent


def assign_grade(pct: float) -> str:
    if pct >= 85:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 55:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def main() -> None:
    rng = np.random.default_rng(42)
    subjects = ["Math", "Physics", "Chemistry", "Python", "English"]
    scores = rng.integers(38, 100, size=(24, len(subjects)))

    df = pd.DataFrame(scores, columns=subjects)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(assign_grade)

    # 1. Bar Chart: Average marks per subject
    subj_means = df[subjects].mean()
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(subjects, subj_means.values, color=["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f"])
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average Marks")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.1f}", ha="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "subject_averages_bar.png", dpi=300)
    plt.close(fig)

    # 2. Pie Chart: Grade distribution with exploded top slice
    grade_counts = df["Grade"].value_counts()
    explode = [0.1 if i == 0 else 0.0 for i in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        explode=explode,
        startangle=140,
    )
    ax.set_title("Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="upper right")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # 3. Histogram: Overall percentage distribution
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, color="#4e79a7", edgecolor="black", alpha=0.85, label="Students")
    ax.set_title("Overall Percentage Distribution")
    ax.set_xlabel("Percentage (%)")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("Saved 3 charts in", BASE_DIR)


if __name__ == "__main__":
    main()