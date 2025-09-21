import os

class FeatureFlags:
    ENABLE_ALERT_EFFECTIVENESS_METRICS = (
        os.getenv("ENABLE_ALERT_EFFECTIVENESS_METRICS", "false").lower() == "true"
    )