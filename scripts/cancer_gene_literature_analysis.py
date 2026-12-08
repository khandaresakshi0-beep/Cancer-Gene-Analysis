import csv
import matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter

# Locate project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
RESULTS_DIR = PROJECT_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)

# Read literature dataset using Python's built-in CSV module
csv_file = DATA_DIR / "cancer_gene_literature.csv"

with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    genes_data = list(reader)

# Check that the dataset contains information
if not genes_data:
    raise ValueError("The literature CSV file is empty.")

print("\nCANCER GENE LITERATURE COMPARISON")
print("=" * 60)

for gene in genes_data:
    print(f"\nGene: {gene['Gene']}")
    print(f"Classification: {gene['Gene_Classification']}")
    print(f"Biological Function: {gene['Normal_Biological_Function']}")
    print(f"Cancer Relevance: {gene['Cancer_Relevance']}")

# Count genes by classification
classification_counts = Counter(
    gene["Gene_Classification"] for gene in genes_data
)

# Create classification graph
plt.figure(figsize=(9, 6))

labels = list(classification_counts.keys())
values = list(classification_counts.values())

plt.bar(labels, values)

plt.title(
    "Cancer-Related Gene Classification",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Gene Classification")
plt.ylabel("Number of Genes")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.25)

plt.tight_layout()

# Save graph
output_file = RESULTS_DIR / "cancer_gene_classification.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")
plt.show()
plt.close()

# Save comparison summary
table_file = RESULTS_DIR / "cancer_gene_literature_summary.csv"

with open(table_file, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=genes_data[0].keys())
    writer.writeheader()
    writer.writerows(genes_data)

print("\n" + "=" * 60)
print("LITERATURE ANALYSIS COMPLETED!")
print(f"Classification graph saved: {output_file}")
print(f"Comparison table saved: {table_file}")

