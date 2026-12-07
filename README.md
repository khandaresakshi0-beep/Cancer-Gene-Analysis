# Cancer Gene Analysis Using Python and Bioinformatics

## Project Overview

This project is a Python-based bioinformatics pipeline for comparative analysis of four human cancer-associated genes: **BRCA1, TP53, EGFR, and MYC**.

It analyzes their reference mRNA sequences and annotated protein-coding regions to calculate nucleotide composition, GC percentage, protein length, molecular weight, and theoretical isoelectric point (pI).

The pipeline generates CSV reports and scientific comparison graphs to support biological data interpretation.

## Objectives

- Retrieve and analyze reference mRNA sequences.
- Calculate A, T, G, and C nucleotide composition.
- Determine GC percentage for each gene.
- Extract annotated coding sequences (CDS) and protein translations.
- Calculate protein length, molecular weight, and theoretical pI.
- Generate comparative graphs and structured CSV reports.

## Genes Analyzed

| Gene | RefSeq mRNA Accession | Sequence Length |
|---|---|---:|
| BRCA1 | NM_007294.4 | 7,088 bp |
| TP53 | NM_000546.6 | 2,512 bp |
| EGFR | NM_005228.5 | 9,905 bp |
| MYC | NM_002467.6 | 3,721 bp |

## Tools and Technologies

- Python
- Biopython
- Matplotlib
- CSV
- NCBI RefSeq / GenBank
- Visual Studio Code

## Analysis Performed

### 1. Nucleotide Sequence Analysis
- A, T, G, and C nucleotide counts
- Total reference mRNA sequence length
- GC percentage calculation

### 2. Protein Characterization
- CDS length
- Protein sequence length
- Molecular weight
- Theoretical isoelectric point (pI)

### 3. Data Visualization
Three comparative bar graphs are generated:

- `gc_comparison.png`
- `protein_length_comparison.png`
- `protein_weight_comparison.png`

## Project Results

### Nucleotide Analysis

| Gene | GC Percentage |
|---|---:|
| BRCA1 | 41.77% |
| TP53 | 53.38% |
| EGFR | 47.78% |
| MYC | 48.78% |

### Protein Analysis

| Gene | Protein Length (aa) | Molecular Weight (Da) | Theoretical pI |
|---|---:|---:|---:|
| BRCA1 | 1,863 | 207,718.53 | 5.29 |
| TP53 | 393 | 43,652.71 | 6.33 |
| EGFR | 1,210 | 134,276.04 | 6.26 |
| MYC | 454 | 50,564.48 | 5.28 |

## Project Structure

```text
Cancer_Gene_Analysis/
│
├── data/
│   ├── BRCA1.gb
│   ├── TP53.gb
│   ├── EGFR.gb
│   └── MYC.gb
│
├── results/
│   ├── nucleotide_analysis.csv
│   ├── protein_analysis.csv
│   ├── gc_comparison.png
│   ├── protein_length_comparison.png
│   └── protein_weight_comparison.png
│
├── scripts/
│   └── main.py
│
├── README.md
└── requirements.txt
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python scripts/main.py
```

The generated CSV files and graphs will be saved in the `results` directory.

## Data Source

Sequence records were obtained from the **NCBI RefSeq database** in GenBank format.

The analysis uses the specified reference mRNA transcript versions listed above.

NCBI: https://www.ncbi.nlm.nih.gov/refseq/

## Limitations

- This project analyzes reference transcript sequences, not patient-specific samples.
- The selected transcript variant can influence sequence and protein characteristics.
- Theoretical protein properties are computational estimates, not experimental measurements.
- The analysis does not identify cancer-causing mutations or provide clinical diagnoses.

## Conclusion

This project demonstrates the application of Python and Biopython in sequence analysis, protein characterization, biological data processing, and scientific visualization.

It provides a reproducible starting point for computational analysis of cancer-associated gene reference sequences.

---

**Developed as an academic bioinformatics project.**

