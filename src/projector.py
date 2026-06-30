import json
from pathlib import Path


class ProfileProjector:

    def __init__(self, config_file):
        self.config_path = Path(__file__).resolve().parent.parent / "config" / config_file

        with open(self.config_path, "r") as f:
            self.config = json.load(f)

    def project(self, profile):

        output = {}

        for field in self.config["fields"]:

            if field in profile:
                output[field] = profile[field]

        return output