import os
import json

class FeatureFlags:
    def __init__(self, flags=None):
        
        self.flags = flags or {}

    @classmethod
    def from_env(cls, feature_list):
        """Load feature flags from environment variables"""
        flags = {}
        for feature in feature_list:
            value = os.getenv(f"FEATURE_{feature.upper()}", "false").lower()
            flags[feature] = value in ("1", "true", "yes", "on")
        return cls(flags)

    @classmethod
    def from_json(cls, path="featureflags.json"):
        
        try:
            with open(path, "r") as f:
                flags = json.load(f)
        except FileNotFoundError:
            flags = {}
        return cls(flags)

    def is_enabled(self, feature_name: str) -> bool:
        
        return self.flags.get(feature_name, False)

    def enable(self, feature_name: str):
        """Enable feature at runtime"""
        self.flags[feature_name] = True

    def disable(self, feature_name: str):
        """Disable feature at runtime"""
        self.flags[feature_name] = False