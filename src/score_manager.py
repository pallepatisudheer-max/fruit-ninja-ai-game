import json


class ScoreManager:

    def __init__(self):
        self.file_path = "data/highscore.json"

    def get_high_score(self):

        try:
            with open(self.file_path, "r") as file:
                data = json.load(file)
                return data["high_score"]

        except:
            return 0

    def save_high_score(self, score):

        data = {
            "high_score": score
        }

        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4)