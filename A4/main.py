"""
CLT slab checks – is the slab design governed by SLS instead of ULS?

Course:  Advanced BIM (DTU), Group 21 – Structures
Claim:   "For the CLT floor slabs of Building 308, the serviceability limit state
          (deflection) governs the slab thickness, not the ultimate limit state."
Source:  Report 26-09-D-STR, Appendix 3 (pp. 271-273, 304)

analyse(model) receives an opened IfcOpenShell model and returns a
JSON-compatible dictionary. It does not modify the model and does not write
any files (the shared runall.py writes result.json).

Calculation modules (moved here from A4_old):
  materials.py     KLH material properties (ETA-06/0138, not in the IFC)
  loads_2.py       loads and load combinations (EN 1990 / EN 1991)
  checks_uls_f.py  ULS: bending, longitudinal shear, rolling shear (EN 1995-1-1)
  checks_sls.py    SLS: final deflection L/360 (EN 1995-1-1)

Units in the calculation: mm, N, N/mm².
"""

import math
import tempfile
from contextlib import redirect_stdout
from io import StringIO

import ifcopenshell.util.element as element
import ifcopenshell.util.unit as unit

SLAB_NAME_FILTER = "KLH"   # a slab is a CLT slab if its name contains this text
MIN_SPAN_MM = 1000         # smaller pieces are filler strips -> ignored
SPAN_TOLERANCE_MM = 0.1    # ULS and SLS must use the same span to be compared

LIMITATIONS = [
    "One-way 1 m strip screening of KLH slabs; not a full structural verification.",
    "Material values from KLH ETA-06/0138, not from the IFC model.",
    "SLS = final deflection against L/360 only; vibration is not part of the comparison.",
    "Connections, openings, point supports, fire and accidental situations are not checked.",
]


# ---------------------------------------------------------------------------
# 1. EXTRACT THE CLT SLABS FROM THE IFC
# ---------------------------------------------------------------------------

def get_type_name(slab):
    """Type name without the Revit prefix: 'Floor:KLH5/140TL' -> 'KLH5/140TL'."""
    slab_type = element.get_type(slab)
    return slab_type.Name.split(":")[-1] if slab_type else "unknown"


def get_storey_name(slab):
    storey = element.get_container(slab)
    return storey.Name if storey else "unknown"


def get_layers(slab, mm_per_unit):
    """Layer build-up top to bottom as a list of (thickness_mm, material_name)."""
    layer_set = element.get_material(slab, should_skip_usage=True)
    if layer_set is None or not layer_set.is_a("IfcMaterialLayerSet"):
        return []
    return [(layer.LayerThickness * mm_per_unit, layer.Material.Name)
            for layer in layer_set.MaterialLayers]


def get_dimensions(slab, mm_per_unit):
    """Long side, short side (mm) and area (m²) from Qto_SlabBaseQuantities."""
    qto = element.get_psets(slab).get("Qto_SlabBaseQuantities", {})
    side_a = (qto.get("Length") or 0) * mm_per_unit
    side_b = (qto.get("Width") or 0) * mm_per_unit
    return {
        "long_mm": max(side_a, side_b),
        "short_mm": min(side_a, side_b),
        "area_m2": qto.get("NetArea") or 0,
    }


def get_clt_slabs(model):
    """Collect all KLH floor slabs with their data. Returns a list of dictionaries."""
    mm_per_unit = unit.calculate_unit_scale(model) * 1000
    slabs = []
    for slab in model.by_type("IfcSlab"):
        if SLAB_NAME_FILTER not in (slab.Name or ""):
            continue
        layers = get_layers(slab, mm_per_unit)
        dimensions = get_dimensions(slab, mm_per_unit)
        span_mm = dimensions["short_mm"]          # span = short side
        if span_mm < MIN_SPAN_MM:
            continue
        slabs.append({
            "id": slab.id(),
            "guid": slab.GlobalId,
            "name": slab.Name,
            "type": get_type_name(slab),
            "storey": get_storey_name(slab),
            "layers": layers,
            "thickness_mm": sum(t for t, _ in layers),
            "length_mm": dimensions["long_mm"],
            "span_mm": span_mm,
            "area_m2": dimensions["area_m2"],
        })
    return slabs


# ---------------------------------------------------------------------------
# 2. RUN ULS AND SLS
# ---------------------------------------------------------------------------

def run_uls(slabs, scratch):
    from .checks_uls_f import read_assignments, run_all_slabs
    result = run_all_slabs(slabs, assignments=read_assignments(None, slabs),
                           output_dir=scratch)
    return {row["guid"]: row for row in result["summary"]}


def run_sls(slabs, scratch):
    from . import checks_sls as sls
    previous = (sls.RUN_DIAGNOSTIC_VIBRATION, sls.EXPORT_TABLE_IMAGES)
    try:
        sls.RUN_DIAGNOSTIC_VIBRATION = False
        sls.EXPORT_TABLE_IMAGES = False
        result = sls.run_sls_workflow(slabs, output_folder=scratch)
    finally:
        sls.RUN_DIAGNOSTIC_VIBRATION, sls.EXPORT_TABLE_IMAGES = previous
    return {row["guid"]: row for row in result["summary"].to_dict("records")}


def clean(value, digits=2):
    """Turn numpy/pandas values into plain JSON values; NaN/inf become None."""
    if value is None:
        return None
    if hasattr(value, "item"):
        value = value.item()
    if isinstance(value, bool) or isinstance(value, str):
        return value
    if isinstance(value, (int, float)):
        return round(float(value), digits) if math.isfinite(value) else None
    return str(value)


# ---------------------------------------------------------------------------
# 3. THE FUNCTION CALLED BY runall.py
# ---------------------------------------------------------------------------

def analyse(model):
    """Return ULS and SLS utilisation per CLT slab and a verdict on the claim."""
    slabs = get_clt_slabs(model)
    if not slabs:
        return {"slab_count": 0, "slabs": [], "verdict": "NOT ASSESSED",
                "note": "No KLH slabs found in the model.", "limitations": LIMITATIONS}

    # The calculation modules write CSV files and print tables. Send both to a
    # temporary folder so the analysis has no side effects.
    with tempfile.TemporaryDirectory() as scratch, redirect_stdout(StringIO()):
        uls = run_uls(slabs, scratch)
        sls = run_sls(slabs, scratch)

    rows = []
    for slab in sorted(slabs, key=lambda s: (s["storey"], s["id"])):
        u = uls.get(slab["guid"], {})
        s = sls.get(slab["guid"], {})
        uls_pct = clean(u.get("max_pct"))
        sls_pct = clean(s.get("deflection_utilisation_percent"))
        same_span = (
            u.get("span_mm") is not None and s.get("span_mm") is not None
            and abs(u["span_mm"] - slab["span_mm"]) <= SPAN_TOLERANCE_MM
            and abs(s["span_mm"] - slab["span_mm"]) <= SPAN_TOLERANCE_MM
        )

        if u.get("status") == "ERROR" or uls_pct is None or sls_pct is None:
            governing = "NOT ASSESSED"
        elif not same_span:
            governing = "SPAN MISMATCH"
        elif abs(sls_pct - uls_pct) < 1e-6:
            governing = "EQUAL"
        else:
            governing = "SLS" if sls_pct > uls_pct else "ULS"

        rows.append({
            "guid": slab["guid"],
            "ifc_id": slab["id"],
            "type": slab["type"],
            "storey": slab["storey"],
            "thickness_mm": clean(slab["thickness_mm"], 1),
            "span_m": clean(slab["span_mm"] / 1000, 3),
            "uls_utilisation_percent": uls_pct,
            "uls_governing_check": u.get("governing_check"),
            "sls_utilisation_percent": sls_pct,
            "sls_max_final_deflection_mm": clean(s.get("maximum_final_deformation_mm")),
            "sls_allowed_deflection_mm": clean(s.get("allowable_final_deformation_mm")),
            "governing_limit_state": governing,
            "max_utilisation_percent": (max(uls_pct, sls_pct)
                                        if governing in ("SLS", "ULS", "EQUAL") else None),
            "error": u.get("error"),
        })

    assessed = [r for r in rows if r["governing_limit_state"] in ("SLS", "ULS", "EQUAL")]
    sls_count = sum(r["governing_limit_state"] == "SLS" for r in rows)
    if not assessed:
        verdict = "NOT ASSESSED"
    elif sls_count == len(assessed):
        verdict = "CLAIM CONFIRMED: SLS governs for all assessed slabs"
    else:
        verdict = f"CLAIM NOT CONFIRMED: SLS governs for {sls_count} of {len(assessed)} assessed slabs"

    return {
        "slab_count": len(rows),
        "assessed_count": len(assessed),
        "sls_governs_count": sls_count,
        "verdict": verdict,
        "slabs": rows,
        "limitations": LIMITATIONS,
    }
