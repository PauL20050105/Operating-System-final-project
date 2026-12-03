import matplotlib.pyplot as plt

# Group 14 reported values
labels = ["Read", "Write"]
counts = [1_417_748, 2_575_568]
colors = ["#4C9BD6", "#E96B68"]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(labels, counts, color=colors, width=0.55)
ax.set_title("Read / Write Request Counts", fontsize=22, weight="bold", pad=14)
ax.set_ylabel("Number of requests", fontsize=15)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
ax.set_ylim(0, max(counts) * 1.12)
ax.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda value, _: f"{value / 1_000_000:.1f}M")
)
for bar, value in zip(bars, counts):
    ax.text(bar.get_x() + bar.get_width()/2, value + max(counts)*0.012,
            f"{value:,}", ha="center", va="bottom", fontsize=15, weight="bold")
fig.tight_layout()
fig.savefig("figure1_request_counts.png", dpi=200, bbox_inches="tight")
plt.show()
