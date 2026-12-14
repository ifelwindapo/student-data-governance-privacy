# Mapping the Socio-Technical Campus: Student Data Governance and Privacy

## Purpose
A reproducible, exploratory analysis of publicly available Indiana University policies and guidance concerning student data, privacy, security, and third-party technology services.

## Scope and ethics
- Uses only public policy webpages listed in `data/sources.csv`.
- Does not access internal IU systems, student records, private accounts, or non-public vendor materials.
- Does not test security controls or infer actual data flows from policy text.
- The diagram is a conceptual model for research discussion, not a verified architecture diagram.
- Text-frequency counts are exploratory indicators, not evidence of compliance, enforcement, or actual institutional practice.

## Setup
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analyze_policies.py
```


## Outputs

The Python analysis generates the following outputs:

| File | Description |
|---|---|
| `document_inventory.csv` | Records retrieved documents, extraction status, and document metadata. |
| `term_frequencies.csv` | Displays the frequency of selected governance-related terms. |
| `category_frequencies.csv` | Summarizes keyword occurrences across governance categories. |
| `document_category_frequencies.csv` | Compares governance categories across individual policy documents. |
| `term_frequency.png` | Visualizes the most frequently occurring policy terms. |
| `category_frequency.png` | Visualizes keyword frequencies across governance categories. |

### Normalized Frequency Analysis

The project calculates keyword occurrences per 1,000 extracted words to support comparisons between documents of different lengths.

Normalized frequency is calculated as:

Occurrences per 1,000 words = (Keyword occurrences / Total document words) × 1,000

These measurements are exploratory and do not independently establish policy compliance or implementation effectiveness.


## Research question
How does Indiana University govern the collection, access, processing, sharing, and retention of student data across university-managed systems and third-party technology providers, and where do gaps in transparency or accountability emerge?


## Research Visualizations

This project includes visual representations of institutional policy terminology and student data governance relationships.

### 1. Policy Term Frequency

Displays the most frequently occurring governance-related terms across the analyzed IU policy documents.

![Policy Term Frequency](outputs/term_frequency.png)

### 2. Governance Category Frequency

Compares the frequency of keywords across six predefined data governance categories.

![Governance Category Frequency](outputs/category_frequency.png)

### 3. Policy Governance Heatmap

Compares normalized governance keyword frequencies across individual institutional policy documents.

![Policy Governance Heatmap](outputs/policy_governance_heatmap.png)

### 4. Conceptual Student Data Flow

Illustrates potential relationships between students, university systems, authorized users, third-party services, and governance controls.

![Conceptual Student Data Flow](outputs/conceptual_data_flow.png)
