# Multi-Source Candidate Data Transformer

## Eightfold Engineering Internship Assignment (Jul–Dec 2026)

### Overview

This project implements a configurable candidate data transformation pipeline that combines information from multiple data sources into a single canonical candidate profile.

The system is designed to simulate a real-world recruitment data pipeline where candidate information is collected from different platforms with inconsistent formats.

The pipeline:

- Parses multiple candidate sources
- Normalizes inconsistent values
- Merges duplicate information
- Calculates confidence scores
- Tracks provenance for every field
- Supports configurable output schemas
- Validates the final profile before export

---

# Project Structure

```
Eightfold-Assignment/

│── config/
│   ├── default.json
│   └── custom.json
│
│── data/
│   ├── recruiter.csv
│   ├── resume.txt
│   └── github.json
│
│── output/
│   ├── default_profile.json
│   └── custom_profile.json
│
│── src/
│   ├── parser.py
│   ├── normalizer.py
│   ├── merger.py
│   ├── confidence.py
│   ├── projector.py
│   ├── validator.py
│   ├── utils.py
│   └── main.py
│
│── tests/
│
│── requirements.txt
│── README.md
```

---
## Architecture

The following diagram illustrates the overall workflow of the Candidate Profile Consolidation Pipeline.

![Architecture Diagram](docs/architecture.png)
# Pipeline

The pipeline follows these stages:

```
Input Sources

        │

        ▼

Parser

        │

        ▼

Normalizer

        │

        ▼

Merger

        │

        ▼

Confidence Calculation

        │

        ▼

Projection

        │

        ▼

Validation

        │

        ▼

JSON Output
```

---

# Input Sources

Currently supported sources:

### Structured Source

- Recruiter CSV

### Unstructured Sources

- Resume (.txt)
- GitHub Profile (JSON)

---

# Features

## Parsing

The parser reads candidate information from different source formats.

Supported:

- CSV
- TXT Resume
- JSON

---

## Normalization

The pipeline normalizes:

- Candidate Name
- Email
- Phone Number (E.164)
- Skills

---

## Merge Strategy

Candidate information is merged into one canonical profile.

Priority:

```
CSV
↓

Resume
↓

GitHub
```

Duplicate emails and phone numbers are removed.

Skills from different sources are combined.

---

## Confidence Calculation

Confidence score is assigned based on the number of supporting sources.

Example:

| Sources | Confidence |
|----------|------------|
| Resume | 0.7 |
| GitHub | 0.7 |
| Resume + GitHub | 0.8 |

Overall profile confidence is calculated as the average confidence of all merged skills.

---

## Provenance

Every important field stores:

- Source
- Merge Method

Example:

```json
{
  "skills": {
    "source": [
      "resume",
      "github"
    ],
    "method": "merged"
  }
}
```

---

## Configurable Output

Two configuration files are supported.

### default.json

Produces the complete candidate profile.

### custom.json

Projects only selected fields.

Example:

```
Full Profile

↓

Custom Profile

↓

Email Only
```

No code changes are required to generate different outputs.

---

## Validation

The final profile is validated using Pydantic before writing JSON output.

---

# Output

The pipeline generates

```
output/default_profile.json

output/custom_profile.json
```

---

# Technologies Used

- Python 3.12
- Pandas
- Pydantic
- pathlib
- json
- RapidFuzz
- phonenumbers

---

# How to Run

## Install dependencies

```
pip install -r requirements.txt
```

---

## Run the project

```
python src/main.py
```

---

# Sample Output

The pipeline produces:

- Canonical Candidate Profile
- Custom Projected Profile

Both outputs are stored inside the **output/** directory.

---

# Assumptions

- One candidate per execution.
- Resume is provided as a text file.
- GitHub profile is available as JSON.
- Candidate matching is based on the supplied sample inputs.
- Skills are normalized before merging.

---

# Future Improvements

- LinkedIn API integration
- PDF/DOCX resume parsing
- Fuzzy candidate matching
- Skill ontology mapping
- REST API interface
- Batch processing of multiple candidates
- Machine Learning based confidence estimation

---

# Author

Keerthana H L

Eightfold Engineering Internship Assignment