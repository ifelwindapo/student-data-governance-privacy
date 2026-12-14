
"""
Mapping the Socio-Technical Campus:
Student Data Governance and Privacy

Purpose:
Analyze publicly available Indiana University policy documents
to explore student data governance, privacy, security, and
third-party technology terminology.

Run:
    python src/analyze_policies.py

Outputs:
    outputs/document_inventory.csv
    outputs/term_frequencies.csv
    outputs/category_frequencies.csv
    outputs/document_category_frequencies.csv
    outputs/term_frequency.png
    outputs/category_frequency.png

Research limitations:
    - Keyword frequency is not semantic understanding.
    - Frequency is not evidence of policy compliance.
    - Public documents do not establish actual internal data flows.
"""

from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import csv
import re
import time

import requests
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

SOURCE_FILE = ROOT / "data" / "sources.csv"
OUTPUT_DIR = ROOT / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. RESEARCH CATEGORIES
# --------------------------------------------------

CATEGORIES = {
    "student_information": [
        "student records",
        "student data",
        "grades",
        "transcript",
        "advising",
        "enrollment",
        "class schedule",
        "canvas"
    ],

    "privacy_and_consent": [
        "privacy",
        "consent",
        "notice",
        "confidential",
        "directory information",
        "ferpa"
    ],

    "security_and_access": [
        "security",
        "access",
        "authorization",
        "encryption",
        "safeguard",
        "authentication"
    ],

    "third_parties": [
        "third party",
        "third parties",
        "vendor",
        "service provider",
        "cloud",
        "external"
    ],

    "retention_and_use": [
        "retention",
        "retain",
        "deletion",
        "delete",
        "purpose",
        "collection",
        "disclosure",
        "sharing"
    ],

    "governance_and_accountability": [
        "data steward",
        "accountability",
        "responsibility",
        "governance",
        "classification",
        "compliance",
        "policy"
    ]
}


# --------------------------------------------------
# 3. DOCUMENT RETRIEVAL
# --------------------------------------------------

def fetch_document(url):
    """
    Retrieve and extract readable text from a public webpage.
    """

    headers = {
        "User-Agent": (
            "StudentDataGovernanceResearch/1.0 "
            "(academic public-policy analysis)"
        )
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup([
        "script",
        "style",
        "nav",
        "footer",
        "header",
        "noscript"
    ]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)

    text = re.sub(r"\s+", " ", text)

    return text, response.status_code


# --------------------------------------------------
# 4. TEXT PROCESSING
# --------------------------------------------------

def count_phrase(text, phrase):
    """
    Count occurrences of a phrase without matching
    partial words.
    """

    pattern = (
        r"(?<!\w)"
        + re.escape(phrase)
        + r"(?!\w)"
    )

    return len(
        re.findall(pattern, text, flags=re.IGNORECASE)
    )


def count_words(text):
    """
    Calculate the number of extracted words.
    """

    return len(re.findall(r"\b\w+\b", text))


def analyze_document(text):
    """
    Calculate term and category frequencies
    for an individual document.
    """

    term_counts = Counter()

    all_terms = set(
        term
        for terms in CATEGORIES.values()
        for term in terms
    )

    for term in all_terms:
        term_counts[term] = count_phrase(text, term)

    category_counts = {}

    for category, terms in CATEGORIES.items():

        category_counts[category] = sum(
            count_phrase(text, term)
            for term in terms
        )

    return term_counts, category_counts


# --------------------------------------------------
# 5. CSV EXPORT
# --------------------------------------------------

def export_csv(filename, rows, fieldnames):

    filepath = OUTPUT_DIR / filename

    with open(
        filepath,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"[SAVED] {filepath.name}")


# --------------------------------------------------
# 6. VISUALIZATION
# --------------------------------------------------

def create_chart(data, title, xlabel, filename):

    if not data:
        print(f"[SKIP] No data available for {filename}")
        return

    labels = [item[0] for item in data]
    values = [item[1] for item in data]

    plt.figure(figsize=(11, 6))

    plt.barh(
        labels[::-1],
        values[::-1]
    )

    plt.xlabel(xlabel)
    plt.title(title)

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / filename,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close()

    print(f"[SAVED] {filename}")


# --------------------------------------------------
# 7. MAIN ANALYSIS
# --------------------------------------------------

def main():

    if not SOURCE_FILE.exists():
        raise FileNotFoundError(
            f"Source file not found: {SOURCE_FILE}"
        )

    with open(
        SOURCE_FILE,
        newline="",
        encoding="utf-8-sig"
    ) as file:

        sources = list(csv.DictReader(file))

    document_inventory = []

    document_category_results = []

    total_terms = Counter()
    total_categories = Counter()

    total_words = 0

    retrieval_date = datetime.now(
        timezone.utc
    ).isoformat()

    print("\nSTUDENT DATA GOVERNANCE ANALYSIS")
    print("=" * 45)

    # Process each source document

    for source in sources:

        title = source["title"]
        url = source["url"]

        print(f"\nProcessing: {title}")

        try:

            text, status_code = fetch_document(url)

            characters = len(text)
            words = count_words(text)

            # Quality control

            if characters < 100:

                status = "insufficient_text"

                print(
                    f"[WARNING] Only {characters} "
                    "characters extracted."
                )

                document_inventory.append({
                    "title": title,
                    "url": url,
                    "status": status,
                    "http_status": status_code,
                    "characters": characters,
                    "words": words,
                    "retrieved_at_utc": retrieval_date
                })

                time.sleep(0.5)
                continue

            status = "retrieved"

            # Analyze document

            term_counts, category_counts = (
                analyze_document(text)
            )

            total_terms.update(term_counts)
            total_categories.update(category_counts)

            total_words += words

            # Record document metadata

            document_inventory.append({
                "title": title,
                "url": url,
                "status": status,
                "http_status": status_code,
                "characters": characters,
                "words": words,
                "retrieved_at_utc": retrieval_date
            })

            # Record individual document categories

            for category, count in category_counts.items():

                document_category_results.append({

                    "document": title,

                    "category": category,

                    "count": count,

                    "occurrences_per_1000_words": round(
                        (count / words) * 1000, 2
                    ) if words else 0

                })

            print(
                f"[OK] {words:,} words | "
                f"{characters:,} characters"
            )

        except requests.RequestException as error:

            print(f"[ERROR] {error}")

            document_inventory.append({

                "title": title,
                "url": url,
                "status": "retrieval_error",
                "http_status": "",
                "characters": 0,
                "words": 0,
                "retrieved_at_utc": retrieval_date

            })

        except Exception as error:

            print(f"[ERROR] {error}")

            document_inventory.append({

                "title": title,
                "url": url,
                "status": "processing_error",
                "http_status": "",
                "characters": 0,
                "words": 0,
                "retrieved_at_utc": retrieval_date

            })

        time.sleep(0.5)

    # --------------------------------------------------
    # 8. AGGREGATE RESULTS
    # --------------------------------------------------

    term_results = [

        {
            "term": term,
            "count": count
        }

        for term, count in total_terms.most_common()

    ]

    category_results = [

        {
            "category": category,
            "count": count,

            "occurrences_per_1000_words": round(
                (count / total_words) * 1000, 2
            ) if total_words else 0

        }

        for category, count
        in total_categories.most_common()

    ]

    # --------------------------------------------------
    # 9. EXPORT RESULTS
    # --------------------------------------------------

    export_csv(
        "document_inventory.csv",
        document_inventory,
        [
            "title",
            "url",
            "status",
            "http_status",
            "characters",
            "words",
            "retrieved_at_utc"
        ]
    )

    export_csv(
        "term_frequencies.csv",
        term_results,
        ["term", "count"]
    )

    export_csv(
        "category_frequencies.csv",
        category_results,
        [
            "category",
            "count",
            "occurrences_per_1000_words"
        ]
    )

    export_csv(
        "document_category_frequencies.csv",
        document_category_results,
        [
            "document",
            "category",
            "count",
            "occurrences_per_1000_words"
        ]
    )

    # --------------------------------------------------
    # 10. GENERATE CHARTS
    # --------------------------------------------------

    create_chart(

        [
            (item["term"], item["count"])
            for item in term_results[:15]
        ],

        "Policy Term Frequency (Exploratory)",

        "Occurrences",

        "term_frequency.png"

    )

    create_chart(

        [
            (item["category"], item["count"])
            for item in category_results
        ],

        "Student Data Governance Category Frequency",

        "Keyword occurrences",

        "category_frequency.png"

    )

    # --------------------------------------------------
    # 11. SUMMARY
    # --------------------------------------------------

    successful = sum(
        item["status"] == "retrieved"
        for item in document_inventory
    )

    insufficient = sum(
        item["status"] == "insufficient_text"
        for item in document_inventory
    )

    print("\n" + "=" * 45)

    print("ANALYSIS COMPLETE")

    print(f"Documents processed: {successful}")

    print(f"Insufficient documents: {insufficient}")

    print(f"Total extracted words: {total_words:,}")

    print(f"Total extracted characters: "
          f"{sum(item['characters'] for item in document_inventory):,}")

    print(f"Output directory: {OUTPUT_DIR}")

    print("\nInterpret results in context.")
    print("Keyword frequency does not establish compliance.")


if __name__ == "__main__":
    main()
