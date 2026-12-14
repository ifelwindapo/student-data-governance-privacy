# Mapping the Socio-Technical Campus: Student Data Governance and Privacy

## Project Overview

This project investigates student data governance and privacy within Indiana University's socio-technical ecosystem.

It examines how institutional policies address the collection, classification, access, processing, sharing, and retention of student information, with particular attention to FERPA, institutional accountability, and third-party technology providers.

The project combines computational text analysis with qualitative policy evaluation to explore how universities communicate and govern student data practices.

## Research Question

How does Indiana University govern the collection, access, processing, sharing, and retention of student data across university-managed systems and third-party technology providers, and where do gaps in transparency or accountability emerge?

## Research Objectives

1. Identify student information categories addressed in publicly available institutional policies.
2. Analyze recurring terminology associated with privacy, security, data classification, and governance.
3. Compare governance priorities across institutional policy documents.
4. Examine institutional transparency surrounding third-party technology providers.
5. Develop recommendations for strengthening student data governance and privacy.

## Technical Methodology

Python is used to retrieve and process publicly accessible institutional policy documents.

The analysis incorporates:
- Webpage retrieval and text extraction.
- Text cleaning and preprocessing.
- Keyword and category frequency analysis.
- Document-level comparisons.
- Normalized term-frequency measurements.
- Data visualization.

## Technologies

- Python
- Requests
- BeautifulSoup
- Matplotlib
- CSV

## Repository Structure

- `data/`: Institutional policy source inventory.
- `src/`: Python analysis scripts.
- `outputs/`: Generated analytical results and visualizations.
- `visualizations/`: Conceptual data-flow models.
- `docs/`: Research methodology and findings.

## Scope and Limitations

This project uses publicly available institutional documentation. It does not access internal university systems, private student records, or confidential vendor agreements.

Computational text frequencies are exploratory indicators and do not independently establish policy compliance or implementation effectiveness.

The conceptual data-flow diagram represents a proposed analytical model rather than verified university infrastructure.

## Research Context

Developed as an independent Honors research experience for DSCI-D301: Data Policy and Governance at Indiana University Indianapolis.
