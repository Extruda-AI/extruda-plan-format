# Extruda Plan Format (EPF) specification

**Format version 1.52.0** · status: **published** ·
media type `application/vnd.extruda.plan+json` · file extension `.eplan.json`

EPF is a JSON file that holds one architectural drawing of a building: its storeys, walls, doors
and windows, rooms, stairs, furniture, finishes, annotation and sheet set-up. Extruda writes it and
reads it back without loss. This document says enough for anyone else to do the same.

| Part of the format | Where it is | Normative? |
|---|---|---|
| This document | `SPEC.md` | yes |
| The JSON Schema of each version | `schema/<version>/extruda-plan.schema.json` | yes, for shape and limits |
| Every type and field, with meanings | `TYPES.md` (generated from the schema and its source) | descriptive |
| What changed in each version | `CHANGELOG.md` (generated) | descriptive |
| A reference reader and validator | `reader/epf_reader.py` (Python standard library only) | informative |
| Example documents | `examples/*.eplan.json` | informative |

Where this document and the schema disagree on the shape of a value, the schema wins. Where they
disagree on meaning, this document wins. The key words MUST, MUST NOT, SHOULD, SHOULD NOT and MAY
are used as in RFC 2119.

---

## 1. What a drawing is

An EPF document is **one drawing**: everything a person designed about one building at one moment,
and nothing derived from it. Sheets, 3D models, renderings, tours, IFC and DXF files are all
*outputs* computed from a drawing; none of them are stored in it. Two consequences a writer must
respect:

- A document never holds a cached result (a rendered image, a mesh, a schedule's rows, an
  automatic dimension). A schedule on a sheet ([SheetTable](TYPES.md#sheettable)) is a place on
  the paper and a kind; its rows are read from the doors, windows and rooms whenever it is drawn.
- Everything a person chose is in the document: if a writer knows a value a person set, it writes
  it. Extruda tests this on every change by building a drawing with every field set and requiring
  that it survive a trip through EPF and back unchanged (section 11).

A drawing is a list of **storeys** (`levels`). Each storey holds its own elements: walls, the doors
and windows hosted in them, rooms, furniture, columns, stairs (as rooms of type `stairs` with their
shape), railings, lights, solids, and annotation (dimensions, notes, construction lines, linework,
block instances). The document root holds what belongs to the whole building: the scale and source
image it was read from, roofs, the site, wall types, user layers, sheets and the title block,
saved cameras and tour viewpoints.

## 2. Conformance

- A **conforming document** is UTF-8 JSON (RFC 8259) that satisfies the schema of the version it
  declares (or, for a newer minor than the reader knows, the newest schema of that major), and the
  rules of sections 3 to 9. `NaN` and `Infinity` are not JSON and MUST NOT appear.
- A **conforming reader** MUST: check the header (section 3) before anything else; refuse a higher
  major version; accept any minor version of a major it knows; keep unknown fields and `ext` data
  when it writes a document back (section 6); map unknown vocabulary values to the documented
  fallbacks (section 8) instead of failing.
- A **conforming writer** MUST write `format` and `version`, write only the coordinate frame of
  section 4, give every element an `id` unique within its storey, and SHOULD keep each element's
  `id` stable across exports of the same drawing so that diffs and edits line up.

The reference reader (`reader/epf_reader.py`) implements every MUST of a reader that can be checked
without drawing anything. `python reader/epf_reader.py file.eplan.json` reports every problem.

## 3. Versions and compatibility

Every document starts with

```json
{ "format": "extruda.plan", "version": "1.52.0", ... }
```

`format` is always `"extruda.plan"`. `version` is a semantic version, and these are the promises:

| Change | Bump | Promise |
|---|---|---|
| Wording, examples, no change to what a valid document is | **patch** `1.52.Z` | Nothing to do. |
| A new optional field, a new object type, a new vocabulary value, or a stated meaning given to something that had none | **minor** `1.Y.0` | **Additive only.** Every document valid under `1.Y` stays valid under `1.(Y+n)` and means the same thing. A reader for `1.Y` reads a `1.(Y+n)` document by ignoring what it does not know (and keeping it, section 6). A field is never removed, renamed, retyped or given a narrower range within a major. |
| Anything else | **major** `2.0.0` | A reader MUST refuse a document whose major version is higher than it understands, rather than misread it. |

One kind of minor change needs care from readers: a minor version MAY give a meaning to data an
older version left unstated, but MUST say, in the CHANGELOG, how a reader treats documents written
before it. EPF has done this twice. Through 1.2 `bounding_box` was carried in Extruda's internal
frame; from 1.3.0 it is in the document frame like every other point, so a reader reads the box
of a document older than 1.3.0 as written. Through 1.51 a drawing with no source image was written
+y up; from 1.52.0 it is +y down like every other (section 4), so a reader reads a document older
than 1.52.0 with no `source.image_height_px` as +y up.

**Schemas never change once published.** `schema/<version>/` is written once, when that version is
released, and is never edited afterwards. Its `$id` is
`https://extruda.ai/schemas/plan/<version>/extruda-plan.schema.json`. A reader may pin any of them.

Within a major, a reader that only knows an older schema still validates a newer document: every
object in the schema allows properties it does not list.

## 4. Units, frames and geometry

**Units.** All lengths are **metres**. Angles are **degrees**. Areas are square metres. Colours
are `"#rrggbb"` strings. Paper sizes on a sheet (text heights, viewport frames) are paper
millimetres and say so in their name (`_mm`).

**The document frame.** Every point is in one 2D frame, the drawing seen from above: origin at the
top-left of the drawing, **+x to the right, +y down**, in metres. A point is an object
`{"x": …, "y": …}` ([Vec2](TYPES.md#vec2)). `meta.coordinate_system` restates this in the file. A
direction is given in degrees from +x toward +y (so, in this frame, clockwise as seen on screen).

**Heights** are not in the frame: they are metres above the storey's floor (`height_m`,
`sill_height_m`, `z_m`), and a storey's floor is `elevation_m` above the building's datum.

**The source image.** A drawing read from a scanned plan records the image it was read from
(`source.image_width_px`, `source.image_height_px`) and its scale (`scale.pixels_per_meter`). A
point `(x, y)` is then the pixel `(x · ppm, y · ppm)` of that image. Writers whose own model has +y
up (Extruda's does) mirror about the image height `H = image_height_px / pixels_per_meter`:
`y_document = H − y_internal`, a direction is negated, and an arc's sense and a left/right
handedness swap.

**A drawing with no source image** (one sketched from scratch, or imported from another format)
has no page and no `H`. Such a document is still in the frame above, +y down, with its y mirrored
about 0 instead: `y_document = −y_internal`, and directions, arc senses and handedness change as
under any mirror. Its origin is the drawing's own, so its y values are mostly negative. A reader
needs to do nothing special: the orientation is right, and only the origin is arbitrary.

> **Before 1.52.0.** Extruda's writer through 1.51.0 did not mirror a drawing with no source image:
> it wrote its internal +y-up numbers under a `meta.coordinate_system` that says +y down. A
> document with `version` below 1.52.0 and no `source.image_height_px` is therefore drawn upside
> down if read as the header says. Read it with its y negated (Extruda's reader does this by
> version).

**Placing a storey on its page.** A sheet that prints several storeys side by side is read storey
by storey and the storeys are stacked. `Level.sheet_transform` records each storey's move
(`building = scale · sheet + (tx, ty)`). To lay a storey back on the page it was read from, do not
invert that record as written; after a resize of the whole plan it applies the resize twice. The
rule:

1. Let `H = source.image_height_px / scale.pixels_per_meter`, or `0` when either is absent.
2. Let `g` be how far the whole plan has been resized since it was read: `scale.resize_since_read`
   (from 1.33.0). When absent, take it from the storeys: a storey never moved on its page has
   `tx = 0` and `ty = H · (1 − scale)`, its `scale` is `g`, and every such storey has the same one.
3. A storey's place is then, with `c = scale / g`: `building = c · page + (tx, ty + H · (scale − c))`.
4. A storey cannot be placed, and a reader MUST NOT guess, when it has no `sheet_transform` and the
   document has more than one storey, or when `g` is neither written nor derivable. A document of
   one storey with no `sheet_transform` is the page itself.

**Shapes.**

- A **polygon** (a room's outline, a storey's floor) is an ordered list of points and is written
  **open**: the last point is not a repeat of the first.
- A **wall** is a **polyline** of two or more points along its centreline, with a `thickness_m`
  centred on it. One physical wall that turns a corner MAY be one polyline. Its two **sides** are
  named `a`, on your left walking from its first point to its last, seen from above, and `b`.
- A **door or window** ([Opening](TYPES.md#opening)) is hosted by a wall: `wall_id` names the wall
  and `position_m` is the distance of the opening's **centre** along the wall's polyline from its
  first point. `swing` (`left`/`right`) is the side the leaf opens into, named as the wall's sides;
  `hinge` (`start`/`end`) is the jamb nearer the wall's first or last point. A door or window
  placed off every wall is a [LooseOpening](TYPES.md#looseopening).
- A **room** is a polygon with a `type` and an optional `name`. Rooms that share one open space
  (an open kitchen, dining and living) carry the same `open_plan_group` and MAY share a polygon.
- A **stair** is a room of type `stairs`. Its shape and direction are fields on the room
  (`up_deg`, `stair_shape`, `stair_turn`, and for curved stairs `stair_sweep_deg`,
  `stair_inner_radius_m`, `stair_outer_radius_m`, `stair_center`). A stair that rises through
  several storeys appears as a stair room on each.

**Unrecorded is not zero.** A wall height (`Wall.height_m`) that is absent, `null` **or `0`** means
*not recorded*: the wall stands to its storey's `ceiling_height_m`. Many plans state no heights, and
readers that took `0` literally built flat walls. The same holds for any other measurement the
schema marks optional: absent means unknown, never zero, never a pass. In particular an absent
`dimension_verdict` is not a verdict, an absent `north_deg` means no north arrow is drawn, and an
absent `is_outdoor` is inferred from the room type (section 8).

## 5. Identity and references

- Every element on a storey has a string `id`, unique across **all** of that storey's element lists
  together (walls, openings, rooms, fixtures, columns, dimensions, railings, lights, notes,
  construction lines, curves, loose openings, scan frames, linework, underlays, block instances,
  view marks, solids). Storey ids are unique in the document.
- References are by id: an opening's `wall_id`, a fixture's `room_id`, a curve's `wall_ids`, a
  wall's `assembly` (a [WallAssembly](TYPES.md#wallassembly) at the root), a block instance's
  `block`, an annotation's `layer` (a [UserLayer](TYPES.md#userlayer)), a camera stop's
  `camera_id`.
- An opening whose `wall_id` names no wall on its storey is an error: there is nowhere to put it.
  A dangling reference of any other kind is a warning; the referring element is still drawn as
  well as it can be.

## 6. Unknown fields survive

Every object in EPF allows fields the reader does not know. A tool that edits an EPF document and
saves it as EPF MUST write every field it did not understand, unchanged, in the object it came in:
an old tool must never destroy a newer tool's data.

A tool that *imports* a document into a model of its own, and later exports from that model, keeps
only what its model holds. It SHOULD say so where it imports. Extruda is such a tool: its EPF
parser keeps unknown fields and `ext` data through a parse and a write, but importing a document
**as a drawing** keeps what a drawing holds (every core field of this version) and drops `ext`
data, fields from a newer minor, provenance, printed dimensions, and wall and opening types outside
the core sets (folded to the fallbacks of section 8; room types are kept as written).

## 7. Extensions

Every object has an `ext` map for data that is deliberately outside the core format:

```json
{ "id": "r1", "type": "kitchen", "polygon": [ … ],
  "ext": { "acme.energy": { "u_value_w_m2k": 0.28 }, "extruda.review": { "flagged": true } } }
```

Keys are namespaced by vendor or feature (reverse-DNS or a vendor prefix) so that two extensions
never collide; the `extruda.` prefix is reserved. Core data never lives under `ext`. When an
extension's field becomes core, it moves out of `ext` in a minor version and documents that kept it
under `ext` stay valid.

## 8. Vocabularies

`type` fields are **open**: a string with a documented core set, never a closed enum. A value
outside the core set is valid; a reader that cannot use it maps it to the fallback. The core sets
(`CHANGELOG.md` says when each value arrived):

- **Wall.type**: `exterior`, `interior`, `partition`, `railing`, `half_height`, `virtual`. Fallback `interior`.
- **Opening.type**: `door`, `door_swing`, `double_door`, `sliding_door`, `pocket_door`,
  `folding_door`, `opening` (a doorless gap), `window`, `window_floor_to_ceiling`, `french_door`,
  `bay_window`, `skylight`, `garage_door`. Fallback `door`.
- **Room.type**: `living`, `dining`, `kitchen`, `master_bedroom`, `bedroom`, `nursery`,
  `kids_room`, `bathroom`, `powder_room`, `hallway`, `entrance`, `stairs`, `elevator`, `terrace`,
  `balcony`, `garden`, `pool_area`, `storage`, `laundry`, `maids_room`, `study`, `office`,
  `meeting_room`, `classroom`, `retail_floor`, `restaurant_seating`, `assembly_hall`, `restroom`,
  `plant_room`, `guest_room`, `core`, `shaft`, `lift_lobby`, `retail_unit`, `closet`, `utility`,
  `garage`, `sauna`, `other`. Fallback `other`. When `is_outdoor` is absent, `terrace`, `balcony`,
  `garden` and `pool_area` are outdoor.
- **Roof.kind**: `flat`, `shed`, `gable`, `hip`. A reader that cannot build a kind builds no roof
  (it does not substitute another shape).
- **Roof.material**: `tile`, `slate`, `metal`, `shingle`, `membrane`, `gravel`. Fallback: the
  shape's default.
- **source** (provenance, every element): `mask`, `cv`, `ocr`, `llm`, `synthesized`, `user`,
  `imported`, `unknown`. Fallback `unknown`.

Other string fields with a fixed set of values (a door's `hinge`, a dimension's `kind`, a sheet's
`dim_units`…) list their values in `TYPES.md`. A reader drops a value outside such a set rather than
guessing, and treats the field as absent.

## 9. Provenance and confidence

Every geometric element MAY say where it came from (`source`, section 8) and how sure its writer is
(`confidence`, 0 to 1). A drawing read from an image by software and a drawing drawn by a person
are both valid EPF; provenance lets a tool show which parts were measured and which were inferred,
and decide what to trust. A reader that does not use provenance ignores it.

Annotation types ([Linework](TYPES.md#linework), [BlockDef](TYPES.md#blockdef),
[Note](TYPES.md#note), printed [Dimension](TYPES.md#dimension)s) say nothing about the building: a
reader MUST NOT derive walls, rooms, quantities or a model from them.

## 10. Checks beyond the schema

A JSON Schema cannot express everything above. A conforming reader SHOULD also check, and the
reference reader does:

| Check | Severity |
|---|---|
| `format` is `extruda.plan`, `version` is semver, major ≤ the reader's | error (stop reading) |
| ids unique within a storey (section 5), storey ids unique | error |
| every opening's `wall_id` names a wall on its storey | error |
| every curve's `wall_ids` name walls on its storey | warning |
| an opening's span (`position_m ± width_m / 2`) touches its wall | warning |
| polygons written open, with at least three points | warning |

## 11. How the format is kept honest

Three tests in Extruda's repository run on every change to the format:

1. **Nothing is lost.** A drawing is built with every field of every part set to a non-default
   value (by walking the model's types, so a field added tomorrow is in tomorrow's sample), written
   to EPF, read back, and compared field by field. The same drawing is also checked through the
   image frame of section 4, and Extruda's own written document is validated by the reference
   reader against the published schema.
2. **The schema is the code.** The schema file of the current version must equal the one generated
   from Extruda's models, and every field Extruda writes must be declared in it.
3. **The examples are valid.** Every file in `examples/` passes the reference reader, the
   `jsonschema` library and Extruda's own parser, and converts to a drawing.

## 12. Files and transport

- Media type `application/vnd.extruda.plan+json`; extension `.eplan.json`; encoding UTF-8 (a byte
  order mark is tolerated on read and never written).
- Writers SHOULD omit fields that hold their default and SHOULD NOT write `null` for an absent
  value; readers MUST accept both.
- Numbers are plain JSON numbers. Writers SHOULD NOT write more precision than they measured.

## 13. Licence

This specification and the examples are licensed under CC-BY-4.0. The JSON Schema and the
reference reader are licensed under Apache-2.0. Neither licence grants use of the names "Extruda"
or "Extruda Plan Format". See LICENSING.md.
