# SPDX-License-Identifier: Apache-2.0
# Copyright (c) Extruda. Part of the Extruda Plan Format; see ../LICENSING.md.
"""Reference reader and validator for the Extruda Plan Format (EPF).

    python epf_reader.py plan.eplan.json [more.eplan.json ...]

prints every problem it finds and exits 1 if any is an error, 0 otherwise.

    from epf_reader import read, validate
    doc = read("plan.eplan.json")          # a plain dict; raises EPFError if the file is not valid EPF
    problems = validate(doc)               # or: every problem, errors and warnings, without raising

WHY THIS FILE EXISTS. EPF is meant to be read and written by tools that are not Extruda. The
normative definition is SPEC.md plus the JSON Schema under ../schema/<version>/; this reader shows
what "reading EPF correctly" means in about four hundred lines that anyone can port. It therefore
depends on NOTHING but the Python standard library (3.9+): no Extruda code, no pydantic, not even
the `jsonschema` package. It carries its own small JSON Schema checker, limited to the keywords the
published schema uses (listed in `_check`); anything else in a schema is ignored, never guessed at.

WHAT IT CHECKS, in the order SPEC.md gives them:
  1. the header: `format` is "extruda.plan", `version` is semver, and its MAJOR is one this reader
     understands (SPEC.md section 3: a reader MUST refuse a higher major rather than misread it);
  2. the document against the schema of its own version when that schema is bundled, else against
     the newest bundled schema of the same major (a minor is additive, so a newer document still
     passes an older schema: unknown fields are allowed everywhere);
  3. what a schema cannot say: ids unique within a storey, every reference (an opening's wall, a
     curved wall's segments) naming an element that exists, polygons written open, an opening
     that falls inside its wall.

It does not convert, repair or reframe anything. A document it accepts is handed back as parsed.
"""
from __future__ import annotations

import json
import math
import pathlib
import re
import sys
from dataclasses import dataclass
from typing import Any, Iterable, Union

FORMAT_ID = "extruda.plan"
#: The newest major version this reader understands. A document with a higher major is refused.
SUPPORTED_MAJOR = 1

_SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
_SCHEMA_DIR = pathlib.Path(__file__).resolve().parent.parent / "schema"
_SCHEMA_FILE = "extruda-plan.schema.json"

#: Every list on a storey whose elements carry an `id`. SPEC.md section 4: ids are unique across
#: all of them together, within the storey.
LEVEL_COLLECTIONS = (
    "walls", "openings", "rooms", "fixtures", "columns", "dimensions", "railings", "lights", "notes",
    "construction_lines", "curves", "loose_openings", "scan_frames", "linework", "underlays",
    "block_refs", "view_marks", "solids",
)


class EPFError(ValueError):
    """The input is not a valid EPF document. `problems` lists why."""

    def __init__(self, problems: list["Problem"]):
        self.problems = problems
        errors = [p for p in problems if p.severity == "error"]
        super().__init__("; ".join(str(p) for p in errors[:5])
                         + (f" (+{len(errors) - 5} more)" if len(errors) > 5 else ""))


@dataclass(frozen=True)
class Problem:
    """One finding. `path` is a JSON-pointer-like location ("levels[0].walls[3].thickness_m")."""

    path: str
    message: str
    severity: str = "error"   # "error": not valid EPF. "warning": valid, but a reader should look.

    def __str__(self) -> str:
        return f"{self.severity}: {self.path or '(document)'}: {self.message}"


Source = Union[str, bytes, pathlib.Path, dict]


# ── loading ────────────────────────────────────────────────────────────────────────────────────

def _reject_constant(name: str) -> Any:
    # json.loads accepts NaN / Infinity by default; they are not JSON (RFC 8259) and not EPF.
    raise ValueError(f"{name} is not a JSON number")


def load(source: Source) -> dict:
    """Parse an EPF document from a path, JSON text, bytes, or an already-parsed dict. No checks
    beyond "it is a JSON object"; see `validate` and `read`."""
    if isinstance(source, dict):
        return source
    if isinstance(source, pathlib.Path) or (isinstance(source, str) and not source.lstrip().startswith("{")):
        source = pathlib.Path(source).read_bytes()
    if isinstance(source, bytes):
        source = source.decode("utf-8-sig")
    doc = json.loads(source, parse_constant=_reject_constant)
    if not isinstance(doc, dict):
        raise EPFError([Problem("", "an EPF document is a JSON object")])
    return doc


# ── 1. header ──────────────────────────────────────────────────────────────────────────────────

def parse_version(version: Any) -> tuple[int, int, int] | None:
    if not isinstance(version, str):
        return None
    m = _SEMVER.match(version)
    return (int(m[1]), int(m[2]), int(m[3])) if m else None


def check_header(doc: dict) -> list[Problem]:
    out: list[Problem] = []
    if doc.get("format") != FORMAT_ID:
        out.append(Problem("format", f"must be {FORMAT_ID!r}, got {doc.get('format')!r}"))
    v = parse_version(doc.get("version"))
    if v is None:
        out.append(Problem("version", f"must be a semantic version MAJOR.MINOR.PATCH, got {doc.get('version')!r}"))
    elif v[0] > SUPPORTED_MAJOR:
        out.append(Problem("version", f"major version {v[0]} is newer than this reader understands "
                                      f"({SUPPORTED_MAJOR}); refusing rather than misreading it"))
    elif v[0] < 1:
        out.append(Problem("version", "major version 0 was never published"))
    return out


# ── 2. schema ──────────────────────────────────────────────────────────────────────────────────

def bundled_versions() -> list[tuple[int, int, int]]:
    """The schema versions shipped beside this reader, oldest first."""
    if not _SCHEMA_DIR.is_dir():
        return []
    found = [parse_version(p.name) for p in _SCHEMA_DIR.iterdir() if (p / _SCHEMA_FILE).is_file()]
    return sorted(v for v in found if v is not None)


def bundled_schema(version: str | None = None) -> dict:
    """The bundled schema for `version`, or else the newest bundled one of the same major (the
    newest of all when `version` is None or not semver). Raises FileNotFoundError when none fits."""
    versions = bundled_versions()
    want = parse_version(version) if version else None
    if want is not None:
        if want in versions:
            pick = want
        else:
            same_major = [v for v in versions if v[0] == want[0]]
            if not same_major:
                raise FileNotFoundError(f"no bundled EPF schema for major version {want[0]}")
            pick = same_major[-1]
    elif versions:
        pick = versions[-1]
    else:
        raise FileNotFoundError(f"no EPF schema found under {_SCHEMA_DIR}")
    path = _SCHEMA_DIR / ".".join(map(str, pick)) / _SCHEMA_FILE
    return json.loads(path.read_text(encoding="utf-8"))


_TYPES = {
    "object": lambda x: isinstance(x, dict),
    "array": lambda x: isinstance(x, list),
    "string": lambda x: isinstance(x, str),
    "boolean": lambda x: isinstance(x, bool),
    "null": lambda x: x is None,
    # bool is an int in Python and never a number in JSON
    "number": lambda x: isinstance(x, (int, float)) and not isinstance(x, bool),
    "integer": lambda x: (isinstance(x, int) and not isinstance(x, bool))
                         or (isinstance(x, float) and x.is_integer()),
}


def _resolve(root: dict, ref: str) -> dict:
    if not ref.startswith("#/"):
        raise ValueError(f"only local $ref is supported, got {ref!r}")
    node: Any = root
    for part in ref[2:].split("/"):
        node = node[part.replace("~1", "/").replace("~0", "~")]
    return node


def _check(value: Any, schema: Any, root: dict, path: str, out: list[Problem]) -> None:
    """The keywords the published EPF schema uses: $ref, type, properties, required,
    additionalProperties, items, prefixItems, minItems, maxItems, anyOf, oneOf, allOf, enum, const,
    minimum, maximum, exclusiveMinimum, exclusiveMaximum, minLength, maxLength, pattern.
    Annotations (title, description, default, examples) are ignored, as JSON Schema says."""
    if schema is True or schema is None:
        return
    if schema is False:
        out.append(Problem(path, "no value is allowed here"))
        return
    if "$ref" in schema:
        _check(value, _resolve(root, schema["$ref"]), root, path, out)
    t = schema.get("type")
    if t is not None:
        kinds = t if isinstance(t, list) else [t]
        if not any(_TYPES[k](value) for k in kinds):
            out.append(Problem(path, f"must be {' or '.join(kinds)}, got {type(value).__name__}"))
            return
    for key in ("anyOf", "oneOf"):
        if key in schema:
            hits = 0
            for sub in schema[key]:
                trial: list[Problem] = []
                _check(value, sub, root, path, trial)
                hits += not trial
            if hits == 0 or (key == "oneOf" and hits > 1):
                out.append(Problem(path, f"matches {hits} of the allowed shapes ({key})"))
    for sub in schema.get("allOf", ()):
        _check(value, sub, root, path, out)
    if "enum" in schema and value not in schema["enum"]:
        out.append(Problem(path, f"must be one of {schema['enum']}"))
    if "const" in schema and value != schema["const"]:
        out.append(Problem(path, f"must be {schema['const']!r}"))
    if _TYPES["number"](value):
        if "minimum" in schema and value < schema["minimum"]:
            out.append(Problem(path, f"must be >= {schema['minimum']}"))
        if "maximum" in schema and value > schema["maximum"]:
            out.append(Problem(path, f"must be <= {schema['maximum']}"))
        if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
            out.append(Problem(path, f"must be > {schema['exclusiveMinimum']}"))
        if "exclusiveMaximum" in schema and value >= schema["exclusiveMaximum"]:
            out.append(Problem(path, f"must be < {schema['exclusiveMaximum']}"))
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            out.append(Problem(path, f"must be at least {schema['minLength']} characters"))
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            out.append(Problem(path, f"must be at most {schema['maxLength']} characters"))
        if "pattern" in schema and not re.search(schema["pattern"], value):
            out.append(Problem(path, f"must match {schema['pattern']!r}"))
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            out.append(Problem(path, f"must have at least {schema['minItems']} items"))
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            out.append(Problem(path, f"must have at most {schema['maxItems']} items"))
        prefix = schema.get("prefixItems", [])
        for i, (item, sub) in enumerate(zip(value, prefix)):
            _check(item, sub, root, f"{path}[{i}]", out)
        if "items" in schema:
            for i in range(len(prefix), len(value)):
                _check(value[i], schema["items"], root, f"{path}[{i}]", out)
    if isinstance(value, dict):
        for name in schema.get("required", ()):
            if name not in value:
                out.append(Problem(_join(path, name), "is required"))
        props = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        for name, item in value.items():
            if name in props:
                _check(item, props[name], root, _join(path, name), out)
            else:
                _check(item, extra, root, _join(path, name), out)


def _join(path: str, name: str) -> str:
    return f"{path}.{name}" if path else name


def check_schema(doc: dict, schema: dict | None = None) -> list[Problem]:
    out: list[Problem] = []
    if schema is None:
        try:
            schema = bundled_schema(doc.get("version") if isinstance(doc.get("version"), str) else None)
        except FileNotFoundError as e:
            return [Problem("", f"cannot check the schema: {e}", "warning")]
    _check(doc, schema, schema, "", out)
    return out


# ── 3. what the schema cannot say ──────────────────────────────────────────────────────────────

def _xy(p: Any) -> tuple[float, float] | None:
    if isinstance(p, dict) and _TYPES["number"](p.get("x")) and _TYPES["number"](p.get("y")):
        return float(p["x"]), float(p["y"])
    return None


def _length(polyline: Iterable[Any]) -> float:
    pts = [q for q in (_xy(p) for p in polyline) if q is not None]
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def check_references(doc: dict) -> list[Problem]:
    out: list[Problem] = []
    levels = doc.get("levels") if isinstance(doc.get("levels"), list) else []
    seen_levels: set[Any] = set()
    for li, lv in enumerate(levels):
        if not isinstance(lv, dict):
            continue
        lp = f"levels[{li}]"
        if lv.get("id") in seen_levels:
            out.append(Problem(f"{lp}.id", f"storey id {lv.get('id')!r} is used twice"))
        seen_levels.add(lv.get("id"))
        ids: dict[str, str] = {}
        for coll in LEVEL_COLLECTIONS:
            for i, el in enumerate(lv.get(coll) or []):
                if isinstance(el, dict) and isinstance(el.get("id"), str):
                    where = f"{lp}.{coll}[{i}]"
                    if el["id"] in ids:
                        out.append(Problem(f"{where}.id", f"id {el['id']!r} is already used by {ids[el['id']]}"))
                    else:
                        ids[el["id"]] = where
        walls = {w["id"]: w for w in lv.get("walls") or [] if isinstance(w, dict) and isinstance(w.get("id"), str)}
        for i, op in enumerate(lv.get("openings") or []):
            if not isinstance(op, dict):
                continue
            where = f"{lp}.openings[{i}]"
            wall = walls.get(op.get("wall_id"))
            if wall is None:
                out.append(Problem(f"{where}.wall_id", f"names no wall on this storey ({op.get('wall_id')!r})"))
                continue
            length = _length(wall.get("polyline") or [])
            pos = op.get("position_m")
            half = (op.get("width_m") or 0) / 2 if _TYPES["number"](op.get("width_m")) else 0
            if _TYPES["number"](pos) and (pos + half < 0 or pos - half > length + 1e-6):
                out.append(Problem(f"{where}.position_m",
                                   f"{pos} m lies outside its wall ({length:.3f} m long)", "warning"))
        for i, cv in enumerate(lv.get("curves") or []):
            if isinstance(cv, dict):
                for wid in cv.get("wall_ids") or []:
                    if wid not in walls:
                        out.append(Problem(f"{lp}.curves[{i}].wall_ids",
                                           f"names no wall on this storey ({wid!r}); the arc has nothing to stand for", "warning"))
        polygons = [(f"{lp}.floor_polygon", lv.get("floor_polygon"))]
        polygons += [(f"{lp}.rooms[{i}].polygon", r.get("polygon"))
                     for i, r in enumerate(lv.get("rooms") or []) if isinstance(r, dict)]
        for where, poly in polygons:
            pts = [_xy(p) for p in poly or []]
            if len(pts) >= 2 and pts[0] is not None and pts[0] == pts[-1]:
                out.append(Problem(where, "is written closed (last point repeats the first); "
                                          "EPF polygons are open", "warning"))
            if 0 < len(pts) < 3:
                out.append(Problem(where, f"has {len(pts)} points; a polygon needs 3", "warning"))
    return out


# ── the whole check ────────────────────────────────────────────────────────────────────────────

def validate(source: Source, schema: dict | None = None) -> list[Problem]:
    """Every problem with the document: header, schema, references. Empty = valid and clean."""
    doc = load(source)
    header = check_header(doc)
    if any(p.path == "version" for p in header):
        return header   # a document we may not understand is not read any further
    return header + check_schema(doc, schema) + check_references(doc)


def read(source: Source, schema: dict | None = None) -> dict:
    """The document as a plain dict, or EPFError listing why it is not valid EPF. Warnings do not
    raise; call `validate` to see them."""
    doc = load(source)
    problems = validate(doc, schema)
    if any(p.severity == "error" for p in problems):
        raise EPFError(problems)
    return doc


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print(__doc__.split("\n\n")[1])
        return 2
    failed = False
    for name in args:
        try:
            problems = validate(pathlib.Path(name))
        except (OSError, ValueError) as e:   # unreadable, not JSON, not an object
            problems = [Problem("", str(e))]
        errors = sum(p.severity == "error" for p in problems)
        failed |= errors > 0
        print(f"{name}: {'INVALID' if errors else 'ok'} ({errors} errors, {len(problems) - errors} warnings)")
        for p in problems:
            print(f"  {p}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
