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


## Biological Interpretation and Cancer Relevance

The four selected genes — BRCA1, TP53, EGFR, and MYC — are important in cancer biology because they participate in different cellular processes, including DNA repair, cell-cycle regulation, growth-factor signalling, and gene expression.

### 1. BRCA1 – DNA Repair and Genome Stability

- **Full name:** BRCA1 DNA Repair Associated
- **Biological function:** BRCA1 plays an important role in repairing damaged DNA, particularly through homologous recombination.
- **Cancer relevance:** Harmful alterations that impair BRCA1 function can increase susceptibility to breast and ovarian cancers.
- **Project connection:** The reference mRNA sequence has a length of 7,088 bp and a GC content of 41.77%.

### 2. TP53 – Tumour Suppressor and Cell-Cycle Regulation

- **Full name:** Tumour Protein p53
- **Biological function:** TP53 encodes the p53 protein, which responds to cellular stress and DNA damage. It can regulate cell-cycle arrest, DNA repair, senescence, and apoptosis.
- **Cancer relevance:** Loss of normal p53 function can allow cells with damaged DNA to continue dividing. TP53 alterations are common in many cancer types.
- **Project connection:** The reference mRNA sequence has a length of 2,512 bp and a GC content of 53.38%.

### 3. EGFR – Growth-Factor Signalling

- **Full name:** Epidermal Growth Factor Receptor
- **Biological function:** EGFR encodes a cell-surface receptor involved in signalling pathways that regulate cell growth, survival, and proliferation.
- **Cancer relevance:** Certain EGFR mutations, amplification events, or abnormal activation can contribute to uncontrolled cell growth. EGFR is also an important therapeutic target in selected cancers.
- **Project connection:** The reference mRNA sequence has a length of 9,905 bp and a GC content of 47.78%.

### 4. MYC – Transcriptional Regulation and Cell Growth

- **Full name:** MYC Proto-Oncogene, bHLH Transcription Factor
- **Biological function:** MYC encodes a transcription factor that regulates genes involved in cell growth, metabolism, proliferation, and protein synthesis.
- **Cancer relevance:** MYC overexpression, amplification, or rearrangement can contribute to uncontrolled cellular proliferation in several cancers.
- **Project connection:** The reference mRNA sequence has a length of 3,721 bp and a GC content of 48.78%.

### Comparative Biological Analysis

| Gene | Main function | Cancer-related role | GC content |
|---|---|---|---:|
| BRCA1 | DNA repair | Tumour suppressor | 41.77% |
| TP53 | Cell-cycle regulation | Tumour suppressor | 53.38% |
| EGFR | Growth-factor signalling | Proto-oncogene | 47.78% |
| MYC | Transcriptional regulation | Proto-oncogene | 48.78% |

### Interpretation of Sequence and Protein Properties

The nucleotide analysis showed differences in transcript length and GC content among the four genes. TP53 had the highest GC content (53.38%), while BRCA1 had the lowest (41.77%).

The protein analysis also demonstrated differences in protein length and predicted molecular weight:

- BRCA1: 1,863 amino acids; approximately 207.72 kDa.
- TP53: 393 amino acids; approximately 43.65 kDa.
- EGFR: 1,210 amino acids; approximately 134.28 kDa.
- MYC: 454 amino acids; approximately 50.56 kDa.

These differences reflect the distinct sizes and biological characteristics of the encoded proteins.

**Important scientific note:** GC content, transcript length, protein length, molecular weight, and theoretical isoelectric point are basic sequence-derived properties. They do not independently establish whether a gene is oncogenic, tumour-suppressive, mutated, or clinically significant. Cancer relevance must be interpreted using established biological evidence and additional functional or clinical studies.

### Overall Biological Significance

This comparative analysis demonstrates how bioinformatics tools can be used to examine reference gene sequences and their encoded protein properties. Combining computational sequence analysis with biological knowledge helps connect molecular characteristics to important cancer-related pathways.

The project provides a foundation for further studies involving mutation analysis, gene expression profiling, protein structure analysis, and computational drug discovery.


## Scientific References

The biological functions and cancer relevance described in this project were reviewed using the following authoritative resources:

1. **NCBI Gene – BRCA1 (Gene ID: 672)**  
   https://www.ncbi.nlm.nih.gov/gene/672

2. **NCBI Gene – TP53 (Gene ID: 7157)**  
   https://www.ncbi.nlm.nih.gov/gene/7157

3. **NCBI Gene – EGFR (Gene ID: 1956)**  
   https://www.ncbi.nlm.nih.gov/gene/1956

4. **NCBI Gene – MYC (Gene ID: 4609)**  
   https://www.ncbi.nlm.nih.gov/gene/4609

5. **NCBI Nucleotide Database – RefSeq Records**  
   https://www.ncbi.nlm.nih.gov/nuccore/

### Data Sources and Reference Sequences

The nucleotide sequences used in this project were obtained from the NCBI RefSeq database in GenBank format.

- BRCA1: NM_007294.4
- TP53: NM_000546.6
- EGFR: NM_005228.5
- MYC: NM_002467.6

These are human reference mRNA transcript records. The biological interpretation is based on established gene functions and is not a clinical assessment.

