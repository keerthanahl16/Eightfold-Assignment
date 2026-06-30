"""
normalizer.py

Contains reusable functions for converting messy candidate
data into a clean canonical format.
"""

import re
import phonenumbers
from rapidfuzz import process


class DataNormalizer:

    # Canonical skill mapping
    SKILL_MAP = {
        "python": "Python",
        "java": "Java",
        "javascript": "JavaScript",
        "sql": "SQL",
        "machine learning": "Machine Learning",
        "ml": "Machine Learning",
        "react": "React",
        "reactjs": "React",
        "ai": "Artificial Intelligence",
        "artificial intelligence": "Artificial Intelligence"
    }

    @staticmethod
    def normalize_email(email):
        """
        Normalize email addresses.
        """

        if not email:
            return None

        return email.strip().lower()

    @staticmethod
    def normalize_phone(phone, region="IN"):
        """
        Convert phone numbers into E.164 format.
        """

        if not phone:
            return None

        try:
            parsed = phonenumbers.parse(str(phone), region)

            if phonenumbers.is_valid_number(parsed):
                return phonenumbers.format_number(
                    parsed,
                    phonenumbers.PhoneNumberFormat.E164
                )

        except:
            pass

        return None

    @staticmethod
    def normalize_name(name):
        """
        Remove extra spaces and title-case names.
        """

        if not name:
            return None

        return " ".join(name.split()).title()

    @staticmethod
    def normalize_text(text):
        """
        Remove extra whitespace.
        """

        if not text:
            return None

        return " ".join(text.split())

    @classmethod
    def normalize_skill(cls, skill):
        """
        Convert skills into canonical names.
        """

        if not skill:
            return None

        skill = skill.lower().strip()

        # Exact match
        if skill in cls.SKILL_MAP:
            return cls.SKILL_MAP[skill]

        # Fuzzy match
        best_match = process.extractOne(
            skill,
            cls.SKILL_MAP.keys()
        )

        if best_match and best_match[1] >= 80:
            return cls.SKILL_MAP[best_match[0]]

        return skill.title()