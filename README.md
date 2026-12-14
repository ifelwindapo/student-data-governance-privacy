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
The script creates:
- `outputs/document_inventory.csv`
- `outputs/term_frequencies.csv`
- `outputs/category_frequencies.csv`
- `outputs/term_frequency.png`

Network access is required to retrieve the public webpages. If a page changes or blocks automated retrieval, the inventory records an error; inspect the page manually and document the limitation.

## Research question
How does Indiana University govern the collection, access, processing, sharing, and retention of student data across university-managed systems and third-party technology providers, and where do gaps in transparency or accountability emerge?

## Suggested next steps
1. Run the script and preserve the generated outputs.
2. Read policy sections in context, especially DM-01, DM-02, IT-12, FERPA and relevant student privacy notices.
3. Select specific third-party services only where IU publicly identifies the relationship and the service's relevant privacy terms are available.
4. Compare policy statements with public notices and contracts; do not claim a data transfer occurs without evidence.
5. Record retrieval date, page title, URL, and any limitations.
