import json
import logging
import re
from pathlib import Path

import pandas as pd


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


class CandidateParser:
    """
    Handles reading data from different candidate sources.
    """

    def __init__(self):
        # Project root/data folder
        self.data_folder = Path(__file__).resolve().parent.parent / "data"

    def parse_csv(self, filename):
        """
        Read recruiter CSV.
        """
        filepath = self.data_folder / filename

        try:
            df = pd.read_csv(filepath)
            records = df.to_dict(orient="records")
            logging.info(f"Loaded CSV: {filename}")
            return records

        except Exception as e:
            logging.error(f"Failed to read CSV {filename}: {e}")
            return []

    def parse_resume(self, filename):
        """
        Parse resume text into structured information.
        """

        filepath = self.data_folder / filename

        try:
            with open(filepath, "r", encoding="utf-8") as file:
                text = file.read()

            logging.info(f"Loaded Resume: {filename}")

            # Extract email
            email_match = re.search(
                r'[\w\.-]+@[\w\.-]+\.\w+',
                text
            )

            # Extract phone
            phone_match = re.search(
                r'(\+?\d[\d\s-]{9,15})',
                text
            )

            # Extract name (first non-empty line)
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            name = lines[0] if lines else ""

            # Extract skills
            skills = []

            if "Skills:" in text:
                skill_block = text.split("Skills:")[1]

                if "Experience:" in skill_block:
                    skill_block = skill_block.split("Experience:")[0]

                skills = [
                    skill.strip()
                    for skill in skill_block.splitlines()
                    if skill.strip()
                ]

            # Extract experience
            experience = ""

            if "Experience:" in text:
                exp_block = text.split("Experience:")[1]

                if "Education:" in exp_block:
                    exp_block = exp_block.split("Education:")[0]

                experience = exp_block.strip()

            # Extract education
            education = ""

            if "Education:" in text:
                education = text.split("Education:")[1].strip()

            return {
                "name": name,
                "email": email_match.group() if email_match else None,
                "phone": phone_match.group() if phone_match else None,
                "skills": skills,
                "experience": experience,
                "education": education
            }

        except Exception as e:
            logging.error(f"Failed to read Resume {filename}: {e}")
            return {}

    def parse_github(self, filename):
        """
        Read GitHub JSON.
        """

        filepath = self.data_folder / filename

        try:
            with open(filepath, "r", encoding="utf-8") as file:
                data = json.load(file)

            logging.info(f"Loaded GitHub JSON: {filename}")
            return data

        except Exception as e:
            logging.error(f"Failed to read GitHub JSON {filename}: {e}")
            return {}