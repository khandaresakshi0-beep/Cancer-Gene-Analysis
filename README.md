# Comparative Bioinformatics Analysis of Cancer-Associated Genes Using Python

## Project Overview

This project is a Python-based bioinformatics study for the comparative analysis of four human cancer-associated genes: **BRCA1, TP53, EGFR, and MYC**.

The project uses reference mRNA sequences and annotated protein-coding regions obtained from the NCBI RefSeq database. It combines sequence analysis, protein characterization, biological interpretation, literature-based gene classification, and scientific visualization.

Python and Biopython are used to calculate nucleotide composition, GC percentage, protein length, molecular weight, and theoretical isoelectric point (pI). Additional scripts generate gene-function comparisons and literature-based classification summaries.

The project demonstrates how computational tools can connect molecular sequence characteristics with established biological knowledge of cancer-associated genes.

## Project Objectives

- Analyze reference mRNA sequences of four cancer-associated genes.
- Calculate nucleotide composition and GC percentage.
- Extract annotated coding sequences and protein translations.
- Calculate protein length, molecular weight, and theoretical pI.
- Compare the biological functions of selected genes.
- Classify the genes as tumour suppressors or proto-oncogenes using established biological literature.
- Generate comparative graphs and CSV reports.
- Organize the analysis into reproducible Python scripts.

## Genes Selected for Analysis

| Gene | RefSeq mRNA Accession | Transcript Length |
|---|---|---:|
| BRCA1 | NM_007294.4 | 7,088 bp |
| TP53 | NM_000546.6 | 2,512 bp |
| EGFR | NM_005228.5 | 9,905 bp |
| MYC | NM_002467.6 | 3,721 bp |

## Tools and Technologies

- **Programming:** Python
- **Bioinformatics:** Biopython
- **Data visualization:** Matplotlib
- **Data handling:** Python CSV module
- **Sequence database:** NCBI RefSeq / GenBank
- **Development environment:** Visual Studio Code
- **Version control:** Git and GitHub

## Project Workflow

The project follows three main computational analysis stages.

```mermaid
flowchart TD
    A[NCBI RefSeq Reference Sequences] --> B[GenBank Files]
    B --> C[Python and Biopython Analysis]
    C --> D[Nucleotide Composition and GC Percentage]
    C --> E[CDS Extraction and Protein Characterization]
    D --> F[CSV Reports and Graphs]
    E --> F
    G[Literature-Based Gene Information] --> H[Gene Classification and Biological Comparison]
    H --> I[Classification Graph and Summary CSV]
    F --> J[Comparative Biological Interpretation]
    I --> J
```

## Methodology

### 1. Reference Sequence Collection

Reference mRNA records for BRCA1, TP53, EGFR, and MYC were obtained from NCBI RefSeq in GenBank format.

Each GenBank record contains nucleotide sequence information and annotated features, including coding sequences (CDS) and protein translations where available.

### 2. Nucleotide Sequence Analysis

The following parameters were calculated:

- Total mRNA sequence length.
- Adenine (A) count.
- Thymine (T) count.
- Guanine (G) count.
- Cytosine (C) count.
- GC percentage.

GC percentage was calculated using:

**GC% = [(G + C) / (A + T + G + C)] × 100**

### 3. Protein Characterization

Annotated CDS protein translations were analyzed to determine:

- Protein sequence length in amino acids.
- Theoretical molecular weight in Daltons (Da).
- Theoretical isoelectric point (pI).

Biopython's protein analysis functionality was used for these calculations.

### 4. Gene Function Comparison

The biological functions of the selected genes were compared using established gene annotations and biological literature.

| Gene | Main Biological Function | Broad Classification |
|---|---|---|
| BRCA1 | DNA repair and genome stability | Tumour suppressor |
| TP53 | Cell-cycle regulation and apoptosis | Tumour suppressor |
| EGFR | Growth-factor receptor signalling | Proto-oncogene |
| MYC | Transcriptional regulation | Proto-oncogene |

### 5. Literature-Based Comparison

A structured CSV dataset was created to organize information about:

- Gene identifiers.
- Gene classification.
- Normal biological functions.
- Major biological pathways.
- Cancer relevance.
- Potential therapeutic relevance.
- Scientific reference links.

A Python script reads this dataset, summarizes the selected genes, and generates a classification graph and comparison table.

## Project Results

### 1. Nucleotide Analysis

| Gene | Transcript Length | GC Percentage |
|---|---:|---:|
| BRCA1 | 7,088 bp | 41.77% |
| TP53 | 2,512 bp | 53.38% |
| EGFR | 9,905 bp | 47.78% |
| MYC | 3,721 bp | 48.78% |

**Observation:** TP53 showed the highest GC percentage (53.38%), whereas BRCA1 showed the lowest (41.77%) among the selected reference transcripts.

### 2. Protein Characterization

| Gene | Protein Length | Molecular Weight | Theoretical pI |
|---|---:|---:|---:|
| BRCA1 | 1,863 aa | 207,718.53 Da | 5.29 |
| TP53 | 393 aa | 43,652.71 Da | 6.33 |
| EGFR | 1,210 aa | 134,276.04 Da | 6.26 |
| MYC | 454 aa | 50,564.48 Da | 5.28 |

**Observation:** BRCA1 had the longest protein sequence and highest predicted molecular weight among the four proteins analyzed.

### 3. Generated Visualizations

The project generates the following five comparison graphs.

**GC Content Comparison**

![GC Content Comparison](results/gc_comparison.png)

**Protein Length Comparison**

![Protein Length Comparison](results/protein_length_comparison.png)

**Protein Molecular Weight Comparison**

![Protein Molecular Weight Comparison](results/protein_weight_comparison.png)

**Gene Function Comparison**

![Gene Function Comparison](results/gene_function_comparison.png)

**Cancer-Related Gene Classification**

![Cancer Gene Classification](results/cancer_gene_classification.png)

### 4. Literature-Based Gene Classification

The four selected genes were classified into two broad groups:

| Classification | Genes | Number |
|---|---|---:|
| Tumour Suppressor | BRCA1, TP53 | 2 |
| Proto-oncogene | EGFR, MYC | 2 |

This classification represents the four genes selected for this project, not the overall distribution of gene classes in cancer.

## Biological Interpretation and Cancer Relevance

### BRCA1 – DNA Repair and Genome Stability

- **Full name:** BRCA1 DNA Repair Associated.
- **Function:** Participates in DNA damage response and homologous recombination repair.
- **Cancer relevance:** Harmful alterations affecting BRCA1 function can increase susceptibility to breast, ovarian, and other cancers.
- **Therapeutic relevance:** PARP inhibitors are used in selected cancers with qualifying BRCA1/BRCA2 alterations.

### TP53 – Tumour Suppression and Cell-Cycle Regulation

- **Full name:** Tumour Protein p53.
- **Function:** Regulates cell-cycle arrest, apoptosis, senescence, and responses to DNA damage.
- **Cancer relevance:** Loss or alteration of normal TP53 function can contribute to cancer development.
- **Therapeutic relevance:** Restoration of p53 pathway activity is an area of therapeutic research.

### EGFR – Growth-Factor Signalling

- **Full name:** Epidermal Growth Factor Receptor.
- **Function:** Encodes a cell-surface receptor involved in pathways regulating cell growth, survival, and proliferation.
- **Cancer relevance:** Certain EGFR alterations can contribute to abnormal growth signalling in cancers, including selected lung cancers.
- **Therapeutic relevance:** EGFR-targeted therapies are used in selected cancers with appropriate molecular alterations.

### MYC – Transcriptional Regulation

- **Full name:** MYC Proto-Oncogene, bHLH Transcription Factor.
- **Function:** Regulates genes involved in cell growth, metabolism, proliferation, and protein synthesis.
- **Cancer relevance:** MYC amplification, overexpression, or rearrangement can contribute to uncontrolled cell proliferation in several cancers.
- **Therapeutic relevance:** MYC-directed therapeutic strategies remain an active area of research.

## Project Structure

```text
Cancer_Gene_Analysis/
│
├── data/
│   ├── BRCA1.gb
│   ├── TP53.gb
│   ├── EGFR.gb
│   ├── MYC.gb
│   └── cancer_gene_literature.csv
│
├── results/
│   ├── nucleotide_analysis.csv
│   ├── protein_analysis.csv
│   ├── cancer_gene_literature_summary.csv
│   ├── gc_comparison.png
│   ├── protein_length_comparison.png
│   ├── protein_weight_comparison.png
│   ├── gene_function_comparison.png
│   └── cancer_gene_classification.png
│
├── scripts/
│   ├── main.py
│   ├── gene_function_comparison.py
│   └── cancer_gene_literature_analysis.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/khandaresakshi0-beep/Cancer-Gene-Analysis.git
cd Cancer-Gene-Analysis
```

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the main sequence and protein analysis

```bash
python scripts/main.py
```

### 5. Generate the gene-function comparison graph

```bash
python scripts/gene_function_comparison.py
```

### 6. Run the literature-based analysis

```bash
python scripts/cancer_gene_literature_analysis.py
```

The generated CSV reports and graphs are saved in the `results` directory.

## Scientific References and Data Sources

The following NCBI resources were used to review gene functions and biological relevance:

1. [NCBI Gene – BRCA1 (Gene ID: 672)](https://www.ncbi.nlm.nih.gov/gene/672)
2. [NCBI Gene – TP53 (Gene ID: 7157)](https://www.ncbi.nlm.nih.gov/gene/7157)
3. [NCBI Gene – EGFR (Gene ID: 1956)](https://www.ncbi.nlm.nih.gov/gene/1956)
4. [NCBI Gene – MYC (Gene ID: 4609)](https://www.ncbi.nlm.nih.gov/gene/4609)
5. [NCBI Nucleotide Database](https://www.ncbi.nlm.nih.gov/nuccore/)
6. [NCBI RefSeq](https://www.ncbi.nlm.nih.gov/refseq/)

### Reference mRNA Records

- BRCA1: NM_007294.4
- TP53: NM_000546.6
- EGFR: NM_005228.5
- MYC: NM_002467.6

## Limitations

- This project analyzes reference mRNA sequences, not patient-specific genomic or transcriptomic samples.
- Results depend on the selected reference transcript variants and their annotations.
- Protein molecular weight and theoretical pI are computational predictions, not experimental measurements.
- The analysis does not identify cancer-causing mutations or establish the clinical significance of genetic variants.
- Gene classification and cancer relevance are based on established biological knowledge and the selected literature sources.
- The classification graph summarizes only the four genes included in this study.
- The project does not provide a clinical diagnosis or treatment recommendation.

## Conclusion

This project demonstrates the application of Python and bioinformatics tools to comparative analysis of cancer-associated reference genes.

By combining nucleotide composition analysis, protein characterization, biological interpretation, literature-based classification, and scientific visualization, the project illustrates how computational approaches can support the understanding of molecular features and cancer-related biological processes.

It also provides practical experience in biological data processing, reproducible scripting, scientific reporting, and GitHub-based project documentation.

---

**Developed as an academic project in MSc Bioinformatics.**
