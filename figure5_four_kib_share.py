import matplotlib.pyplot as plt

# Group 14 reported value
labels = ["Exactly 4 KiB", "Other sizes"]
shares = [51.86, 48.14]
colors = ["#F28C28", "#4C9BD6"]

fig, ax = plt.subplots(figsize=(9, 6))
bars = ax.bar(labels, shares, color=colors, width=0.58)
ax.set_title("Share of Requests with a 4 KiB Size", fontsize=21, weight="bold", pad=14)
ax.set_ylabel("Share of all requests (%)", fontsize=15)
ax.set_ylim(0, 65)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
for bar, value in zip(bars, shares):
    ax.text(bar.get_x() + bar.get_width()/2, value + 1,
            f"{value:.2f}%", ha="center", va="bottom", fontsize=15, weight="bold")
fig.tight_layout()
fig.savefig("figure5_four_kib_share.png", dpi=200, bbox_inches="tight")
plt.show()
