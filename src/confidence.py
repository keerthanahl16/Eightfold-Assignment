"""
confidence.py

Calculates confidence score for candidate fields.
"""


class ConfidenceCalculator:

    @staticmethod
    def calculate(sources):
        """
        Calculate confidence based on
        number of sources.
        """

        if not sources:
            return 0.0

        confidence = 0.7

        # Every extra source increases confidence
        confidence += (len(sources) - 1) * 0.1

        return round(min(confidence, 1.0), 2)