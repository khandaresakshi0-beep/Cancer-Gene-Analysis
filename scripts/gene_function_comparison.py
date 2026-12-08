
import matplotlib.pyplot as plt
from pathlib import Path

# Project results folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

# Biological information about the four cancer-related genes
genes = ["BRCA1", "TP53", "EGFR", "MYC"]

functions = [
    "DNA Repair",
    "Cell-Cycle Regulation",
    "Growth-Factor Signalling",
    "Transcription Regulation"
]

cancer_roles = [
    "Tumour Suppressor",
    "Tumour Suppressor",
    "Proto-oncogene",
    "Proto-oncogene"
]

# Create figure
fig, ax = plt.subplots(figsize=(12, 7))

colors = ["#4C78A8", "#59A14F", "#F28E2B", "#B07AA1"]

# Create one card-like row for each gene
for i, gene in enumerate(genes):
    y = len(genes) - i

    ax.barh(
        y,
        1,
        height=0.72,
        color=colors[i],
        alpha=0.9
    )

    ax.text(
        0.04,
        y,
        gene,
        color="white",
        fontsize=14,
        fontweight="bold",
        va="center"
    )

    ax.text(
        1.15,
        y + 0.12,
        functions[i],
        fontsize=12,
        fontweight="bold",
        va="center"
    )

    ax.text(
        1.15,
        y - 0.17,
        cancer_roles[i],
        fontsize=10,
        color="dimgray",
        va="center"
    )

# Formatting
ax.set_xlim(0, 5.5)
ax.set_ylim(0.4, 4.6)
ax.axis("off")

plt.title(
    "Comparative Biological Functions of Cancer-Related Genes",
    fontsize=16,
    fontweight="bold",
    pad=20
)

plt.figtext(
    0.5,
    0.04,
    "Source: NCBI Gene | Biological roles summarized from established gene functions",
    ha="center",
    fontsize=9,
    color="gray"
)

plt.tight_layout(rect=[0, 0.08, 1, 0.95])

# Save visualization
output_path = RESULTS_DIR / "gene_function_comparison.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("GENE FUNCTION COMPARISON COMPLETED!")
print(f"Graph saved at: {output_path}")

