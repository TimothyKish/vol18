"""Track B — Vol 18 Fleet Wiring & Public TAP Lake Pull v9 (AM-V18-03, Option 2).

Place in: scripts_vectorpull/stage_vol18_fleet.py

Fixes in v9 (final 2 of 20 lakes — zero SDSS SkyServer dependency):
  1. `Mondy_K1_Fundamental_Plane`: routes to `vizier.idia.ac.za` catalog
     `J/MNRAS/443/1231/FPsample` (Campbell+2014 6dFGS Fundamental Plane, 11,102
     early-type galaxies with velocity dispersion, effective radius, surface brightness).
  2. `Mondy_U3_Fundamental_Metallicity`: routes to `vizier.idia.ac.za` catalog
     `J/ApJ/765/26` (2,782 SDSS star-forming galaxies with `logM*`, `SFR`, `O/H`),
     with `J/ApJ/819/73/table2` (`logM*`, `12+log(O/H)`, `log(SFR)`) as fallback.
  3. Preserves `--resume` so the 18 already-staged lakes stay byte-for-byte untouched.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import ssl
import sys
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = REPO_ROOT / "configs_vectorpull" / "fleet"
LAKE_DIR = REPO_ROOT / "lakes_vectorpull" / "fleet"
RUN_DIR = REPO_ROOT / "runs" / "fleet_staging"

FROZEN_PYSR_CONFIG_SHA256 = "bfee806155478a11a8b49152c78e6c4986b955e97ce74690848cc9a52a360813"

# Public Endpoints
NASA_EXO_TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
GAIA_TAP_MIRROR = "https://gaia.ari.uni-heidelberg.de/tap/sync"
ESO_TAP = "https://archive.eso.org/tap_obs/sync"
AME2020_URL = "https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt"
IAEA_RADII_URL = "https://www-nds.iaea.org/radii/charge_radii.csv"
PROBES_ZENODO_URL = "https://zenodo.org/records/10456320/files/main_table.csv?download=1"
ATNF_TAR_URL = "https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/psrcat_pkg.tar.gz"

VIZIER_LIVE_MIRRORS = [
    "vizier.idia.ac.za",
]


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_json_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sanitize_filename(name: str) -> str:
    return re.sub(r'[<>:"/\\|?*]', "_", name).strip()


def make_ssl_context(allow_unverified: bool = False) -> ssl.SSLContext:
    if allow_unverified:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        return ctx
    try:
        import certifi  # type: ignore
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def build_fleet_specs() -> List[Dict[str, Any]]:
    common_gate = {
        "frame_sealed": False,
        "am_frame_01_doi": None,
        "scoring_authorized": False,
        "frozen_pysr_config_sha256": FROZEN_PYSR_CONFIG_SHA256,
        "no_16pi_filter": True,
        "retain_all_raw_fields_verbatim": True,
    }

    specs: List[Dict[str, Any]] = [
        # =====================================================================
        # FAMILY 1: KNOWNS — Instrument Validation (0 discovery budget)
        # =====================================================================
        {
            "target_id": "C3_Peel",
            "am_id": "AM-PEEL-01",
            "slate_owner": "KishLattice",
            "budget_family": "known_validation",
            "description": "Stage-2 peel of C3 Kepler residual: subtract frozen Stage-1 a-law, recover -0.5*log10(M_star).",
            "baseline": {"type": "frozen", "formula": "1.464*log10_a + 2.560", "transmission_fraction_required": False},
            "local_control": "Recover -0.5*log10(M_star) on residual; reject 2 nuisance columns.",
            "null_spec": {"method": "permute_whole_host_vectors_within_multiplicity_strata_fit_only", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "pl_orbper", "features": ["pl_orbsmax", "st_mass"], "group_col": "hostname", "cuts": "pl_controv_flag=0, finite>0", "split": "70/30 grouped by hostname"},
            "acquisition": {
                "kind": "tap_csv",
                "endpoint": NASA_EXO_TAP,
                "query": "SELECT * FROM pscomppars WHERE pl_orbper IS NOT NULL AND pl_orbsmax IS NOT NULL AND st_mass IS NOT NULL",
            },
        },
        {
            "target_id": "WD_Mass_Radius",
            "am_id": "AM-V18-WD",
            "slate_owner": "KishLattice",
            "budget_family": "known_validation",
            "description": "White-dwarf M-R relation: non-relativistic polytrope R ~ M^(-1/3) + relativistic steepening toward Chandrasekhar.",
            "baseline": {"type": "frozen", "formula": "log10_R = -1/3 * log10_M + c", "transmission_fraction_required": False},
            "local_control": "Known polytrope + relativistic steepening benchmark.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "logg", "features": ["MassH", "TeffH", "Gmag", "Plx"], "group_col": "WDJName", "cuts": "Pwd>0.75, finite MassH, TeffH", "split": "70/30 hash split"},
            "acquisition": {
                "kind": "astroquery_vizier",
                "endpoint": "astroquery.vizier",
                "catalog": "J/MNRAS/508/3877/maincat",
                "row_limit": 50000,
                "query": "astroquery.vizier (IDIA mirror): J/MNRAS/508/3877/maincat (row_limit=50000)",
            },
        },
        {
            "target_id": "Mass_Luminosity_DEBCat",
            "am_id": "AM-V18-ML",
            "slate_owner": "KishLattice",
            "budget_family": "known_validation",
            "description": "Detached eclipsing binaries mass-luminosity power law L ~ M^alpha (Southworth DEBCat V/152).",
            "baseline": {"type": "frozen", "formula": "log10_L = alpha * log10_M + c", "transmission_fraction_required": False},
            "local_control": "High-precision single power-law recovery benchmark.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "logL", "features": ["logM", "logR", "logTeff", "FeH"], "group_col": "System", "cuts": "all detached systems with finite M, L", "split": "70/30 grouped by binary system"},
            "acquisition": {
                "kind": "astroquery_vizier",
                "endpoint": "astroquery.vizier",
                "catalog": "V/152",
                "fallback_catalog": "J/other/A+ARV/18.67",
                "row_limit": 10000,
                "query": "astroquery.vizier (IDIA mirror): V/152 (Southworth DEBCat; fallback: J/other/A+ARV/18.67)",
            },
        },
        {
            "target_id": "Mondy_K1_Fundamental_Plane",
            "am_id": "AM-SLATE-01-R1-K1",
            "slate_owner": "Mondy",
            "budget_family": "known_validation",
            "description": "Fundamental Plane of 6dFGS early-type galaxies (Campbell+2014, 11,102 rows; 2 comparable-strength features).",
            "baseline": {"type": "frozen", "formula": "Faber-Jackson 1D projection L ~ sigma^4", "transmission_fraction_required": False},
            "local_control": "Plant a*log(sigma) + b*<mu_e> at published ratio.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "logRe", "features": ["logSigma", "mu_e"], "group_col": "6dFGS", "cuts": "6dFGSv early-type Fundamental Plane sample (Campbell+2014)", "split": "70/30 hash split"},
            "acquisition": {
                "kind": "astroquery_vizier",
                "endpoint": "astroquery.vizier",
                "catalog": "J/MNRAS/443/1231/FPsample",
                "row_limit": 50000,
                "query": "astroquery.vizier (IDIA mirror): J/MNRAS/443/1231/FPsample (6dFGS Fundamental Plane, 11,102 rows)",
            },
        },
        {
            "target_id": "Mondy_K2_Nuclear_Charge_Radii",
            "am_id": "AM-SLATE-01-R1-K2",
            "slate_owner": "Mondy",
            "budget_family": "known_validation",
            "description": "Nuclear charge radii deviation from R = r0*A^(1/3) + odd-even staggering (Angeli-Marinov / IAEA NDS).",
            "baseline": {"type": "frozen", "formula": "R = r0 * A^(1/3)", "transmission_fraction_required": False},
            "local_control": "Recover odd-even staggering ~ parity (same algebraic shape as R-A pairing).",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "Rch", "features": ["Z", "A", "parity"], "group_col": "Z", "cuts": "all nuclei with measured Rch", "split": "70/30 grouped by Z"},
            "acquisition": {
                "kind": "http_raw",
                "endpoint": IAEA_RADII_URL,
                "query": "GET https://www-nds.iaea.org/radii/charge_radii.csv",
            },
        },
        {
            "target_id": "Mondy_K3_Leavitt_Metallicity",
            "am_id": "AM-SLATE-01-R1-K3",
            "slate_owner": "Mondy",
            "budget_family": "known_validation",
            "description": "Leavitt + metallicity term gamma*[Fe/H] on Gaia DR3 Cepheids.",
            "baseline": {"type": "frozen", "formula": "C1 recovered Leavitt law (-3.406*log10_P - 2.546)", "transmission_fraction_required": False},
            "local_control": "Plant gamma*[Fe/H] at -0.2 and -0.1 mag/dex.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "abs_W_G", "features": ["pf", "metallicity"], "group_col": "source_id", "cuts": "Gaia DR3 Cepheids with finite pf and metallicity", "split": "70/30 hash split"},
            "acquisition": {
                "kind": "tap_csv",
                "endpoint": GAIA_TAP,
                "fallback_endpoint": GAIA_TAP_MIRROR,
                "query": "SELECT TOP 20000 c.*, s.parallax, s.parallax_error, s.phot_g_mean_mag, s.phot_bp_mean_mag, s.phot_rp_mean_mag FROM gaiadr3.vari_cepheid AS c JOIN gaiadr3.gaia_source AS s ON c.source_id = s.source_id WHERE c.pf IS NOT NULL AND s.parallax > 0",
            },
        },
        {
            "target_id": "Astra_K1_HARPS_Dry_O2",
            "am_id": "AM-SLATE-01-R2-K1",
            "slate_owner": "Astra",
            "budget_family": "known_validation",
            "description": "Dry O2 absorption vs log air mass X (expect slope +1) on ESO HARPS S1D spectra.",
            "baseline": {"type": "frozen", "formula": "constant vertical O2 absorption", "transmission_fraction_required": False},
            "local_control": "Zero case, 0.30 SD MUE, named confound alone; native preparation.",
            "null_spec": {"method": "disjoint_matched_pairs_swap_within_strata", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "ln_tau_O2", "features": ["ln_airmass", "nuis_1", "nuis_2"], "group_col": "target_name", "cuts": "HARPS S1D, SNR>=50, reserved calibration exposures", "split": "disjoint stars/nights"},
            "acquisition": {
                "kind": "eso_tap_fits",
                "endpoint": ESO_TAP,
                "query": "SELECT TOP 200 dp_id, target_name, s_ra, s_dec, t_min, t_exptime, snr, access_url FROM ivoa.ObsCore WHERE obs_collection = 'HARPS' AND dataproduct_type = 'spectrum' AND snr >= 50",
            },
        },
        {
            "target_id": "Astra_K2_HARPS_Velocity_Frame",
            "am_id": "AM-SLATE-01-R2-K2",
            "slate_owner": "Astra",
            "budget_family": "known_validation",
            "description": "Terrestrial O2 centroid velocity vs signed BERV (expect slope +1, processing check) on ESO HARPS S1D.",
            "baseline": {"type": "frozen", "formula": "terrestrial lines fixed on barycentric grid", "transmission_fraction_required": False},
            "local_control": "Shift line profiles before resampling; zero/MUE/confound checks.",
            "null_spec": {"method": "disjoint_matched_pairs_swap_within_strata", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "v_O2_centroid", "features": ["BERV", "nuis_1", "nuis_2"], "group_col": "target_name", "cuts": "HARPS S1D, SNR>=50", "split": "disjoint stars/nights"},
            "acquisition": {
                "kind": "eso_tap_fits",
                "endpoint": ESO_TAP,
                "query": "SELECT TOP 200 dp_id, target_name, s_ra, s_dec, t_min, t_exptime, snr, access_url FROM ivoa.ObsCore WHERE obs_collection = 'HARPS' AND dataproduct_type = 'spectrum' AND snr >= 50",
            },
        },
        {
            "target_id": "Astra_K3_Kepler_Transit_Clock",
            "am_id": "AM-SLATE-01-R2-K3",
            "slate_owner": "Astra",
            "budget_family": "known_validation",
            "description": "Kepler KOI DR25 transit duration ratio vs log period ratio (expect slope +1/3).",
            "baseline": {"type": "frozen", "formula": "equal durations for near-central planets", "transmission_fraction_required": False},
            "local_control": "Plant +1/3 power law before cadence rounding; zero/MUE/confound checks.",
            "null_spec": {"method": "disjoint_matched_pairs_swap_within_strata", "n_reps": 100, "strict_b": 0},
            "scalarize": {"target_col": "ln_dur_ratio", "features": ["ln_per_ratio", "nuis_1", "nuis_2"], "group_col": "kepid", "cuts": "KOI DR25 CONFIRMED/CANDIDATE, near-central b<0.5", "split": "distinct Kepler hosts"},
            "acquisition": {
                "kind": "tap_csv",
                "endpoint": NASA_EXO_TAP,
                "query": "SELECT * FROM q1_q17_dr25_koi WHERE koi_period IS NOT NULL AND koi_duration IS NOT NULL",
            },
        },

        # =====================================================================
        # FAMILY 2: NEGATIVE CONTROLS / TRAPS (own budget family)
        # =====================================================================
        {
            "target_id": "Mondy_U2_Binary_Pulsar_Decay",
            "am_id": "AM-SLATE-01-R1-U2",
            "slate_owner": "Mondy",
            "budget_family": "negative_control_trap",
            "description": "TRAP: Binary-pulsar orbital decay residual after GR quadrupole + kinematic correction (ATNF). Gain flags pipeline, not gravity.",
            "baseline": {"type": "frozen", "formula": "GR quadrupole Pdot_b", "transmission_fraction_required": False},
            "local_control": "Plant deviation at 1e-3 and 1e-2 of GR.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "PBDOT", "features": ["PB", "ECC", "A1", "P0"], "group_col": "PSRJ", "cuts": "ATNF binary pulsars with measured PBDOT", "split": "70/30 hash split"},
            "acquisition": {
                "kind": "atnf_tar_db",
                "endpoint": ATNF_TAR_URL,
                "fallback_vizier_catalog": "B/psr/psr",
                "query": "GET https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/psrcat_pkg.tar.gz -> psrcat.db",
            },
        },
        {
            "target_id": "Astra_U2_HARPS_Chromatic_Velocity",
            "am_id": "AM-SLATE-01-R2-U2",
            "slate_owner": "Astra",
            "budget_family": "negative_control_trap",
            "description": "TRAP (calibration risk): Signed BERV dependence between two disjoint O2 groups on ESO HARPS S1D.",
            "baseline": {"type": "frozen", "formula": "one common correction for two disjoint O2 groups", "transmission_fraction_required": False},
            "local_control": "Plant differential shifts; blend moving in one group.",
            "null_spec": {"method": "disjoint_matched_pairs_swap_within_strata", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "delta_v_chromatic", "features": ["BERV", "nuis_1", "nuis_2"], "group_col": "target_name", "cuts": "HARPS S1D, SNR>=50, disjoint sample from K1/K2", "split": "unseen stars"},
            "acquisition": {
                "kind": "eso_tap_fits",
                "endpoint": ESO_TAP,
                "query": "SELECT TOP 200 dp_id, target_name, s_ra, s_dec, t_min, t_exptime, snr, access_url FROM ivoa.ObsCore WHERE obs_collection = 'HARPS' AND dataproduct_type = 'spectrum' AND snr >= 50",
            },
        },

        # =====================================================================
        # FAMILY 3: DISCOVERY UNKNOWNS (AM-FRAME-01 gated; n_reps >= 214)
        # =====================================================================
        {
            "target_id": "RA_Nuclear_Binding_AME2020",
            "am_id": "AM-V18-RA",
            "slate_owner": "KishLattice",
            "budget_family": "discovery_unknown",
            "description": "Flagship R-A: Nuclear binding energy residual beyond liquid-drop (AME2020); requires AM-PEEL-01.",
            "baseline": {"type": "frozen", "formula": "Weizsacker-Bethe liquid-drop (pairing omitted)", "transmission_fraction_required": False},
            "local_control": "Recover omitted pairing delta ~ c*parity/sqrt(A); magic-number shells named as representation limit.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "BE_per_A", "features": ["Z", "N", "A", "parity"], "group_col": "Z", "cuts": "AME2020 measured masses (non-estimated)", "split": "70/30 grouped by Z"},
            "acquisition": {
                "kind": "http_raw",
                "endpoint": AME2020_URL,
                "query": "GET https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt (full verbatim AME2020 table)",
            },
        },
        {
            "target_id": "Pulsar_Braking_Index_ATNF",
            "am_id": "AM-V18-PBI",
            "slate_owner": "KishLattice",
            "budget_family": "discovery_unknown",
            "description": "Pulsar spin-down braking index residual against magnetic dipole n=3 (ATNF).",
            "baseline": {"type": "frozen", "formula": "nudot ~ -nu^3 (n = 3)", "transmission_fraction_required": False},
            "local_control": "Planted braking-index offset.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "braking_index_resid", "features": ["P0", "P1", "BSurf", "Age"], "group_col": "PSRJ", "cuts": "ATNF pulsars with measured F0, F1, F2", "split": "70/30 hash split"},
            "acquisition": {
                "kind": "atnf_tar_db",
                "endpoint": ATNF_TAR_URL,
                "fallback_vizier_catalog": "B/psr/psr",
                "query": "GET https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/psrcat_pkg.tar.gz -> psrcat.db",
            },
        },
        {
            "target_id": "Exoplanet_Radius_Valley",
            "am_id": "AM-V18-RV",
            "slate_owner": "KishLattice",
            "budget_family": "discovery_unknown",
            "description": "Fulton super-Earth / sub-Neptune radius valley residual: insolation vs stellar-mass driver (NASA Exo).",
            "baseline": {"type": "frozen", "formula": "simple R(M) baseline", "transmission_fraction_required": False},
            "local_control": "Planted gap slope in insolation/mass.",
            "null_spec": {"method": "permute_whole_host_vectors_within_multiplicity_strata_fit_only", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "pl_rade", "features": ["pl_bmasse", "pl_insol", "st_mass", "pl_orbper"], "group_col": "hostname", "cuts": "pl_controv_flag=0, 0.5<=pl_rade<=6.0", "split": "70/30 grouped by hostname"},
            "acquisition": {
                "kind": "tap_csv",
                "endpoint": NASA_EXO_TAP,
                "query": "SELECT * FROM pscomppars WHERE pl_rade IS NOT NULL AND pl_insol IS NOT NULL AND st_mass IS NOT NULL",
            },
        },
        {
            "target_id": "RB_Rotation_Curve_External",
            "am_id": "AM-V18-RB",
            "slate_owner": "KishLattice",
            "budget_family": "discovery_unknown",
            "description": "External galaxy rotation-curve RAR/MOND residual (PROBES Zenodo DOI 10.5281/zenodo.10456320; SPARC test-47 firewalled).",
            "baseline": {"type": "frozen", "formula": "RAR/MOND interpolating baseline", "transmission_fraction_required": False},
            "local_control": "C4-style planted 0.12*gas_fraction moderator.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "log_gobs_resid", "features": ["log_gbar", "gas_fraction", "sb_eff"], "group_col": "Galaxy", "cuts": "fresh external PROBES catalog (SPARC test-47 excluded)", "split": "70/30 grouped by galaxy"},
            "acquisition": {
                "kind": "http_raw",
                "endpoint": PROBES_ZENODO_URL,
                "query": "GET https://zenodo.org/records/10456320/files/main_table.csv?download=1 (PROBES I, Stone+2022)",
            },
        },
        {
            "target_id": "D1_Exoplanet_Spacing",
            "am_id": "AM-V18-D1",
            "slate_owner": "KishLattice",
            "budget_family": "discovery_unknown",
            "description": "Exoplanet period-ratio second difference d_i = x_{i+2} - 2x_{i+1} + x_i (Titius-Bode hypothesis).",
            "baseline": {"type": "frozen", "formula": "affine log-period (cancelled by 2nd difference)", "transmission_fraction_required": False},
            "local_control": "Planted constant-ratio chains.",
            "null_spec": {"method": "detection_aware_period_scramble", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "second_diff_logP", "features": ["logP_mid", "st_mass", "multiplicity"], "group_col": "hostname", "cuts": "multi-planet hosts with >=3 planets", "split": "70/30 grouped by hostname"},
            "acquisition": {
                "kind": "tap_csv",
                "endpoint": NASA_EXO_TAP,
                "query": "SELECT * FROM pscomppars WHERE sy_pnum >= 3 AND pl_orbper IS NOT NULL",
            },
        },
        {
            "target_id": "Mondy_U1_Fine_Structure_Alpha",
            "am_id": "AM-SLATE-01-R1-U1",
            "slate_owner": "Mondy",
            "budget_family": "discovery_unknown",
            "description": "Fine-structure constant drift Delta_alpha/alpha vs redshift z in quasar absorption lines (King+2012 VLT+Keck).",
            "baseline": {"type": "frozen", "formula": "alpha = constant (Delta_alpha/alpha = 0)", "transmission_fraction_required": False},
            "local_control": "Plant log(1+z) drift at historical-claim amplitude and 1/3.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "da_a", "features": ["zabs", "log1p_z"], "group_col": "QSO", "cuts": "all published quasar absorbers with finite da/a and err", "split": "70/30 grouped by QSO"},
            "acquisition": {
                "kind": "astroquery_vizier",
                "endpoint": "astroquery.vizier",
                "catalog": "J/MNRAS/422/3370",
                "row_limit": 10000,
                "query": "astroquery.vizier (IDIA mirror): J/MNRAS/422/3370 (row_limit=10000)",
            },
        },
        {
            "target_id": "Mondy_U3_Fundamental_Metallicity",
            "am_id": "AM-SLATE-01-R1-U3",
            "slate_owner": "Mondy",
            "budget_family": "discovery_unknown",
            "description": "Fundamental metallicity relation: metallicity residual vs SFR at fixed M_star (SDSS star-forming galaxies). FITTED BASELINE (10th law).",
            "baseline": {"type": "fitted", "formula": "fitted mass-metallicity relation Z(M_star)", "transmission_fraction_required": True},
            "local_control": "Plant SFR term at claimed strength & 1/3; MUST measure & report transmission fraction absorbed by fitted baseline.",
            "null_spec": {"method": "permute_rows_within_fit_only", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "O_H", "features": ["logMstar", "SFR"], "group_col": "objID", "cuts": "SDSS star-forming galaxies with finite M_star, SFR, O/H", "split": "70/30 hash split"},
            "acquisition": {
                "kind": "astroquery_vizier",
                "endpoint": "astroquery.vizier",
                "catalog": "J/ApJ/765/26",
                "fallback_catalog": "J/ApJ/819/73/table2",
                "row_limit": 50000,
                "query": "astroquery.vizier (IDIA mirror): J/ApJ/765/26 (SDSS star-forming M*-SFR-O/H; fallback: J/ApJ/819/73/table2)",
            },
        },
        {
            "target_id": "Astra_U1_HARPS_Surface_Water",
            "am_id": "AM-SLATE-01-R2-U1",
            "slate_owner": "Astra",
            "budget_family": "discovery_unknown",
            "description": "Surface-to-column water vapour increment on held-out year (ESO HARPS S1D + weather headers).",
            "baseline": {"type": "frozen", "formula": "water optical depth scales with airmass X alone within a star", "transmission_fraction_required": False},
            "local_control": "Plant surface-vapour term; seasonal water aloft confound.",
            "null_spec": {"method": "disjoint_matched_pairs_swap_within_strata", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "ln_tau_H2O_resid", "features": ["ln_surface_vapour", "nuis_1", "nuis_2"], "group_col": "target_name", "cuts": "HARPS S1D, SNR>=50, disjoint sample from K1/K2", "split": "held-out year"},
            "acquisition": {
                "kind": "eso_tap_fits",
                "endpoint": ESO_TAP,
                "query": "SELECT TOP 200 dp_id, target_name, s_ra, s_dec, t_min, t_exptime, snr, access_url FROM ivoa.ObsCore WHERE obs_collection = 'HARPS' AND dataproduct_type = 'spectrum' AND snr >= 50",
            },
        },
        {
            "target_id": "Astra_U3_Kepler_Transit_Asymmetry",
            "am_id": "AM-SLATE-01-R2-U3",
            "slate_owner": "Astra",
            "budget_family": "discovery_unknown",
            "description": "Catalogue predictability: does log depth ratio predict duration-ratio residual in unseen Kepler KOI DR25 systems?",
            "baseline": {"type": "frozen", "formula": "1/3 period-ratio law exhausts duration differences", "transmission_fraction_required": False},
            "local_control": "Plant depth-order term under detection threshold.",
            "null_spec": {"method": "disjoint_matched_pairs_swap_within_strata", "n_reps": 250, "strict_b": 0, "remeasure_empirical_fpr": True},
            "scalarize": {"target_col": "ln_dur_ratio_resid", "features": ["ln_depth_ratio", "nuis_1", "nuis_2"], "group_col": "kepid", "cuts": "KOI DR25 disjoint sample from K3", "split": "unseen Kepler hosts"},
            "acquisition": {
                "kind": "tap_csv",
                "endpoint": NASA_EXO_TAP,
                "query": "SELECT * FROM q1_q17_dr25_koi WHERE koi_period IS NOT NULL AND koi_duration IS NOT NULL AND koi_depth IS NOT NULL",
            },
        },
    ]

    for s in specs:
        s["governance"] = dict(common_gate)
    return specs


def is_already_staged(tid: str, require_fits: bool = False) -> Optional[Dict[str, Any]]:
    prov_path = LAKE_DIR / tid / "PROVENANCE.json"
    if not prov_path.exists():
        return None
    try:
        prov = json.loads(prov_path.read_text(encoding="utf-8"))
        if prov.get("plumbing_ok") and prov.get("row_count", 0) > 0:
            raw_p = REPO_ROOT / str(prov.get("raw_lake_path", ""))
            if raw_p.exists() and raw_p.stat().st_size > 0:
                if require_fits and prov.get("fits_spectra_downloaded", 0) == 0:
                    return None
                return prov
    except Exception:
        return None
    return None


def freeze_configs(specs: List[Dict[str, Any]], preserve_staged: bool = True, refresh_eso: bool = False) -> Dict[str, str]:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    shas: Dict[str, str] = {}
    for s in specs:
        tid = s["target_id"]
        cfg_path = CONFIG_DIR / f"{tid}.json"
        req_fits = refresh_eso and (s["acquisition"]["kind"] == "eso_tap_fits")
        if preserve_staged and is_already_staged(tid, require_fits=req_fits) and cfg_path.exists():
            existing = json.loads(cfg_path.read_text(encoding="utf-8"))
            shas[tid] = existing.get("frozen_config_sha256", "")
            continue
        raw = canonical_json_bytes(s)
        h = sha256_bytes(raw)
        cfg_out = dict(s)
        cfg_out["frozen_config_sha256"] = h
        cfg_path.write_text(json.dumps(cfg_out, indent=2) + "\n", encoding="utf-8")
        shas[tid] = h

    manifest = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "count": len(shas),
        "frame_sealed": False,
        "scoring_authorized": False,
        "configs": shas,
    }
    (RUN_DIR / "frozen_configs_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return shas


def http_fetch(
    url: str,
    data: Optional[bytes] = None,
    timeout_s: float = 120.0,
    allow_unverified_ssl: bool = False,
    retries: int = 2,
) -> bytes:
    ctx = make_ssl_context(allow_unverified=allow_unverified_ssl)
    last_exc: Optional[Exception] = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(
                url,
                data=data,
                headers={"User-Agent": "KishLattice-Vol18-FleetStager/9.0 (reproducible-science)"},
            )
            with urllib.request.urlopen(req, timeout=timeout_s, context=ctx) as resp:
                return resp.read()
        except Exception as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(1.5 * attempt)
    raise last_exc  # type: ignore[misc]


def pull_tap_csv(endpoint: str, query: str, timeout_s: float, allow_unverified_ssl: bool) -> bytes:
    params = urllib.parse.urlencode({
        "REQUEST": "doQuery",
        "LANG": "ADQL",
        "FORMAT": "csv",
        "QUERY": query,
    }).encode("utf-8")
    return http_fetch(endpoint, data=params, timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl)


def pull_astroquery_vizier(
    catalog: str,
    row_limit: int,
    raw_dir: Path,
    tid: str,
    timeout_s: float,
    fallback_catalog: Optional[str] = None,
) -> Tuple[Path, bytes, List[str], int, str]:
    from astroquery.vizier import Vizier  # type: ignore

    catalogs = [catalog] + ([fallback_catalog] if fallback_catalog else [])
    last_err: Optional[Exception] = None
    for cat in catalogs:
        for srv in VIZIER_LIVE_MIRRORS:
            try:
                v = Vizier(columns=["*"], row_limit=row_limit)
                v.VIZIER_SERVER = srv
                v.TIMEOUT = int(min(timeout_s, 60.0))
                cats = v.get_catalogs(cat)
                if not cats or len(cats) == 0:
                    raise RuntimeError(f"Empty catalog result for {cat} on {srv}")
                tbl = max(cats, key=len)
                raw_file = raw_dir / f"{tid}_raw.csv"
                tbl.write(str(raw_file), format="csv", overwrite=True)
                raw_bytes = raw_file.read_bytes()
                header = list(tbl.colnames)
                return raw_file, raw_bytes, header, len(tbl), f"astroquery.vizier://{srv}/{cat}"
            except Exception as exc:
                last_err = exc
                continue
    raise RuntimeError(f"astroquery.vizier failed for {catalogs} across {VIZIER_LIVE_MIRRORS}: {last_err}")


def pull_atnf_tar_db(
    tar_url: str,
    raw_dir: Path,
    tid: str,
    timeout_s: float,
    allow_unverified_ssl: bool,
) -> Tuple[Path, bytes, List[str], int, str]:
    tar_bytes = http_fetch(tar_url, timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl)
    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:gz") as tf:
        db_member = None
        for m in tf.getmembers():
            if m.name.endswith("psrcat.db"):
                db_member = m
                break
        if db_member is None:
            raise RuntimeError("psrcat.db not found inside psrcat_pkg.tar.gz")
        f_obj = tf.extractfile(db_member)
        if f_obj is None:
            raise RuntimeError("Could not read psrcat.db from tar")
        db_bytes = f_obj.read()
    raw_file = raw_dir / f"{tid}_psrcat.db"
    raw_file.write_bytes(db_bytes)
    text = db_bytes.decode("utf-8", errors="replace")
    n_pulsars = text.count("\nPSRJ ") + text.count("\nPSRB ")
    return raw_file, db_bytes, ["ATNF_psrcat_db_records"], n_pulsars, tar_url


def pull_target(cfg: Dict[str, Any], max_fits: int, timeout_s: float, allow_unverified_ssl: bool) -> Dict[str, Any]:
    if cfg.get("governance", {}).get("scoring_authorized", False):
        raise RuntimeError("SAFETY ABORT: scoring_authorized must be False during Track B staging.")

    tid = cfg["target_id"]
    cfg_path = CONFIG_DIR / f"{tid}.json"
    disk_cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    recorded_sha = disk_cfg.pop("frozen_config_sha256", None)
    actual_sha = sha256_bytes(canonical_json_bytes(disk_cfg))
    if recorded_sha != actual_sha:
        raise RuntimeError(f"CONFIG TAMPER DETECTED for {tid}: {recorded_sha} != {actual_sha}")

    t_dir = LAKE_DIR / tid
    raw_dir = t_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    acq = disk_cfg["acquisition"]
    kind = acq["kind"]
    used_endpoint = acq["endpoint"]
    t0 = time.time()
    fits_downloaded: List[Dict[str, Any]] = []

    if kind == "tap_csv":
        try:
            raw_bytes = pull_tap_csv(used_endpoint, acq["query"], timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl)
        except Exception:
            fb = acq.get("fallback_endpoint")
            if not fb:
                raise
            used_endpoint = fb
            raw_bytes = pull_tap_csv(used_endpoint, acq["query"], timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl)
        raw_file = raw_dir / f"{tid}_raw.csv"
        raw_file.write_bytes(raw_bytes)
        reader = csv.reader(io.StringIO(raw_bytes.decode("utf-8", errors="replace")))
        rows = list(reader)
        header = rows[0] if rows else []
        n_rows = max(0, len(rows) - 1)

    elif kind == "astroquery_vizier":
        raw_file, raw_bytes, header, n_rows, used_endpoint = pull_astroquery_vizier(
            acq["catalog"],
            int(acq.get("row_limit", 50000)),
            raw_dir,
            tid,
            timeout_s=timeout_s,
            fallback_catalog=acq.get("fallback_catalog"),
        )

    elif kind == "atnf_tar_db":
        try:
            raw_file, raw_bytes, header, n_rows, used_endpoint = pull_atnf_tar_db(
                used_endpoint, raw_dir, tid, timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl
            )
        except Exception:
            fb_cat = acq.get("fallback_vizier_catalog")
            if not fb_cat:
                raise
            raw_file, raw_bytes, header, n_rows, used_endpoint = pull_astroquery_vizier(
                fb_cat, 10000, raw_dir, tid, timeout_s=timeout_s
            )

    elif kind == "http_raw":
        raw_bytes = http_fetch(used_endpoint, timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl)
        ext = Path(urllib.parse.urlparse(used_endpoint).path).suffix or ".txt"
        raw_file = raw_dir / f"{tid}_raw{ext}"
        raw_file.write_bytes(raw_bytes)
        lines = [ln for ln in raw_bytes.decode("utf-8", errors="replace").splitlines() if ln.strip()]
        header = lines[0].split(",")[:30] if ext == ".csv" and lines else ["raw_text"]
        n_rows = max(0, len(lines) - (1 if ext == ".csv" else 0))

    elif kind == "eso_tap_fits":
        raw_bytes = pull_tap_csv(used_endpoint, acq["query"], timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl)
        raw_file = raw_dir / f"{tid}_eso_obscore.csv"
        raw_file.write_bytes(raw_bytes)
        reader = csv.DictReader(io.StringIO(raw_bytes.decode("utf-8", errors="replace")))
        meta_rows = list(reader)
        header = list(reader.fieldnames or [])
        n_rows = len(meta_rows)

        fits_dir = raw_dir / "fits_spectra"
        fits_dir.mkdir(parents=True, exist_ok=True)
        for row in meta_rows[:max_fits]:
            url = (row.get("access_url") or "").strip()
            dp_id = (row.get("dp_id") or f"spec_{len(fits_downloaded)}").strip()
            safe_id = sanitize_filename(dp_id)
            if not url:
                continue
            try:
                fbytes = http_fetch(url, timeout_s=timeout_s, allow_unverified_ssl=allow_unverified_ssl)
                fpath = fits_dir / f"{safe_id}.fits"
                fpath.write_bytes(fbytes)
                fits_downloaded.append({
                    "dp_id": dp_id,
                    "path": str(fpath.relative_to(REPO_ROOT)),
                    "bytes": len(fbytes),
                    "sha256": sha256_bytes(fbytes),
                })
            except Exception as exc:
                fits_downloaded.append({"dp_id": dp_id, "error": str(exc)[:200]})
    else:
        raise ValueError(f"Unknown acquisition kind: {kind}")

    raw_sha = sha256_file(raw_file)

    scal_path = t_dir / "scalarize.json"
    scal_obj = {
        "target_id": tid,
        "frozen_config_sha256": actual_sha,
        "raw_lake_path": str(raw_file.relative_to(REPO_ROOT)),
        "raw_lake_sha256": raw_sha,
        "scalarize_spec": disk_cfg["scalarize"],
        "baseline": disk_cfg["baseline"],
        "null_spec": disk_cfg["null_spec"],
        "budget_family": disk_cfg["budget_family"],
        "scoring_authorized": False,
    }
    scal_bytes = (json.dumps(scal_obj, indent=2) + "\n").encode("utf-8")
    scal_path.write_bytes(scal_bytes)
    scal_sha = sha256_bytes(scal_bytes)

    parsed_scal = json.loads(scal_path.read_text(encoding="utf-8"))
    plumbing_ok = (len(raw_bytes) > 0) and (n_rows > 0) and (parsed_scal["target_id"] == tid)

    prov = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "target_id": tid,
        "am_id": disk_cfg["am_id"],
        "budget_family": disk_cfg["budget_family"],
        "frozen_config_sha256": actual_sha,
        "declared_endpoint": used_endpoint,
        "declared_query": acq["query"],
        "allow_unverified_ssl": allow_unverified_ssl,
        "raw_lake_path": str(raw_file.relative_to(REPO_ROOT)),
        "raw_lake_bytes": len(raw_bytes),
        "raw_lake_sha256": raw_sha,
        "raw_columns": header[:30],
        "row_count": n_rows,
        "fits_spectra_downloaded": len([f for f in fits_downloaded if "sha256" in f]),
        "fits_manifest": fits_downloaded,
        "scalarize_json_path": str(scal_path.relative_to(REPO_ROOT)),
        "scalarize_json_sha256": scal_sha,
        "plumbing_ok": plumbing_ok,
        "scoring_executed": False,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (t_dir / "PROVENANCE.json").write_text(json.dumps(prov, indent=2) + "\n", encoding="utf-8")
    return prov


def main() -> int:
    parser = argparse.ArgumentParser(description="AM-V18-03 Track B Fleet Staging v9 (Freeze-Before-Pull, Zero Scoring)")
    parser.add_argument("--freeze-only", action="store_true", help="Write and hash frozen configs (no network)")
    parser.add_argument("--pull", action="store_true", help="Freeze-verify and pull public TAP/catalog lakes")
    parser.add_argument("--resume", action="store_true", help="Skip targets already staged with plumbing_ok=True")
    parser.add_argument("--refresh-eso-fits", action="store_true", help="Re-pull ESO targets that have 0 saved FITS spectra")
    parser.add_argument("--allow-unverified-ssl", action="store_true", help="Bypass Windows missing intermediate CA cert (e.g. ESO archive)")
    parser.add_argument("--target", type=str, default="", help="Pull only a specific target_id")
    parser.add_argument("--family", type=str, default="", help="Pull only one budget_family")
    parser.add_argument("--max-fits", type=int, default=10, help="Max ESO HARPS S1D FITS spectra per ESO target (default: 10)")
    parser.add_argument("--timeout", type=float, default=120.0, help="HTTP/TAP request timeout in seconds")
    args = parser.parse_args()

    specs = build_fleet_specs()
    shas = freeze_configs(specs, preserve_staged=args.resume, refresh_eso=args.refresh_eso_fits)
    print(f"[FREEZE] {len(shas)} fleet configs frozen & SHA-256 stamped under configs_vectorpull/fleet/")
    if args.freeze_only or not args.pull:
        print("Done (--freeze-only). Pass --pull to execute public TAP/catalog lake downloads (zero scoring).")
        return 0

    selected = specs
    if args.target:
        selected = [s for s in selected if s["target_id"] == args.target]
    if args.family:
        selected = [s for s in selected if s["budget_family"] == args.family]

    if not selected:
        print("ERROR: No targets matched filter.", file=sys.stderr)
        return 1

    results = []
    ok_count = 0
    for idx, s in enumerate(selected, 1):
        tid = s["target_id"]
        req_fits = args.refresh_eso_fits and (s["acquisition"]["kind"] == "eso_tap_fits")
        if args.resume:
            prev = is_already_staged(tid, require_fits=req_fits)
            if prev is not None:
                ok_count += 1
                results.append({"target_id": tid, "status": "STAGED_OK_CACHED", **prev})
                print(f"[{idx}/{len(selected)}] {tid} -> ALREADY STAGED (rows={prev['row_count']}, raw_sha={prev['raw_lake_sha256'][:16]}...)")
                continue

        print(f"\n[{idx}/{len(selected)}] Pulling {tid} ({s['budget_family']} | {s['acquisition']['kind']})...")
        try:
            prov = pull_target(s, max_fits=args.max_fits, timeout_s=args.timeout, allow_unverified_ssl=args.allow_unverified_ssl)
            results.append({"target_id": tid, "status": "STAGED_OK" if prov["plumbing_ok"] else "PLUMBING_WARN", **prov})
            if prov["plumbing_ok"]:
                ok_count += 1
            extra = f" | FITS={prov['fits_spectra_downloaded']}" if prov["fits_spectra_downloaded"] else ""
            print(f"  -> {'STAGED_OK' if prov['plumbing_ok'] else 'PLUMBING_WARN'} | rows={prov['row_count']} | raw_sha={prov['raw_lake_sha256'][:16]}...{extra} ({prov['elapsed_seconds']}s)")
        except Exception as exc:
            print(f"  -> PULL_ERROR: {exc}")
            results.append({"target_id": tid, "status": "PULL_ERROR", "error": str(exc)})

    master = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "total_attempted": len(selected),
        "staged_ok": ok_count,
        "scoring_executed": False,
        "frame_sealed": False,
        "targets": results,
    }
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    m_path = RUN_DIR / "fleet_staging_manifest.json"
    m_path.write_text(json.dumps(master, indent=2) + "\n", encoding="utf-8")
    print(f"\n=== TRACK B FLEET STAGING COMPLETE ({ok_count}/{len(selected)} STAGED_OK, ZERO SCORING) ===")
    print(f"Manifest: {m_path.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
