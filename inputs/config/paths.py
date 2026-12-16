import os
import sys

PU_JSONS = {
    "2022_Summer22": "/cvmfs/cms-griddata.cern.ch/cat/metadata/LUM/Run3-22CDSep23-Summer22-NanoAODv12/latest/puWeights.json.gz",
    "2022_Summer22EE": "/cvmfs/cms-griddata.cern.ch/cat/metadata/LUM/Run3-22EFGSep23-Summer22EE-NanoAODv12/latest/puWeights.json.gz",
    "2023_Summer23": "/cvmfs/cms-griddata.cern.ch/cat/metadata/LUM/Run3-23CSep23-Summer23-NanoAODv12/latest/puWeights.json.gz",
    "2023_Summer23BPix": "/cvmfs/cms-griddata.cern.ch/cat/metadata/LUM/Run3-23DSep23-Summer23BPix-NanoAODv12/latest/puWeights.json.gz",
    "2024_Summer24": "/cvmfs/cms-griddata.cern.ch/cat/metadata/LUM/Run3-24CDEReprocessingFGHIPrompt-Summer24-NanoAODv15/latest/puWeights_CDEFGHI.json.gz",
    "2025_Summer24": "/cvmfs/cms-griddata.cern.ch/cat/metadata/LUM/Run3-25Prompt-Summer24-NanoAODv15/latest/puWeights_2025pp_Golden_Summer24_25ns_69200ub.json.gz",
}

GOLDEN_JSONS = {
    "2022_Summer22": "/eos/user/c/cmsdqm/www/CAF/certification/Collisions22/Cert_Collisions2022_355100_362760_Golden.json",
    "2022_Summer22EE": "/eos/user/c/cmsdqm/www/CAF/certification/Collisions22/Cert_Collisions2022_355100_362760_Golden.json",
    "2023_Summer23": "/eos/user/c/cmsdqm/www/CAF/certification/Collisions23/Cert_Collisions2023_366442_370790_Golden.json",
    "2023_Summer23BPix": "/eos/user/c/cmsdqm/www/CAF/certification/Collisions23/Cert_Collisions2023_366442_370790_Golden.json",
    "2024_Summer24": "/eos/user/c/cmsdqm/www/CAF/certification/Collisions24/Cert_Collisions2024_378981_386951_Golden.json",
    "2025_Summer24": "/eos/user/c/cmsdqm/www/CAF/certification/Collisions25/Cert_Collisions2025_391658_398903_Golden.json",
}

REDIRECTOR = 'root://cms-xrd-global.cern.ch//'


def get_era_config(year):
    return {
        "datasets": "inputs/config/datasets.json",
        "redirector": REDIRECTOR,
        "pu_json": PU_JSONS[year],
        "golden_json": GOLDEN_JSONS[year],
    }


def get_paths(args):

    add_path = f'{args.version}/{args.year}'

    home_path = os.path.expanduser("~")
    eos_path = home_path.replace('afs/cern.ch', 'eos')

    paths = {
        'datasets':f'inputs/config/datasets.json',
        'redirector': REDIRECTOR,
        'nanoAODs': f'inputs/nanoAODs/{args.year}.json',
        'plot_dir': f"results/plots/{add_path}/",
        'corr_dir': f"results/corrections/{add_path}/",
        'hist_dir': f"results/hists/{add_path}/",
        'condor_dir': f"results/condor/{add_path}/",
        'pu_json': PU_JSONS[args.year],
        'snap_dir': f"{eos_path}/CMS_xycorr/snapshots/{add_path}/",
        'proxy_path': os.environ.get(
            'X509_USER_PROXY', f'{home_path}/proxy/x509up_u{os.getuid()}'
        )
    }

    try:
        assert args.year in GOLDEN_JSONS.keys(), f"year must be in {list(GOLDEN_JSONS.keys())}!"
    except AssertionError as e:
        print(e, "If you are adding a new era, please make sure to adapt the configs.")
        sys.exit(1)

    for key in paths.keys():
        if '_dir' in key:
            os.makedirs(paths[key], exist_ok=True)

    paths['golden_json'] = GOLDEN_JSONS[args.year]

    os.makedirs(paths['nanoAODs'].replace(paths['nanoAODs'].split('/')[-1], ''), exist_ok=True)

    return paths
