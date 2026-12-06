"""Run the archived expansion rules on a fictional event."""
import json

from temporal_generator import TemporalGenerator


def main():
    event = {
        "event_id": "SYNTHETIC_DEMO",
        "source": {"publish_time": "2000-01-01T08:00:00+08:00"},
        "time": {"available_at": "2000-01-01T08:00:00+08:00"},
        "event": {"event_type": "metro_disruption", "severity_score": 3},
        "location": {"scope_score": 2},
        "text": {"description": "A fictional station experiences a simulated delay."},
    }
    fields = ("elapsed_minutes", "life_stage", "persistence_weight", "impact_score")
    states = [
        {key: record["temporal"][key] for key in fields}
        for record in TemporalGenerator().expand(event)
    ]
    print(json.dumps({"example": "synthetic", "states": states}, indent=2))


if __name__ == "__main__":
    main()
