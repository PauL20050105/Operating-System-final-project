import matplotlib.pyplot as plt

# Group 14 reported median response times
labels = ["Read", "Write"]
median_latency_ms = [0.3798, 0.1214]
colors = ["#6A3DBB", "#269B83"]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(labels, median_latency_ms, color=colors, width=0.55)
ax.set_title("Median Response Time by Operation", fontsize=22, weight="bold", pad=14)
ax.set_ylabel("Median response time (ms)", fontsize=15)
ax.set_ylim(0, 0.46)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
for bar, value in zip(bars, median_latency_ms):
    ax.text(bar.get_x() + bar.get_width()/2, value + 0.008,
            f"{value:.4f} ms", ha="center", va="bottom", fontsize=14, weight="bold")
fig.tight_layout()
fig.savefig("figure4_median_response_time.png", dpi=200, bbox_inches="tight")
plt.show()
