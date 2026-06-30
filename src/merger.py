import uuid
from collections import defaultdict

from confidence import ConfidenceCalculator


class CandidateMerger:
    """
    Merge normalized candidate data from multiple
    sources into one canonical candidate profile.
    """

    def merge(self, csv_data, resume_data, github_data):

        profile = {}

        # ------------------------------------
        # Candidate ID
        # ------------------------------------

        profile["candidate_id"] = str(uuid.uuid4())

        # ------------------------------------
        # Basic Details
        # ------------------------------------

        profile["full_name"] = (
            csv_data.get("name")
            or resume_data.get("name")
            or github_data.get("name")
        )

        profile["emails"] = list(
            {
                email
                for email in [
                    csv_data.get("email"),
                    resume_data.get("email")
                ]
                if email
            }
        )

        profile["phones"] = list(
            {
                phone
                for phone in [
                    csv_data.get("phone"),
                    resume_data.get("phone")
                ]
                if phone
            }
        )

        # ------------------------------------
        # Merge Skills
        # ------------------------------------

        skill_sources = defaultdict(set)

        # Resume skills
        for skill in resume_data.get("skills", []):
            skill_sources[skill].add("resume")

        # GitHub skills
        for skill in github_data.get("skills", []):
            skill_sources[skill].add("github")

        merged_skills = []

        for skill, sources in skill_sources.items():

            merged_skills.append(
                {
                    "name": skill,
                    "confidence": ConfidenceCalculator.calculate(sources),
                    "sources": sorted(list(sources))
                }
            )

        profile["skills"] = merged_skills

        # ------------------------------------
        # Other Details
        # ------------------------------------

        profile["experience"] = resume_data.get(
            "experience",
            ""
        )

        profile["education"] = resume_data.get(
            "education",
            ""
        )

        profile["github_repos"] = github_data.get(
            "repos",
            0
        )

        # ------------------------------------
        # Overall Confidence
        # ------------------------------------

        confidences = [
            skill["confidence"]
            for skill in merged_skills
        ]

        if confidences:

            profile["overall_confidence"] = round(
                sum(confidences) / len(confidences),
                2
            )

        else:

            profile["overall_confidence"] = 0.0

        # ------------------------------------
        # Provenance
        # ------------------------------------

        profile["provenance"] = [

            {
                "field": "full_name",
                "source": "csv",
                "method": "exact_match"
            },

            {
                "field": "emails",
                "source": ["csv", "resume"],
                "method": "deduplicated"
            },

            {
                "field": "phones",
                "source": ["csv", "resume"],
                "method": "normalized"
            },

            {
                "field": "skills",
                "source": ["resume", "github"],
                "method": "merged"
            },

            {
                "field": "experience",
                "source": "resume",
                "method": "parsed"
            },

            {
                "field": "education",
                "source": "resume",
                "method": "parsed"
            },

            {
                "field": "github_repos",
                "source": "github",
                "method": "json"
            }

        ]

        return profile