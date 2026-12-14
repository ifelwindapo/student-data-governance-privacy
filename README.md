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

## Suggested next steps
1. Run the script and preserve the generated outputs.
2. Read policy sections in context, especially DM-01, DM-02, IT-12, FERPA and relevant student privacy notices.
3. Select specific third-party services only where IU publicly identifies the relationship and the service's relevant privacy terms are available.
4. Compare policy statements with public notices and contracts; do not claim a data transfer occurs without evidence.
5. Record retrieval date, page title, URL, and any limitations.
