# Extruda Plan Format (EPF)

An open JSON format for architectural drawings of buildings: storeys, walls, doors and windows,
rooms, stairs, furniture, finishes, annotation and sheet set-up, in metres, with stable ids,
versioning rules and room for extensions.

Home: <https://github.com/Extruda-AI/extruda-plan-format>. Each version's schema is also served at
its own `$id`, `https://extruda.ai/schemas/plan/<version>/extruda-plan.schema.json`. Nothing here
depends on Extruda's software: the reader is the Python standard library only.

| | |
|---|---|
| [SPEC.md](SPEC.md) | the specification: what a drawing is, frames and units, versioning and compatibility promises |
| [TYPES.md](TYPES.md) | every type and field (generated) |
| [CHANGELOG.md](CHANGELOG.md) | what each version added (generated) |
| `schema/<version>/extruda-plan.schema.json` | the JSON Schema (2020-12) of each version, never changed once published |
| [reader/epf_reader.py](reader/epf_reader.py) | a reference reader and validator, Python standard library only |
| [examples/](examples/) | a one-room studio, a two-storey house, and a document using every forward-compatibility rule |

## Validate a file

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

Any JSON Schema 2020-12 validator can check the shape too; the reference reader adds the rules a
schema cannot state (SPEC.md section 10).

## Where this comes from

The schema, `TYPES.md` and `CHANGELOG.md` are generated from the models Extruda itself reads and
writes EPF with, so they describe exactly what Extruda produces. Every change ships as a new
version, and a published `schema/<version>/` directory is never changed afterwards. Questions,
mistakes in the spec and requests for fields are welcome as issues on the repository above.

## Licence

The spec, docs and examples are CC-BY-4.0. The schema and reader are Apache-2.0.
See [LICENSING.md](LICENSING.md).
