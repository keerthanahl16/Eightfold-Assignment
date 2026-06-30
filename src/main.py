import json
from pathlib import Path

from parser import CandidateParser
from normalizer import DataNormalizer
from merger import CandidateMerger
from projector import ProfileProjector
from validator import Candidate


def main():

    # ----------------------------------------
    # Initialize parser
    # ----------------------------------------

    parser = CandidateParser()

    csv_data = parser.parse_csv("recruiter.csv")

    if not csv_data:
        print("No candidate found in recruiter.csv")
        return

    csv = csv_data[0]

    resume = parser.parse_resume("resume.txt")

    github = parser.parse_github("github.json")

    # ----------------------------------------
    # Normalize CSV
    # ----------------------------------------

    normalized_csv = {

        "name": DataNormalizer.normalize_name(csv.get("name")),

        "email": DataNormalizer.normalize_email(csv.get("email")),

        "phone": DataNormalizer.normalize_phone(csv.get("phone"))

    }

    # ----------------------------------------
    # Normalize Resume
    # ----------------------------------------

    normalized_resume = {

        "name": DataNormalizer.normalize_name(resume.get("name")),

        "email": DataNormalizer.normalize_email(resume.get("email")),

        "phone": DataNormalizer.normalize_phone(resume.get("phone")),

        "skills": [

            DataNormalizer.normalize_skill(skill)

            for skill in resume.get("skills", [])

        ],

        "experience": DataNormalizer.normalize_text(

            resume.get("experience")

        ),

        "education": DataNormalizer.normalize_text(

            resume.get("education")

        )

    }

    # ----------------------------------------
    # Normalize GitHub
    # ----------------------------------------

    normalized_github = {

        "name": DataNormalizer.normalize_name(

            github.get("name")

        ),

        "skills": [

            DataNormalizer.normalize_skill(skill)

            for skill in github.get("languages", [])

        ],

        "bio": DataNormalizer.normalize_text(

            github.get("bio")

        ),

        "repos": github.get("repos", 0)

    }

    # ----------------------------------------
    # Merge Candidate
    # ----------------------------------------

    merger = CandidateMerger()

    profile = merger.merge(

        normalized_csv,

        normalized_resume,

        normalized_github

    )

    # ----------------------------------------
    # Validate
    # ----------------------------------------

    Candidate(**profile)

    print("\n✅ VALIDATION PASSED\n")

    # ----------------------------------------
    # Project Outputs
    # ----------------------------------------

    default_projector = ProfileProjector("default.json")

    default_output = default_projector.project(profile)

    custom_projector = ProfileProjector("custom.json")

    custom_output = custom_projector.project(profile)

    # ----------------------------------------
    # Create output folder safely
    # ----------------------------------------

    output_folder = Path(__file__).resolve().parent.parent / "output"

    output_folder.mkdir(exist_ok=True)

    # ----------------------------------------
    # Save JSON files
    # ----------------------------------------

    with open(

        output_folder / "default_profile.json",

        "w",

        encoding="utf-8"

    ) as f:

        json.dump(default_output, f, indent=4)

    with open(

        output_folder / "custom_profile.json",

        "w",

        encoding="utf-8"

    ) as f:

        json.dump(custom_output, f, indent=4)

    # ----------------------------------------
    # Print Outputs
    # ----------------------------------------

    print("========== DEFAULT OUTPUT ==========\n")

    print(json.dumps(default_output, indent=4))

    print("\n========== CUSTOM OUTPUT ==========\n")

    print(json.dumps(custom_output, indent=4))

    print("\n✅ Profiles successfully saved inside the output folder.")


if __name__ == "__main__":
    main()