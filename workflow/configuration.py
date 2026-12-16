import hashlib
import json


def era_configuration_signature(
    era, datasets, settings, paths, labels, binning
):
    effective_config = {
        "datasets": datasets[era],
        "settings": settings[era],
        "paths": paths[era],
        "labels": labels[era],
        "binning": binning,
    }
    serialized = json.dumps(effective_config, sort_keys=True)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()
