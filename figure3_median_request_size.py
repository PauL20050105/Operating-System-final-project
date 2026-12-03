import matplotlib.pyplot as plt

# Group 14 reported median request sizes
labels = ["Read", "Write"]
median_size_kib = [4, 4]
colors = ["#4C9BD6", "#F28C28"]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(labels, median_size_kib, color=colors, width=0.55)
ax.set_title("Median Request Size by Operation", fontsize=22, weight="bold", pad=14)
ax.set_ylabel("Median request size (KiB)", fontsize=15)
ax.set_ylim(0, 5.2)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
for bar, value in zip(bars, median_size_kib):
    ax.text(bar.get_x() + bar.get_width()/2, value + 0.05,
            f"{value} KiB", ha="center", va="bottom", fontsize=15, weight="bold")
fig.tight_layout()
fig.savefig("figure3_median_request_size.png", dpi=200, bbox_inches="tight")
plt.show()
