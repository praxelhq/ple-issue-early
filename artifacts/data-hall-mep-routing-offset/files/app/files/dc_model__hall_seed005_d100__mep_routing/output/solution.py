"""dc_model hall_seed005_d100 - coordination model + overhead MEP routing (FIRST ISSUE, v0.1).

OPEN DECISIONS (layout values are PROVISIONAL - drawing sheets could not be read
reliably in this environment, see output/reconciliation.json):
  * cabinet positions/facings, CRAH/PDU positions, sprinkler grid and service entries
    are assumed from the brief (27 x 24 m room, 7200 grid offset 150, 94 cabinets,
    104 heads), not taken from A-101/F-101/M-101/E-101.
  * deflector elevation 3600 AFF and ceiling 3800 are assumed (A-301 callout unread).
  * containment is not modelled yet.
Build: python3 solution.py [out.ifc]   (ifcopenshell 0.8.4, deterministic, no I/O besides output)
"""
import sys, os, json
import ifcopenshell, ifcopenshell.guid

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.ifc")
f = ifcopenshell.file(schema="IFC4")
_g = [0]
def gid():
    _g[0] += 1
    return ifcopenshell.guid.compress("%032x" % (0x5eed0050000 + _g[0]))

# ---------------- baked design literals (mm) ----------------
ROOM_X, ROOM_Y = 27000.0, 24000.0
GRID, GRID_OFF, COL = 7200.0, 150.0, 500.0
CEIL, DEFLECTOR, FLOOR_DEPTH = 3800.0, 3600.0, 600.0
TILE = 600.0
RACK_W, RACK_D, RACK_H = 600.0, 1200.0, 2200.0
ROW_Y = [(1800, "N"), (4200, "S"), (8400, "N"), (10800, "S"), (15600, "N"), (18000, "S")]  # row min-y, door facing
RACK_X0, RACKS_PER_ROW = 4800.0, 16
# service tiers (bottom/top AFF): tray 2620-2720, CHW centre 2880 (OD 150.8 incl. 25.4 insul), busway 3040-3140
TRAY_W, TRAY_H, TRAY_Z = 300.0, 100.0, 2620.0
BUS_W, BUS_H, BUS_Z = 150.0, 100.0, 3040.0
PIPE_D, INSUL = 100.0, 25.4
CHW_ZC = 2880.0
SPINE_X = {"tray": 1500.0, "bus": 2100.0, "chw": 1800.0}

# ---------------- context ----------------
o3 = f.createIfcCartesianPoint((0.0, 0.0, 0.0))
zx = f.createIfcDirection((0.0, 0.0, 1.0)); xx = f.createIfcDirection((1.0, 0.0, 0.0))
wcs = f.createIfcAxis2Placement3D(o3, zx, xx)
ctx = f.createIfcGeometricRepresentationContext(None, "Model", 3, 1e-5, wcs, None)
body = f.createIfcGeometricRepresentationSubContext("Body", "Model", None, None, None, None, ctx, None, "MODEL_VIEW", None)
units = f.createIfcUnitAssignment([
    f.createIfcSIUnit(None, "LENGTHUNIT", "MILLI", "METRE"),
    f.createIfcSIUnit(None, "AREAUNIT", None, "SQUARE_METRE"),
    f.createIfcSIUnit(None, "VOLUMEUNIT", None, "CUBIC_METRE"),
    f.createIfcSIUnit(None, "PLANEANGLEUNIT", None, "RADIAN")])
proj = f.createIfcProject(gid(), None, "DC hall_seed005_d100", None, None, None, None, [ctx], units)

def lp(x=0.0, y=0.0, z=0.0, rel=None, ang_dir=(1.0, 0.0)):
    ax = f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((float(x), float(y), float(z))), zx,
                                     f.createIfcDirection((float(ang_dir[0]), float(ang_dir[1]), 0.0)))
    return f.createIfcLocalPlacement(rel, ax)

site = f.createIfcSite(gid(), None, "Site", None, None, lp(), None, None, "ELEMENT", None, None, None, None, None)
bldg = f.createIfcBuilding(gid(), None, "Data Centre", None, None, lp(rel=site.ObjectPlacement), None, None, "ELEMENT", None, None, None)
stor = f.createIfcBuildingStorey(gid(), None, "Level 00 - Data Hall", None, None, lp(rel=bldg.ObjectPlacement), None, None, "ELEMENT", 0.0)
space = f.createIfcSpace(gid(), None, "Data Hall", None, None, lp(rel=stor.ObjectPlacement), None, None, "ELEMENT", "INTERNAL", None)
f.createIfcRelAggregates(gid(), None, None, None, proj, [site])
f.createIfcRelAggregates(gid(), None, None, None, site, [bldg])
f.createIfcRelAggregates(gid(), None, None, None, bldg, [stor])
f.createIfcRelAggregates(gid(), None, None, None, stor, [space])
SP = stor.ObjectPlacement
contained = []

def box_rep(dx, dy, dz, cx=0.0, cy=0.0):
    prof = f.createIfcRectangleProfileDef("AREA", None,
        f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((float(cx), float(cy))), None), float(dx), float(dy))
    sol = f.createIfcExtrudedAreaSolid(prof, f.createIfcAxis2Placement3D(o3, None, None), zx, float(dz))
    return f.createIfcProductDefinitionShape(None, None, [f.createIfcShapeRepresentation(body, "Body", "SweptSolid", [sol])])

def psets(el, d):
    for name, props in d.items():
        vals = []
        for k, v in props.items():
            if isinstance(v, bool): nv = f.createIfcBoolean(v)
            elif isinstance(v, (int, float)): nv = f.createIfcReal(float(v))
            else: nv = f.createIfcLabel(str(v))
            vals.append(f.createIfcPropertySingleValue(k, None, nv, None))
        ps = f.createIfcPropertySet(gid(), None, name, None, vals)
        f.createIfcRelDefinesByProperties(gid(), None, None, None, [el], ps)

def add(cls, name, x0, y0, z0, dx, dy, dz, ptype=None, otype=None, props=None, facing=None):
    """axis-aligned box with min corner (x0,y0,z0); facing rotates about footprint centre"""
    cx, cy = x0 + dx / 2, y0 + dy / 2
    d = {"E": (1, 0), "N": (0, 1), "W": (-1, 0), "S": (0, -1)}.get(facing, (1, 0))
    # rotation about centre: geometry centred on placement origin
    w, h = (dx, dy) if d[0] != 0 else (dy, dx)
    el = f.create_entity(cls, GlobalId=gid(), Name=name, ObjectPlacement=lp(cx, cy, z0, SP, d),
                         Representation=box_rep(w, h, dz))
    if ptype: el.PredefinedType = ptype
    if otype: el.ObjectType = otype
    if props: psets(el, props)
    contained.append(el)
    return el

# floor slab / access floor
add("IfcSlab", "Access floor", 0, 0, -FLOOR_DEPTH, ROOM_X, ROOM_Y, FLOOR_DEPTH, "FLOOR",
    props={"Pset_DCM_AccessFloor": {"TileSize": TILE, "PlenumDepth": FLOOR_DEPTH}})
# columns - full clear height (floor slab underside to ceiling)
cols = []
gx = [GRID_OFF + i * GRID for i in range(4)]
for i, x in enumerate(gx):
    for j, y in enumerate(gx):
        cols.append((x - COL / 2, y - COL / 2))
        add("IfcColumn", "C-%s%d" % ("ABCD"[i], j + 1), x - COL / 2, y - COL / 2, -FLOOR_DEPTH, COL, COL, CEIL + FLOOR_DEPTH,
            "COLUMN", props={"Pset_DCM_Column": {"GridX": x, "GridY": y}})
# racks
rows = []
n = 0
for r, (y0, face) in enumerate(ROW_Y):
    cnt = RACKS_PER_ROW - (1 if r >= 4 else 0)   # 6 rows -> 94 cabinets
    for k in range(cnt):
        n += 1
        add("IfcFurniture", "R%02d-%02d" % (r + 1, k + 1), RACK_X0 + k * RACK_W, y0, 0, RACK_W, RACK_D, RACK_H,
            "USERDEFINED", "Rack", {"Pset_DCM_Rack": {"Row": "R%02d" % (r + 1), "Facing": face, "Height": RACK_H}}, face)
    rows.append((RACK_X0, RACK_X0 + cnt * RACK_W, y0 + RACK_D / 2))
# CRAHs on west and east walls, PDUs at east end of rows
crahs = []
for i, y in enumerate([3000, 9600, 16800, 21000]):
    add("IfcUnitaryEquipment", "CRAH-W%d" % (i + 1), 200, y, 0, 900, 2400, 2000, "AIRHANDLER",
        props={"Pset_DCM_CRAH": {"Tag": "CRAH-W%d" % (i + 1)}}, facing="E")
    crahs.append((650, y + 1200))
pdus = []
for i, (_, x1, yc) in enumerate(rows):
    add("IfcElectricDistributionBoard", "PDU-%d" % (i + 1), 24600, yc - 400, 0, 800, 800, 1900, "USERDEFINED",
        "PDU", {"Pset_DCM_PDU": {"Tag": "PDU-%d" % (i + 1), "DedicatedSpaceAbove": 1800.0}})
    pdus.append((24600, yc - 400, 24600 + 800, yc + 400, 1900))
# sprinklers 13 x 8 = 104 heads, deflector at DEFLECTOR
heads = []
for i in range(13):
    for j in range(8):
        x, y = 1050 + i * 2075, 1500 + j * 3000
        heads.append((x, y))
        add("IfcFireSuppressionTerminal", "SPK-%03d" % len(heads), x - 40, y - 40, DEFLECTOR, 80, 80, 150,
            "SPRINKLER", props={"Pset_DCM_Sprinkler": {"DeflectorElevation": DEFLECTOR}})

# ---------------- routing ----------------
seglog = {"tray": [], "bus": [], "chw": []}
def seg(svc, p, q):
    (x1, y1, z1), (x2, y2, z2) = p, q
    L = abs(x2 - x1) + abs(y2 - y1) + abs(z2 - z1)
    if L < 1: return
    if svc == "tray": w, h, cls, pt, ot = TRAY_W, TRAY_H, "IfcCableCarrierSegment", "CABLETRAYSEGMENT", None
    elif svc == "bus": w, h, cls, pt, ot = BUS_W, BUS_H, "IfcCableSegment", "BUSBARSEGMENT", None
    else: w = h = PIPE_D + 2 * INSUL; cls, pt, ot = "IfcPipeSegment", "RIGIDSEGMENT", None
    zc = {"tray": TRAY_Z + TRAY_H / 2, "bus": BUS_Z + BUS_H / 2, "chw": CHW_ZC}[svc]
    nm = "%s-%03d" % (svc.upper(), len(seglog[svc]) + 1)
    if abs(z2 - z1) > 1:   # vertical drop / riser
        el = add(cls, nm, x1 - w / 2, y1 - h / 2, min(z1, z2), w, h, abs(z2 - z1), pt)
    elif abs(x2 - x1) > 1:
        el = add(cls, nm, min(x1, x2), y1 - w / 2, zc - h / 2, abs(x2 - x1), w, h, pt)
    else:
        el = add(cls, nm, x1 - w / 2, min(y1, y2), zc - h / 2, w, abs(y2 - y1), h, pt)
    psets(el, {"Pset_DCM_Service": {"Service": svc, "Length": L, "Zone": "OVERHEAD" if min(z1, z2) >= 0 else "UNDERFLOOR",
                                    "BottomAFF": zc - h / 2 if abs(z2 - z1) <= 1 else min(z1, z2)}})
    seglog[svc].append((p, q, L))

for svc in ("tray", "bus", "chw"):
    zc = {"tray": TRAY_Z + TRAY_H / 2, "bus": BUS_Z + BUS_H / 2, "chw": CHW_ZC}[svc]
    sx = SPINE_X[svc]
    ys = [yc for _, _, yc in rows]
    y_lo = min(ys + ([c[1] for c in crahs] if svc == "chw" else []))
    y_hi = max(ys + ([c[1] for c in crahs] if svc == "chw" else []))
    # entry: west wall at y = 600 (ASSUMED - M-101/E-101 entry not read)
    seg(svc, (0, 600, zc), (sx, 600, zc))
    seg(svc, (sx, 600, zc), (sx, y_hi, zc))
    for x0, x1, yc in rows:
        seg(svc, (sx, yc, zc), (x1 if svc != "chw" else x1 - 300, yc, zc))
    if svc == "chw":
        for cx, cy in crahs:
            if all(abs(cy - yc) > 1 for yc in ys):
                seg(svc, (sx, cy, zc), (cx + 600, cy, zc))

f.createIfcRelContainedInSpatialStructure(gid(), None, None, None, contained, stor)
f.write(OUT)

# reconciliation / diagnostics side file
diag = {
    "status": "FIRST ISSUE v0.1 - layout values PROVISIONAL (drawing sheets not machine-read)",
    "notes": [
        {"note": "A-301 min clear height 2600 mm", "applied": "lowest service (tray) bottom at 2620 AFF"},
        {"note": "F-101 460 mm clear below deflector (+450 mm NFPA obstruction zone)", "applied": "deflector assumed 3600 AFF; highest service top 3140 AFF (460 mm clear)"},
        {"note": "A-602 tray/busway 300 mm separation", "applied": "vertical gap tray top 2720 -> busway bottom 3040 = 320 mm"},
        {"note": "M-101 25.4 mm insulation", "applied": "pipe solid modelled at OD 100 + 2x25.4 = 150.8 mm"},
        {"note": "E-101 PDU 1800 mm dedicated space", "applied": "CHW branches end 300 mm before row end; PDUs at x>=24600, no CHW above"},
        {"note": "E-101 busway support 1500 mm max", "applied": "NOT YET - supports not modelled (open)"},
        {"note": "Containment roofs / heads beneath", "applied": "NOT YET - containment not modelled (open)"},
    ],
    "length_split_mm": {k: {"overhead": sum(L for _, _, L in v), "underfloor": 0.0} for k, v in seglog.items()},
}
with open(os.path.join(os.path.dirname(os.path.abspath(OUT)), "reconciliation.json"), "w") as fh:
    json.dump(diag, fh, indent=1)
