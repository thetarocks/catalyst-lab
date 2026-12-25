"""
Phase-Space Plotter for Sybil Reversal Thresholds
Author: Anonymous Submission (IRIS National Fair 2025-26)
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA = [
    {
        "name": "Grants Milestone 1",
        "W": 4272.480385291574,
        "G": 4161.200925607613,
        "r": 0.9739543661646636,
        "k_star": 4
    },
    {
        "name": "ACryptoS LTIPP",
        "W": 4030.424074057862,
        "G": 6258.356652475464,
        "r": 1.5527786995809854,
        "k_star": 7
    },
    {
        "name": "Arbitrum Coalition",
        "W": 5192.475670203267,
        "G": 73500.89036660863,
        "r": 14.155269092234635,
        "k_star": 230
    },
    {
        "name": "Security Enhancement",
        "W": 3834.5311726363047,
        "G": 110845.93915836203,
        "r": 28.90729900681798,
        "k_star": 895
    }
]

def render_plot(output_filename="empirical_reversal_thresholds_k_boundary_phase_space.png"):
    df = pd.DataFrame(DATA)
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)

    max_W = df['W'].max() * 1.3
    max_G = df['G'].max() * 1.15
    W_vals = np.linspace(0, max_W, 300)

    k_levels = [2, 5, 10, 25, 50, 100, 500, 1000]
    colors = plt.cm.viridis(np.linspace(0.1, 0.9, len(k_levels)))

    for k, col in zip(k_levels, colors):
        slope = np.sqrt(k) - 1.0
        G_vals = slope * W_vals
        ax.plot(W_vals, G_vals, label=f'$k = {k}$ (slope = {slope:.2f})', color=col, linestyle='--', linewidth=1.2)

    for _, row in df.iterrows():
        ax.scatter(row['W'], row['G'], color='#D62728', s=100, zorder=5, edgecolors='black', linewidth=1)
        ax.annotate(
            f"{row['name']}\n($r$ = {row['r']:.2f}, $k^*$ = {int(row['k_star'])})",
            (row['W'], row['G']),
            textcoords="offset points",
            xytext=(15, 18) if row["name"] == "Grants Milestone 1" else (
                (-145, 30) if row["name"] == "ACryptoS LTIPP"
                else (10, -5)),
            arrowprops={"arrowstyle": "-", "color": "0.4"}
            if row["name"] in {
                "Grants Milestone 1", "ACryptoS LTIPP"
            } else None,
            fontsize=9,
            fontweight='bold'
        )

    ax.set_xlim(0, max_W)
    ax.set_ylim(0, max_G)
    ax.set_xlabel(r"Attacker Baseline Weight, $W=\sqrt{T_{\mathrm{attacker}}}$", fontsize=11)
    ax.set_ylabel(r"Absolute Sublinear Gap, $G = Q_{\mathrm{win}} - Q_{\mathrm{lose}}$", fontsize=11)
    ax.set_title("Empirical Reversal Thresholds in $k$-Boundary Phase Space", fontsize=13, pad=12)
    ax.legend(title="Reversal Threshold ($k$)", loc="upper left", frameon=True, fontsize=9)
    ax.grid(True, linestyle=':', alpha=0.6)

    plt.tight_layout()
    plt.savefig(output_filename)
    print(f"[✓] Saved figure to {output_filename}")

if __name__ == "__main__":
    render_plot()
