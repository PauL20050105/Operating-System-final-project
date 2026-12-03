import matplotlib.pyplot as plt

# Group 14 reported values
labels = ["Read", "Write"]
shares = [35.50, 64.50]
colors = ["#55A9D8", "#1478BE"]

fig, ax = plt.subplots(figsize=(8, 7))
wedges, texts, autotexts = ax.pie(
    shares,
    labels=labels,
    colors=colors,
    startangle=90,
    autopct="%1.2f%%",
    pctdistance=0.68,
    textprops={"fontsize": 14},
    wedgeprops={"edgecolor": "white", "linewidth": 2},
)
for item in autotexts:
    item.set_color("white")
    item.set_weight("bold")
    item.set_fontsize(14)
ax.set_title("Read / Write Share of Total Requests", fontsize=19, weight="bold", pad=16)
ax.axis("equal")
fig.tight_layout()
fig.savefig("figure2_request_share.png", dpi=200, bbox_inches="tight")
plt.show()
