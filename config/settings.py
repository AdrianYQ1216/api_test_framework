import os
import yaml

class Settings:
    def __init__(self, path=None):
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if path is None:
            path = os.path.join(BASE_DIR, "config", "config.yml")
        else:
            if not os.path.isabs(path):
                path = os.path.join(BASE_DIR, path)

        if not os.path.exists(path):
            raise FileNotFoundError(f"config not found: {path}")

        with open(path, "r", encoding="utf-8") as f:
            self.data = yaml.safe_load(f)

    def get(self, name, default=None):
        return self.data.get(name, default)

settings = Settings().data


