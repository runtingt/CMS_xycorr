from workflow.configuration import era_configuration_signature


def test_era_configuration_signature_only_tracks_selected_era():
    datasets = {
        "old": {"DATA": {"names": ["/old"]}},
        "new": {"DATA": {"names": ["/new"]}},
    }
    settings = {
        "old": {"mets": ["PuppiMET"]},
        "new": {"mets": ["PuppiMET"]},
    }
    paths = {
        "old": {"golden_json": "old.json"},
        "new": {"golden_json": "new.json"},
    }
    labels = {"old": ("old labels",), "new": ("new labels",)}
    binning = {"met": [-200, 200, 200]}

    original = era_configuration_signature(
        "old", datasets, settings, paths, labels, binning
    )
    datasets["new"]["DATA"]["names"].append("/newer")
    paths["new"]["golden_json"] = "newer.json"
    assert era_configuration_signature(
        "old", datasets, settings, paths, labels, binning
    ) == original

    datasets["old"]["DATA"]["names"].append("/old-update")
    assert era_configuration_signature(
        "old", datasets, settings, paths, labels, binning
    ) != original
