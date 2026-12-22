# Extruda Plan Format (EPF)

**An open JSON format for floor plans and architectural drawings.**

EPF stores one drawing of a building in a single JSON file: its storeys, walls, doors and windows,
rooms, stairs, furniture, finishes, annotation and sheet set-up. Everything is in metres, every
element has a stable id, and the format is versioned so that files written today stay readable.
The format is published by [Extruda](https://extruda.ai/?utm_source=github&utm_medium=referral&utm_campaign=epf_readme),
whose own drawings it describes. It is free to use: the spec is CC-BY-4.0, and the schema and
reader are Apache-2.0.

[Specification](SPEC.md) · [Every type and field](TYPES.md) · [Changelog](CHANGELOG.md) ·
[JSON Schema](schema/) · [Reference reader](reader/epf_reader.py) · [Examples](examples/)

| | |
|---|---|
| File extension | `.eplan.json` |
| Media type | `application/vnd.extruda.plan+json` |
| Schema | JSON Schema 2020-12, one folder per version, served at `https://extruda.ai/schemas/plan/<version>/extruda-plan.schema.json` |
| Units | metres; heights above each storey's floor |
| Compatibility | every version after 1.0.0 is additive: a reader for an older version reads a newer file |
| Licence | spec, docs and examples CC-BY-4.0; schema and reader Apache-2.0 ([details](LICENSING.md)) |

## What an EPF file looks like

A one-room studio with a door and a window, slightly shortened from
[examples/minimal.eplan.json](examples/minimal.eplan.json):

```json
{
  "format": "extruda.plan",
  "version": "1.51.0",
  "meta": { "units": "meters", "coordinate_system": "image: origin top-left, +x right, +y down, meters" },
  "levels": [{
    "id": "level_0", "name": "Ground Floor", "elevation_m": 0.0, "ceiling_height_m": 2.7,
    "walls": [
      { "id": "w_north", "type": "exterior", "thickness_m": 0.25, "height_m": 2.7,
        "polyline": [{ "x": 0.0, "y": 0.0 }, { "x": 6.0, "y": 0.0 }] }
    ],
    "openings": [
      { "id": "d_entry", "type": "door", "wall_id": "w_south", "position_m": 1.2,
        "width_m": 0.9, "height_m": 2.1, "hinge": "start", "swing": "left" }
    ],
    "rooms": [
      { "id": "r_studio", "type": "living", "name": "Studio", "area_m2": 27.0,
        "polygon": [{ "x": 0.0, "y": 0.0 }, { "x": 6.0, "y": 0.0 }, { "x": 6.0, "y": 4.5 }, { "x": 0.0, "y": 4.5 }] }
    ]
  }]
}
```

Walls are centrelines with a thickness. Doors and windows sit on a wall at a distance along it.
Rooms are polygons. A building with several storeys has one entry in `levels` per storey.

## Validate a file

With the reference reader, which needs only Python:

```bash
python reader/epf_reader.py examples/two-storey.eplan.json
```

```python
import sys; sys.path.insert(0, "reader")
from epf_reader import read, validate

doc = read("examples/minimal.eplan.json")       # a dict, or EPFError listing why the file is not EPF
for problem in validate(doc):                    # errors and warnings, without raising
    print(problem)
```

With any JSON Schema 2020-12 validator, for example Python's `jsonschema`:

```python
import json, jsonschema

doc = json.load(open("examples/minimal.eplan.json"))
schema = json.load(open(f"schema/{doc['version']}/extruda-plan.schema.json"))
jsonschema.Draft202012Validator(schema).validate(doc)
```

The schema checks the shape of a file. The reference reader also checks the rules a schema cannot
state, such as an opening's `wall_id` naming a wall that exists (SPEC.md section 10).

## Questions

### What is the Extruda Plan Format?

EPF is an open, versioned JSON format for architectural drawings of buildings. One file holds one
drawing: storeys, walls, openings, rooms, stairs, fixtures, finishes, annotation and sheets, in
metres, with stable ids. Its files end in `.eplan.json`.

### Who can use EPF?

Anyone, including in commercial software. The specification, docs and examples are licensed
CC-BY-4.0, so you may copy and adapt them as long as you credit Extruda. The JSON Schema and the
reference reader are Apache-2.0. Neither licence grants use of the Extruda name or logo
([LICENSING.md](LICENSING.md)).

### How is EPF different from IFC or DXF?

DXF stores lines and shapes: it can draw a wall, but it does not say that the lines are one.
IFC is a full building information model, large and hard to write by hand. EPF sits between them:
a drawing in terms an architect uses (a wall, a door on that wall, a room bounded by walls),
small enough to read, diff and generate as plain JSON, and exact enough to rebuild the plan in 2D
and 3D.

### How do I read or write EPF in my own tool?

Parse it as JSON and follow [SPEC.md](SPEC.md) for frames and units and [TYPES.md](TYPES.md) for
each field. Validate what you write against the schema of the version you target. A reader should
ignore fields it does not know: that is what lets a newer file open in an older tool.

### How are versions handled?

Each file says which version it follows (`"version": "1.51.0"`). Within a major version every
change is additive: a file valid under an older version stays valid under every newer one and
means the same thing, and a reader for an older version reads a newer file by ignoring what it
does not know. A published schema folder is never changed afterwards.
[CHANGELOG.md](CHANGELOG.md) lists what each version added, and how to read older files where a
version gave a meaning to something earlier versions left unstated.

### Can I store my own data in an EPF file?

Yes. Put it under a namespaced `ext` key on any object (SPEC.md section 7). Other readers keep it
or ignore it, and the file stays valid.

### How do I turn a floor plan image into a drawing?

[Extruda](https://extruda.ai/?utm_source=github&utm_medium=referral&utm_campaign=epf_readme) reads
a floor plan image, PDF or scan and turns it into an editable drawing, 3D model, renders, and CAD
and BIM files (DXF and IFC). EPF is the open form of those drawings.

## What is in this repository

| | |
|---|---|
| [SPEC.md](SPEC.md) | the specification: what a drawing is, frames and units, versioning and compatibility promises |
| [TYPES.md](TYPES.md) | every type and field, with its type, default and meaning (generated) |
| [CHANGELOG.md](CHANGELOG.md) | what each version added (generated) |
| [schema/](schema/) | the JSON Schema (2020-12) of each version, never changed once published |
| [reader/epf_reader.py](reader/epf_reader.py) | a reference reader and validator, Python standard library only |
| [examples/](examples/) | a one-room studio, a two-storey house, and a file using every forward-compatibility rule |

## Where this comes from

The schema, `TYPES.md` and `CHANGELOG.md` are generated from the models Extruda itself reads and
writes EPF with, so they describe exactly what Extruda produces. Every change ships as a new
version, and a published `schema/<version>/` folder is never changed afterwards. Questions,
mistakes in the spec and requests for fields are welcome as
[issues](https://github.com/Extruda-AI/extruda-plan-format/issues).

## About Extruda

[Extruda](https://extruda.ai/?utm_source=github&utm_medium=referral&utm_campaign=epf_readme) turns
any 2D floor plan into an editable drawing, 3D, client-ready tours, furnished renders and CAD and
BIM files (DXF and IFC).
[Try it free](https://app.extruda.ai/signup?utm_source=github&utm_medium=referral&utm_campaign=epf_readme).

## Licence

The spec, docs and examples are CC-BY-4.0. The schema and reader are Apache-2.0.
See [LICENSING.md](LICENSING.md).
