"""Graph loader and radius evidence classes used by every figure.

Evidence is classified by vessel name from the README source tables. A vessel is "sourced" when
at least its main radius comes from a published adult measurement. Taper ends and some branch
ends of sourced vessels can still be estimates. Everything else is "estimate".
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "aorta_centerline.json"

SOURCED = {
    # arteries
    "Aortic Root", "Ascending Aorta", "Aortic Arch", "Descending Thoracic Aorta", "Abdominal Aorta",
    "Brachiocephalic Trunk", "Left Common Carotid Artery", "Right Common Carotid Artery", "Left Subclavian Artery",
    "Celiac Trunk", "Superior Mesenteric Artery", "Left Renal Artery", "Right Renal Artery",
    "Internal Carotid Artery", "External Carotid Artery", "Maxillary Artery", "Superficial Temporal Artery", "Basilar Artery",
    "Common Iliac Artery", "External Iliac Artery", "Internal Iliac Artery", "Common Femoral Artery", "Superficial Femoral Artery",
    "Profunda Femoris Artery", "Popliteal Artery", "Anterior Tibial Artery", "Posterior Tibial Artery", "Fibular Artery",
    "Dorsalis Pedis Artery", "Radial Artery", "Ulnar Artery", "Subscapular Artery", "Circumflex Scapular Artery",
    "Thoracodorsal Artery", "Posterior Circumflex Humeral Artery", "Radial Recurrent Artery", "Thoracoacromial Artery",
    "Transverse Cervical Artery", "Superficial Branch of Transverse Cervical Artery",
    "Left Main Coronary Artery", "Left Anterior Descending Artery", "Left Circumflex Artery", "Right Coronary Artery",
    # veins
    "Superior Vena Cava", "Infrarenal Inferior Vena Cava", "Renal Segment of the Inferior Vena Cava", "Suprahepatic Inferior Vena Cava",
    "Common Iliac Vein", "Axillary Vein", "Internal Jugular Vein", "Azygos Vein", "Common Femoral Vein", "Femoral Vein",
    "Great Saphenous Vein", "Superior Ophthalmic Vein", "Common Facial Vein", "Portal Vein", "Superior Mesenteric Vein",
    "Splenic Vein", "Right Portal Vein", "Left Portal Vein", "Inferior Mesenteric Vein", "Coronary Sinus", "Great Cardiac Vein",
    "Middle Cardiac Vein", "Right Hepatic Vein", "Internal Cerebral Vein", "Subclavian Vein", "Brachiocephalic Vein",
    "Superior Sagittal Sinus", "Transverse Sinus", "Sigmoid Sinus", "Inferior Petrosal Sinus",
    # added from research/research_findings_round2.csv
    "Acromial Branch", "Angular Vein", "Anterior Cerebral Artery", "Anterior Circumflex Humeral Artery", "Anterior Communicating Artery",
    "Anterior Interosseous Artery", "Anterior Tibial Veins", "Basilic Vein", "Brachial Artery", "Brachial Vein",
    "Cephalic Vein", "Common Hepatic Artery", "Deep Palmar Arch", "Deltoid Branch", "Dorsal Scapular Artery",
    "Dorsal Venous Network of the Hand", "Facial Vein", "Gonadal Vein", "Great Cerebral Vein", "Inferior Alveolar Vein",
    "Inferior Epigastric Artery", "Inferior Mesenteric Artery", "Interosseous Recurrent Artery", "Lateral Thoracic Artery", "Left Gastric Artery",
    "Lingual Artery", "Median Cubital Vein", "Middle Cerebral Artery", "Middle Collateral Artery", "Middle Hepatic Vein",
    "Occipital Artery", "Pectoral Branch", "Popliteal Vein", "Posterior Cerebral Artery", "Posterior Communicating Artery",
    "Posterior Interosseous Artery", "Posterior Tibial Veins", "Profunda Brachii Artery", "Radial Veins", "Renal Vein",
    "Small Saphenous Vein", "Splenic Artery", "Straight Sinus", "Superficial Palmar Arch", "Superficial Temporal Vein",
    "Superior Thyroid Artery", "Superior Ulnar Collateral Artery", "Suprascapular Artery", "Tibioperoneal Trunk", "Ulnar Veins",
    "Vertebral Artery",
    # pulmonary circuit
    "Pulmonary Trunk", "Pulmonary Artery", "Superior Pulmonary Vein", "Inferior Pulmonary Vein",
}


def base_name(name):
    return name.split(" (")[0].split(",")[0].strip()


def load(path=None):
    """Read the graph JSON (default: the file shipped in the package) and tag every edge with `evidence`."""
    d = json.loads(Path(path or DATA_FILE).read_text())
    for e in d["edges"]:
        e["evidence"] = "sourced" if base_name(e["vessel_name"]) in SOURCED else "estimate"
    return d
