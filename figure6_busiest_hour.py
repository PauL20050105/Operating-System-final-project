import matplotlib.pyplot as plt

# Group 14 reported busiest-hour counts (UTC)
labels = ["Read", "Write"]
counts = [208_372, 107_716]
colors = ["#4C9BD6", "#E96B68"]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(labels, counts, color=colors, width=0.55)
ax.set_title("Read / Write Requests During the Busiest Hour", fontsize=20, weight="bold", pad=14)
ax.set_ylabel("Number of requests", fontsize=15)
ax.text(0.5, 0.94, "2007-02-26 15:00 UTC  |  Total: 316,088 requests",
        transform=ax.transAxes, ha="center", va="top", fontsize=12)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
ax.set_ylim(0, 250_000)
for bar, value in zip(bars, counts):
    ax.text(bar.get_x() + bar.get_width()/2, value + 4_000,
            f"{value:,}", ha="center", va="bottom", fontsize=15, weight="bold")
fig.tight_layout()
fig.savefig("figure6_busiest_hour.png", dpi=200, bbox_inches="tight")
plt.show()
