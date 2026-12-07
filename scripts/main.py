
from Bio.GenBank.Scanner import GenBankScanner
from Bio.SeqUtils.ProtParam import ProteinAnalysis
from pathlib import Path
import csv
import matplotlib.pyplot as plt

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
RESULTS_DIR = PROJECT_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)

genes = ["BRCA1", "TP53", "EGFR", "MYC"]

nucleotide_results = []
protein_results = []

print("\nCANCER GENE SEQUENCE AND PROTEIN ANALYSIS")
print("=" * 55)

for gene in genes:

    file_path = DATA_DIR / f"{gene}.gb"

    with open(file_path, "r") as file:
        record = GenBankScanner().parse(file)

    # Nucleotide analysis
    sequence = str(record.seq).upper()

    a_count = sequence.count("A")
    t_count = sequence.count("T")
    g_count = sequence.count("G")
    c_count = sequence.count("C")

    total = a_count + t_count + g_count + c_count

    gc_percentage = (
        ((g_count + c_count) / total) * 100
        if total > 0 else 0
    )

    nucleotide_results.append({
        "Gene": gene,
        "Accession": record.id,
        "Description": record.description,
        "Sequence_Length_bp": len(sequence),
        "A_Count": a_count,
        "T_Count": t_count,
        "G_Count": g_count,
        "C_Count": c_count,
        "GC_Percentage": round(gc_percentage, 2)
    })

    # CDS extraction
    cds_features = [
        feature for feature in record.features
        if feature.type == "CDS"
    ]

    if not cds_features:
        print(f"Warning: No CDS found for {gene}")
        continue

    cds = cds_features[0]
    translation = cds.qualifiers.get("translation")

    if not translation:
        print(f"Warning: No protein translation for {gene}")
        continue

    protein_sequence = translation[0].replace(" ", "")
    protein_analysis = ProteinAnalysis(protein_sequence)

    cds_length = len(cds.location)
    protein_length = len(protein_sequence)
    molecular_weight = protein_analysis.molecular_weight()
    theoretical_pi = protein_analysis.isoelectric_point()

    protein_results.append({
        "Gene": gene,
        "CDS_Length_bp": cds_length,
        "Protein_Length_aa": protein_length,
        "Molecular_Weight_Da": round(molecular_weight, 2),
        "Theoretical_pI": round(theoretical_pi, 2)
    })

    print(f"\nGene: {gene}")
    print(f"Accession: {record.id}")
    print(f"Sequence length: {len(sequence)} bp")
    print(f"GC percentage: {gc_percentage:.2f}%")
    print(f"Protein length: {protein_length} amino acids")
    print(f"Molecular weight: {molecular_weight:.2f} Da")
    print(f"Theoretical pI: {theoretical_pi:.2f}")
    print("-" * 55)


# Export nucleotide results
nucleotide_file = RESULTS_DIR / "nucleotide_analysis.csv"

with open(nucleotide_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file, fieldnames=nucleotide_results[0].keys()
    )
    writer.writeheader()
    writer.writerows(nucleotide_results)


# Export protein results
protein_file = RESULTS_DIR / "protein_analysis.csv"

with open(protein_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file, fieldnames=protein_results[0].keys()
    )
    writer.writeheader()
    writer.writerows(protein_results)


# Prepare graph data
gene_names = [item["Gene"] for item in nucleotide_results]
gc_values = [item["GC_Percentage"] for item in nucleotide_results]

protein_names = [item["Gene"] for item in protein_results]
protein_lengths = [
    item["Protein_Length_aa"] for item in protein_results
]
molecular_weights = [
    item["Molecular_Weight_Da"] / 1000
    for item in protein_results
]


# Graph 1: GC percentage comparison
plt.figure(figsize=(8, 5))
plt.bar(gene_names, gc_values)
plt.title("GC Percentage Comparison")
plt.xlabel("Cancer-associated genes")
plt.ylabel("GC Percentage (%)")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "gc_comparison.png", dpi=300)
plt.close()


# Graph 2: Protein length comparison
plt.figure(figsize=(8, 5))
plt.bar(protein_names, protein_lengths)
plt.title("Protein Length Comparison")
plt.xlabel("Cancer-associated genes")
plt.ylabel("Protein Length (amino acids)")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "protein_length_comparison.png", dpi=300)
plt.close()


# Graph 3: Molecular weight comparison
plt.figure(figsize=(8, 5))
plt.bar(protein_names, molecular_weights)
plt.title("Protein Molecular Weight Comparison")
plt.xlabel("Cancer-associated genes")
plt.ylabel("Molecular Weight (kDa)")
plt.tight_layout()
plt.savefig(RESULTS_DIR / "protein_weight_comparison.png", dpi=300)
plt.close()


print("\n" + "=" * 55)
print("ANALYSIS AND GRAPH GENERATION COMPLETED!")
print("CSV files and three graphs saved in results folder.")
