# EPF 1.52.0: every type and field

<!-- GENERATED from the models Extruda reads and writes this format with. Do not edit by hand: a change belongs in those models, and this page is regenerated from them. -->

The normative definitions are SPEC.md and the JSON Schema in `schema/1.52.0/extruda-plan.schema.json`. This page lists the same types for people.
Every object also has `ext` (a map of namespaced extension data, SPEC.md section 7) and may carry fields not listed here (SPEC.md section 6); neither is repeated below.

Lengths are metres, angles degrees, points are [Vec2](#vec2) in the document frame (SPEC.md section 4). "absent" means the field may be left out or written as `null`.

Types: [Plan](#plan), [BlockDef](#blockdef), [BlockRef](#blockref), [Brief](#brief), [CameraScene](#camerascene), [CameraStop](#camerastop), [Column](#column), [ConstructionLine](#constructionline), [Curve](#curve), [Daylight](#daylight), [Dimension](#dimension), [DimensionRef](#dimensionref), [Fixture](#fixture), [FixturePart](#fixturepart), [Level](#level), [Light](#light), [Linework](#linework), [LooseOpening](#looseopening), [MaterialParams](#materialparams), [Meta](#meta), [Note](#note), [NoteTag](#notetag), [Opening](#opening), [Railing](#railing), [Roof](#roof), [Room](#room), [Scale](#scale), [ScanFrame](#scanframe), [SeamGap](#seamgap), [Sheet](#sheet), [SheetSettings](#sheetsettings), [SheetTable](#sheettable), [SheetTransform](#sheettransform), [Site](#site), [Solid](#solid), [SourceImage](#sourceimage), [SpotHeight](#spotheight), [StudioCamera](#studiocamera), [TitleBlock](#titleblock), [TourLook](#tourlook), [TourViewpoint](#tourviewpoint), [Underlay](#underlay), [UserLayer](#userlayer), [Vec2](#vec2), [ViewMark](#viewmark), [Viewport](#viewport), [Wall](#wall), [WallAssembly](#wallassembly), [WallFace](#wallface), [WallLayer](#walllayer)

## Plan

The root Extruda Plan Format document.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `format` | string |  | `"extruda.plan"` |  |  |
| `version` | string |  | `"1.52.0"` |  |  |
| `meta` | [Meta](#meta) |  |  |  |  |
| `scale` | [Scale](#scale) or absent |  | `null` |  |  |
| `source` | [SourceImage](#sourceimage) or absent |  | `null` |  |  |
| `levels` | list of [Level](#level) |  |  |  |  |
| `bounding_box` | [number, number, number, number] or absent |  | `null` | items >= 4, items <= 4 | (min_x, min_y, max_x, max_y) in meters. Optional; derivable from geometry. |
| `total_area_m2` | number or absent |  | `null` | >= 0 |  |
| `warnings` | list of string |  |  |  | Non-fatal notes from whatever produced the plan (repair steps, assumptions). |
| `roofs` | list of [Roof](#roof) |  |  |  | The roofs the user designed (1.1.0). At most one today, over the top storey. |
| `cameras` | list of [StudioCamera](#studiocamera) |  |  |  | The Pro studio's saved cameras (1.25.0), in the order they were saved. |
| `camera_path` | list of [CameraStop](#camerastop) |  |  |  | The camera path through them (1.26.0), 2–12 stops; absent = none. |
| `tour_viewpoints` | list of [TourViewpoint](#tourviewpoint) |  |  |  | The places a person chose to stand in the 3D tour (1.41.0), in the order they were placed. |
| `confidence` | number or absent |  | `null` |  | Overall confidence in the plan, 0–1 as computed by its writer (distinct from ``scale.confidence``, which is the measurement's alone). Absent = not judged. |
| `repair_log` | list of string |  |  |  | What the writer changed to repair the geometry, in order. |
| `north_deg` | number or absent |  | `null` |  | Where true north points: degrees from +x toward +y in the document frame. Absent = unknown (and a reader must not draw a north arrow). ``north_source``: "compass" (measured) \| "user". |
| `north_source` | string or absent |  | `null` |  |  |
| `latitude_deg` | number or absent |  | `null` |  | The site's latitude, degrees, north positive (1.24.0). Absent = not said. Geographic, not in the document frame, so it is carried as it is. |
| `seeded_from` | string or absent |  | `null` |  | What the geometry was first made from: "roomplan" (a LiDAR scan) \| "plan" (read off a drawing) \| "sketch" (drawn by a person from nothing). Survives later edits. |
| `dimension_verdict` | string or absent |  | `null` |  | Whether the built rooms match the drawing's own printed dimensions: "accurate" \| "suspect" \| "inaccurate" \| "unauditable". Absent = never checked — never read it as a pass. |
| `sheet` | [SheetSettings](#sheetsettings) or absent |  | `null` |  |  |
| `tour_look` | [TourLook](#tourlook) or absent |  | `null` |  |  |
| `sheet_floor_plans` | integer or absent |  | `null` | >= 0 | How many floor plans the SHEET the plan was read from draws, counted from the sheet's ink alone. 0 = the counter declined to say; absent = not read from a sheet, or not recorded. More than ``len(levels)`` means the read joined floors the sheet draws separately. |
| `source_view` | string or absent |  | `null` |  | What kind of picture the plan was read from when it was not a flat plan: "3d_parallel" = a plan drawn as an isometric / dimetric 3D view, un-skewed before it was read; its pixel frame is the un-skewed picture's. Absent = a flat plan, or not recorded. Open vocabulary. |
| `site` | [Site](#site) or absent |  | `null` |  |  |
| `brief` | [Brief](#brief) or absent |  | `null` |  |  |
| `user_layers` | list of [UserLayer](#userlayer) |  |  |  | The layers a person named for annotation and linework, in the order they list them. |
| `wall_assemblies` | list of [WallAssembly](#wallassembly) |  |  |  | The drawing's wall types (see WallAssembly). |
| `blocks` | list of [BlockDef](#blockdef) |  |  |  | The blocks this plan's instances use (see BlockDef). |
| `sheets` | list of [Sheet](#sheet) |  |  |  | The sheets a person laid out, in issue order. Empty = one technical sheet per storey. |
| `title_block` | [TitleBlock](#titleblock) or absent |  | `null` |  |  |
| `cloud_since_rev` | integer or absent |  | `null` | >= 0 | The revision number this drawing's revision clouds and revision table compare it with. Absent = no comparison chosen. Meaningful only beside the revision history it numbers. |
| `daylight` | [Daylight](#daylight) or absent |  | `null` |  |  |
| `default_floor_material` | string or absent |  | `null` |  | The floor laid wherever no room's own floor reaches: a finish name (the same open vocabulary as ``Room.floor_material``) and a colour. Absent = not chosen. |
| `default_floor_color` | string or absent |  | `null` |  |  |

## BlockDef

A block (1.21.0): a symbol made of detail linework, defined once and placed by
``Level.block_refs``. Its ``linework`` is in the block's own frame: metres from its insertion
point, in the DOCUMENT's orientation (so +y is down in this format's image frame, and a
positive bulge turns from +x toward +y, as everywhere here). Annotation only.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `name` | string | yes |  |  |  |
| `linework` | list of [Linework](#linework) |  |  |  |  |

## BlockRef

One instance of a block on a storey (1.21.0): the block ``block`` (``Plan.blocks[].id``)
with its insertion point at ``at``, turned ``rotation_deg`` (degrees from +x toward +y in the
document frame), scaled uniformly by ``scale``, drawn on the user layer ``layer``.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `block` | string | yes |  |  |  |
| `at` | [Vec2](#vec2) | yes |  |  |  |
| `layer` | string |  | `""` |  |  |
| `rotation_deg` | number |  | `0.0` |  |  |
| `scale` | number |  | `1.0` |  |  |
| `source` | string |  | `"unknown"` |  |  |

## Brief

What the person wants built, in their own words (1.9.0): "3 bedrooms, 2 bathrooms, an open
kitchen-living". Free text, at most 2000 characters (``types.BRIEF_MAX``). A generator reads a
program from it; the drawing itself is never derived from the words alone.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `text` | string | yes |  |  |  |

## CameraScene

What was open, shut, lit and dark when a camera was saved (1.30.0). Ids, never places: a door
is its opening's `id`, a cabinet front `<fixture id>/<front key>` with the full key (`fx_3/base-drw1`), a lamp
its light's `id`. Every door and front is listed open or shut; a lamp in neither lamp list is
left as the document has it. An id the document no longer holds is ignored. View state only:
it never changes a door's hinge or a light's `enabled`.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `open` | list of string |  |  |  |  |
| `shut` | list of string |  |  |  |  |
| `lamps_on` | list of string |  |  |  |  |
| `lamps_off` | list of string |  |  |  |  |

## CameraStop

One stop on the camera path (1.26.0): a saved camera by id, the glide into it, the hold.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `camera_id` | string | yes |  |  |  |
| `move_s` | number |  | `3.0` |  |  |
| `hold_s` | number |  | `0.0` |  |  |

## Column

A structural column / pillar.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `center` | [Vec2](#vec2) | yes |  |  |  |
| `width_m` | number | yes |  | > 0 |  |
| `depth_m` | number | yes |  | > 0 |  |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `source` | string |  | `"unknown"` |  |  |

## ConstructionLine

A construction line or grid line placed on the sheet (1.2.0).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `start` | [Vec2](#vec2) | yes |  |  |  |
| `end` | [Vec2](#vec2) | yes |  |  |  |
| `infinite` | boolean |  | `true` |  | True: an endless line through the two points; False: the segment between them. |
| `grid_label` | string or absent |  | `null` |  | A structural grid's bubble label ("A", "3"). |
| `layer` | string or absent |  | `null` |  | 1.15.0: the user layer (``Plan.user_layers[].id``) the line is drawn on. Absent = the construction-line layer. |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `source` | string |  | `"unknown"` |  |  |

## Curve

A curved wall (1.2.0): the true arc that the straight walls ``wall_ids`` approximate, in
order. ``start_deg``/``end_deg`` are the angles of its first and last points about ``center``,
from +x toward +y in the document frame; ``ccw`` says it turns from +x toward +y between them.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `wall_ids` | list of string | yes |  |  |  |
| `center` | [Vec2](#vec2) | yes |  |  |  |
| `radius` | number | yes |  |  |  |
| `start_deg` | number | yes |  |  |  |
| `end_deg` | number | yes |  |  |  |
| `ccw` | boolean |  | `true` |  |  |
| `source` | string |  | `"unknown"` |  |  |

## Daylight

The light from outside a person chose to show the home in (1.43.0): a SOLAR hour (12 = the
sun at its highest; where the sun then stands follows from ``north_deg`` and ``latitude_deg``),
and whether a street light shines in after dark. Either may be absent.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `hour` | number or absent |  | `null` | >= 0, <= 24 |  |
| `street_light` | boolean or absent |  | `null` |  |  |

## Dimension

A dimension: either PRINTED on the drawing and read off it — the measured ground truth
behind scale — or PLACED on the sheet by a person (1.2.0).

The two are told apart by ``kind``: a placed dimension always states one, a printed one never
does. A reader imports placed dimensions into the drawing and keeps printed ones as evidence
only (an importer can re-derive or verify scale from them; nobody drew them on the sheet).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `text` | string or absent |  | `null` |  | The printed string, verbatim ("3,50 m", "12'-4\""). |
| `value_m` | number or absent |  | `null` | > 0 | The parsed length in meters. |
| `span` | list of [Vec2](#vec2) or absent |  | `null` |  | The two endpoints of the dimension's own run (its extent on the drawing), meters. |
| `source` | string |  | `"ocr"` |  |  |
| `confidence` | number or absent |  | `null` | >= 0, <= 1 |  |
| `kind` | string or absent |  | `null` |  | A placed dimension's style: "aligned" \| "linear_x" \| "linear_y" \| "angular" (1.2.0); "radial" \| "diameter" on a curved wall (1.16.0): the span runs centre -> arc, or across the circle through its centre. |
| `offset_m` | number or absent |  | `null` |  | How far the dimension line is set off its span, metres. |
| `vertex` | [Vec2](#vec2) or absent |  | `null` |  | An angular dimension's vertex. |
| `layer` | string or absent |  | `null` |  | 1.15.0: the user layer (``Plan.user_layers[].id``) a placed dimension is drawn on. Absent = the dimension layer. |
| `start_ref` | [DimensionRef](#dimensionref) or absent |  | `null` |  | 1.16.0: what each end of the span is attached to. Absent = a free end. |
| `end_ref` | [DimensionRef](#dimensionref) or absent |  | `null` |  |  |
| `measure` | string or absent |  | `null` |  | 1.16.0: what the attached ends measure to: "face" \| "opening"; absent = "centreline". |
| `chain` | string or absent |  | `null` |  | 1.16.0: the id shared by the dimensions of one chain (a continue or baseline string). |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |

## DimensionRef

What one end of a placed dimension is attached to (1.16.0), on the same storey.

``kind`` "wall": ``which`` "start" / "end" pins the end to that end of the wall; without it
the end sits ``along_m`` metres from the wall's start along its centreline. "opening":
``which`` is the jamb nearer the host wall's start / end. "curve": a curved wall, for a
radial or diameter dimension. ``face`` ("a" left of the wall's start->end, "b" right, the
convention a wall's faces use) is the wall face the point sits on when the dimension measures
to faces. ``detached``: the target is no longer in the plan; the dimension is kept where it
stood and a reader SHOULD show that it is detached rather than hide it.

A reader that does not re-aim dimensions can ignore this record entirely: the dimension's
``span`` is always the true position of its ends at the time the file was written.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `kind` | string | yes |  |  |  |
| `id` | string | yes |  |  |  |
| `which` | string or absent |  | `null` |  |  |
| `along_m` | number or absent |  | `null` |  |  |
| `face` | string or absent |  | `null` |  |  |
| `detached` | boolean |  | `false` |  |  |

## Fixture

A drawing annotation (toilet, sink, island, bed, sofa…). Documents intent; does
NOT alter wall/room geometry or the 3D extrusion.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `type` | string | yes |  |  | free string, e.g. "toilet", "sink", "kitchen_island", "bed", "sofa" |
| `x` | number | yes |  |  | Center, meters, image frame. |
| `y` | number | yes |  |  |  |
| `width_m` | number | yes |  | > 0 |  |
| `depth_m` | number | yes |  | > 0 |  |
| `rotation_deg` | number |  | `0.0` |  |  |
| `label` | string or absent |  | `null` |  |  |
| `room_id` | string or absent |  | `null` |  |  |
| `source` | string |  | `"unknown"` |  |  |
| `height_m` | number or absent |  | `null` |  | How tall it stands (1.2.0). Absent = a per-type default. |
| `z_m` | number or absent |  | `null` |  | Its underside's height above the floor (a wall cabinet, a mirror). Absent = the type's own. |
| `variant` | string or absent |  | `null` |  | A design of the type (e.g. a sofa's "l_shaped"). Absent = the plain type. |
| `door_style` | string or absent |  | `null` |  | How a cabinet's fronts are made: "slab", "shaker", "raised_panel", "inset", "beadboard", "louvered", "fluted", "glass", "handleless" (1.14.0). Absent = slab. |
| `part_materials` | list of [FixturePart](#fixturepart) |  |  |  | Materials of named parts of its 3D model (1.28.0). Empty = the model as made. |
| `fixture_color` | string or absent |  | `null` |  | Hex colour of the piece. |
| `fixture_finish` | string or absent |  | `null` |  | What the piece's body is made of (1.43.0): "fabric", "wool", "velvet", "leather", "oak_veneer", "walnut_veneer", "maple_veneer", "lacquer", "brushed_steel", "black_metal", "brass", "marble", "marble_black", "granite", "terrazzo", "concrete". Absent = the model's own. |
| `handle_finish` | string or absent |  | `null` |  | How a cabinet's handles are finished (1.48.0): "brass", "black", "chrome" or "stainless". Absent = the grey editor hardware. |
| `catalog_variant_id` | string or absent |  | `null` |  | A maker's catalogue SKU, and a pinned model in Extruda's library. |
| `asset_id` | string or absent |  | `null` |  |  |
| `scan_confidence` | string or absent |  | `null` |  | From a scan: the scanner's confidence ("high" \| "medium" \| "low"), how sure the reader is of ``type`` ("measured" \| "inferred" \| "uncertain"), and the scanner's own attribute words, verbatim (e.g. {"ChairType": "dining"}). Absent = not scanned. |
| `type_certainty` | string or absent |  | `null` |  |  |
| `scan_attributes` | map of string or absent |  | `null` |  |  |
| `freestyle` | boolean |  | `false` |  | A person placed it where the placement rules would not, and approved it. |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `host_wall_id` | string or absent |  | `null` |  | HUNG on a wall (1.45.0): the wall's ``id``, the face ("a" on your left walking the wall from its first point to its last, as ``WallFace.side``), and the distance of the piece's middle along the wall from its first point. ``x``/``y``/``rotation_deg`` are where that puts it, flush on the face. All three or none; absent = a piece placed by its own centre. |
| `host_side` | string or absent |  | `null` |  |  |
| `host_at_m` | number or absent |  | `null` |  |  |
| `artwork` | string or absent |  | `null` |  | The picture a hung piece shows, an id in Extruda's artwork catalogue (1.45.0), e.g. "sea_fog". Absent = none chosen. |

## FixturePart

How one part of a piece's 3D model renders (1.28.0). `part` is the name of one of the
model's own materials, as its author named it in the file. Each setting absent = the model's
own. Ranges as MaterialParams: roughness and metalness 0–1. A reader whose model has no
material of that name draws the piece unchanged.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `part` | string | yes |  |  |  |
| `tint` | string or absent |  | `null` |  | The part's colour ("#rrggbb"); it wins over the piece's `fixture_color` for this part. |
| `roughness` | number or absent |  | `null` |  |  |
| `metalness` | number or absent |  | `null` |  |  |

## Level

One storey. A plan has one or more.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `name` | string |  | `"Ground Floor"` |  |  |
| `elevation_m` | number |  | `0.0` |  |  |
| `ceiling_height_m` | number |  | `2.7` |  |  |
| `walls` | list of [Wall](#wall) |  |  |  |  |
| `openings` | list of [Opening](#opening) |  |  |  |  |
| `rooms` | list of [Room](#room) |  |  |  |  |
| `fixtures` | list of [Fixture](#fixture) |  |  |  |  |
| `columns` | list of [Column](#column) |  |  |  |  |
| `dimensions` | list of [Dimension](#dimension) |  |  |  |  |
| `floor_polygon` | list of [Vec2](#vec2) or absent |  | `null` |  | The storey's outer boundary (union of its rooms/walls), NOT closed. Optional. |
| `railings` | list of [Railing](#railing) |  |  |  | 1.2.0: the rest of what a storey holds. |
| `lights` | list of [Light](#light) |  |  |  |  |
| `notes` | list of [Note](#note) |  |  |  |  |
| `construction_lines` | list of [ConstructionLine](#constructionline) |  |  |  |  |
| `curves` | list of [Curve](#curve) |  |  |  |  |
| `loose_openings` | list of [LooseOpening](#looseopening) |  |  |  |  |
| `sheet_transform` | [SheetTransform](#sheettransform) or absent |  | `null` |  |  |
| `scan_frames` | list of [ScanFrame](#scanframe) |  |  |  | 1.5.0: the LiDAR capture sessions placed onto this storey. |
| `adopted_dims` | list of string |  |  |  | 1.16.0: the families of automatic dimensions a person adopted on this storey as stored, editable ones ("strings": the chained strings and overalls down the sheet's edges; "runs": the figure on each wall run). A renderer that derives such dimensions itself SHOULD NOT derive a family named here: the plan already holds those dimensions. |
| `linework` | list of [Linework](#linework) |  |  |  | 1.17.0: detail linework drawn on this storey's sheet. Annotation only (see Linework). |
| `underlays` | list of [Underlay](#underlay) |  |  |  | 1.19.0: the reference underlays laid under this storey to trace over. |
| `block_refs` | list of [BlockRef](#blockref) |  |  |  | 1.21.0: instances of the plan's blocks placed on this storey. |
| `view_marks` | list of [ViewMark](#viewmark) |  |  |  | 1.23.0: the elevation and section marks placed on this storey's plan. |
| `solids` | list of [Solid](#solid) |  |  |  | 1.29.0: the plain shapes modelled on this storey. |

## Light

A light fitting (1.2.0).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `x` | number | yes |  |  | Its position, metres, document frame. |
| `y` | number | yes |  |  |  |
| `type` | string | yes |  |  | "pendant" \| "chandelier" \| "recessed" \| "flush_mount" \| "track" \| "sconce" \| "floor_lamp" \| "spot" \| "led_strip" \| "picture_light" \| "table_lamp" (1.44.0). |
| `mount` | string |  | `"ceiling"` |  | "ceiling" \| "wall" \| "floor". |
| `style` | string or absent |  | `null` |  |  |
| `color` | string or absent |  | `null` |  | The fitting's body colour (hex). |
| `temperature` | string or absent |  | `null` |  | The light's tone: "warm" \| "neutral" \| "cool". |
| `drop_m` | number or absent |  | `null` |  | How far below the ceiling it hangs. |
| `room_id` | string or absent |  | `null` |  |  |
| `intensity` | number or absent |  | `null` |  | The Pro lighting settings: brightness, the light's own colour (hex), a spot's beam angle, whether it is switched on (absent = on), a chandelier's diameter. |
| `light_color` | string or absent |  | `null` |  |  |
| `beam_deg` | number or absent |  | `null` |  |  |
| `enabled` | boolean or absent |  | `null` |  |  |
| `diameter_m` | number or absent |  | `null` |  |  |
| `kelvin` | integer or absent |  | `null` | >= 1800, <= 6500 | The light's warmth in kelvin, 1800-6500 (1.43.0): 2700 a warm bulb, 5000 a cool tube. Overrides ``temperature``; ``light_color`` overrides both. Absent = the tone. |
| `mount_height_m` | number or absent |  | `null` |  | How high above its room's floor a wall or standing light is fixed, metres: a sconce's backplate, the top of the table a table lamp stands on (1.44.0). Absent = the type's own default (a wall light 1.9 m, a standing one on the floor). Not read for a ceiling mount, whose height is ``drop_m``. |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `source` | string |  | `"unknown"` |  |  |

## Linework

One piece of DETAIL LINEWORK (1.17.0): free drawing on the sheet, on a user layer.

ANNOTATION ONLY. It is what a person drew, never what the building is: a reader must not
derive rooms, walls, openings, quantities or a 3D model from it. (Extruda itself reads it
nowhere but the sheet and the DXF.)

``kind``: "polyline" (``points`` joined in order, closed when ``closed``), "circle"
(``points[0]`` is the centre, ``radius_m`` the radius), "region" (a closed outline filled with
``fill``: "solid" or a hatch) or "cloud" (a revision cloud round the closed polygon ``points``,
drawn as arcs about ``arc_m`` long bulging outward; the arcs are derived, not stored).

``bulges[i]`` curves the segment from ``points[i]`` to ``points[i+1]`` (the closing segment
included): DXF's bulge, the tangent of a quarter of the arc's sweep. Absent or 0 is straight.
Positive turns from +x toward +y IN THE DOCUMENT FRAME, as every angle here does, so in this
format's image frame (+y down) a positive bulge is clockwise on the page, and the sign is the
negation of the internal model's.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `kind` | string | yes |  |  | see LINEWORK_KINDS |
| `layer` | string |  | `""` |  | The user layer (``Plan.user_layers[].id``) it is drawn on; its colour, linetype and weight. Absent or "" only inside a block (1.21.0): the piece takes the layer of each instance. |
| `points` | list of [Vec2](#vec2) | yes |  | items >= 1 |  |
| `bulges` | list of number |  |  |  |  |
| `closed` | boolean |  | `false` |  |  |
| `radius_m` | number or absent |  | `null` |  |  |
| `fill` | string or absent |  | `null` |  | see LINEWORK_FILLS |
| `arc_m` | number or absent |  | `null` |  |  |
| `source` | string |  | `"unknown"` |  |  |

## LooseOpening

A door or window a person placed off every wall and approved (1.2.0). It is in no wall, so
nothing cuts a hole for it. ``at`` is the middle of its width; ``angle_deg`` the direction its
width runs, from +x toward +y in the document frame. ``hinge`` and ``swing`` as on Opening.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `type` | string | yes |  |  |  |
| `at` | [Vec2](#vec2) | yes |  |  |  |
| `angle_deg` | number | yes |  |  |  |
| `width_m` | number | yes |  |  |  |
| `height_m` | number | yes |  |  |  |
| `sill_height_m` | number | yes |  |  |  |
| `hinge` | string or absent |  | `null` |  |  |
| `swing` | string or absent |  | `null` |  |  |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `source` | string |  | `"unknown"` |  |  |

## MaterialParams

How one surface's material renders beyond what its finish names (1.2.0) — the 3D studio's
Pro sliders. Every field absent = the finish's own look. Ranges: roughness and metalness 0–1,
tiling 0.1–10, normal_strength 0–3; a reader drops a value outside its range rather than clamp
it.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `roughness` | number or absent |  | `null` |  |  |
| `metalness` | number or absent |  | `null` |  |  |
| `tiling` | number or absent |  | `null` |  |  |
| `normal_strength` | number or absent |  | `null` |  |  |
| `tint` | string or absent |  | `null` |  | A hex colour multiplied over the surface's photo ("#rrggbb"). |
| `texture` | string or absent |  | `null` |  | The workspace's own texture this surface wears, as a pin `wst:<id>` (1.19.0). The images are not in the document: a reader without them draws the finish. |

## Meta

Document-level metadata: who wrote it and the frame it's expressed in.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `generator` | string |  | `"extruda"` |  |  |
| `generator_version` | string or absent |  | `null` |  |  |
| `created_at` | string or absent |  | `null` |  | ISO-8601 timestamp; None when the writer had no clock (deterministic contexts). |
| `units` | string |  | `"meters"` |  |  |
| `coordinate_system` | string |  | `"image: origin top-left, +x right, +y down, meters"` |  | Self-describing statement of the coordinate frame (see module docs). |
| `notes` | string or absent |  | `null` |  | Free-text notes about the plan as a whole. |

## Note

A text note placed on the sheet (1.2.0).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `anchor` | [Vec2](#vec2) | yes |  |  |  |
| `text` | string | yes |  |  |  |
| `height_m` | number |  | `0.2` |  | Text height, metres on the plan. |
| `rotation_deg` | number |  | `0.0` |  | Degrees from +x toward +y in the document frame. |
| `leader` | [Vec2](#vec2) or absent |  | `null` |  | Where a leader line from the note points, if it has one. |
| `layer` | string or absent |  | `null` |  | 1.15.0: the user layer (``Plan.user_layers[].id``) the note is drawn on. Absent = the notes layer. |
| `height_mm` | number or absent |  | `null` | > 0 | 1.16.0: the text height in PAPER millimetres: the same size on the printed sheet at every scale. Absent, with ``by_style`` false: the note is sized by ``height_m``, in plan metres, as every note was before 1.16.0. When present, ``height_m`` still carries the model height that paper size came to when it was written, for a reader that knows only that field. |
| `by_style` | boolean |  | `false` |  | 1.16.0: the height is the plan's text style's (``sheet.text_mm``; 2.5 mm when the plan states none). ``height_mm``, when also present, wins. |
| `leader_path` | list of [Vec2](#vec2) |  |  |  | 1.16.0: the leader's bends, in order from the text toward ``leader``. |
| `tag` | [NoteTag](#notetag) or absent |  | `null` |  | 1.16.0: makes the note a tag (see NoteTag). |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `source` | string |  | `"unknown"` |  |  |

## NoteTag

Makes a note a TAG (1.16.0): its ``text`` is a template whose braces read fields off one
room or opening of the same storey when the note is drawn — ``{name}``, ``{area}``,
``{type}`` for ``kind`` "room"; ``{mark}``, ``{width}``, ``{height}``, ``{type}`` for
"opening". The values are never stored in the note. ``detached``: the target is no longer in
the plan; a reader SHOULD print "?" for each field and show that the tag is detached.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `kind` | string | yes |  |  |  |
| `id` | string | yes |  |  |  |
| `detached` | boolean |  | `false` |  |  |

## Opening

A door or window, hosted by a wall and located along it.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `type` | string |  | `"door"` |  | see OPENING_TYPES |
| `wall_id` | string | yes |  |  |  |
| `position_m` | number | yes |  | >= 0 | Distance from the host wall's FIRST polyline point, in meters, to the opening's near edge? No — to its CENTER. Writers place the center; width extends both ways. |
| `width_m` | number | yes |  | > 0 |  |
| `height_m` | number or absent |  | `null` |  |  |
| `sill_height_m` | number or absent |  | `null` |  | 0 for doors; typically ~0.9 for windows. None = unknown (renderer defaults by type). |
| `swing` | string or absent |  | `null` |  | The side of the wall a hinged leaf opens into: "left" \| "right" — the same sides as a WallFace's "a" \| "b" (your left / right walking the wall first point to last, seen from above). Since 1.2.0 these two values are the whole vocabulary; a reader keeps any other string a 1.0 document wrote but builds the door with no stated swing. |
| `shape` | string |  | `"rectangular"` |  | Head profile: "rectangular" \| "arched" \| "rounded". Fallback: rectangular. |
| `source` | string |  | `"unknown"` |  |  |
| `confidence` | number or absent |  | `null` | >= 0, <= 1 |  |
| `hinge` | string or absent |  | `null` |  | Which jamb a hinged leaf pivots on (1.2.0): "start" (the one nearer the wall's first point) \| "end". Absent = unstated, drawn hinged at the start. |
| `gap_encoded` | boolean |  | `false` |  | True when the wall was SPLIT at this opening (the gap itself is the opening; ``wall_id`` is the segment before it and ``position_m`` its length), so a builder must not cut it again. |
| `frame_style` | string or absent |  | `null` |  | Window: "fixed" \| "casement" \| "double_hung" \| "sliding" \| "awning" \| "bay" \| "grid" \| "arched"; door: "panel" \| "flush" \| "glazed" \| "louvered" \| "barn". Hex colours for the frame and (doors) the leaf. |
| `frame_color` | string or absent |  | `null` |  |  |
| `panel_color` | string or absent |  | `null` |  |  |
| `scan_confidence` | string or absent |  | `null` |  | A scanner's confidence in the surface ("high" \| "medium" \| "low"), and how sure the reader is of ``type``: "measured" \| "inferred" \| "uncertain". Absent = not scanned. |
| `type_certainty` | string or absent |  | `null` |  |  |
| `freestyle` | boolean |  | `false` |  | A person placed it where the placement rules would not, and approved it. |
| `locked` | boolean |  | `false` |  | Pinned where it stands on its wall (1.18.0); it is in whatever group its wall is in. |

## Railing

A railing or guard (balcony, stair) as a polyline (1.2.0).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `polyline` | list of [Vec2](#vec2) | yes |  | items >= 2 |  |
| `height_m` | number |  | `1.05` |  |  |
| `style` | string |  | `"glass"` |  | "glass" \| "metal" \| "picket" \| "cable" \| "wrought_iron" \| "parapet" \| "horizontal_slat". |
| `color` | string or absent |  | `null` |  |  |
| `room_id` | string or absent |  | `null` |  |  |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `placed_by` | string or absent |  | `null` |  | Who put the run where it is: "reader" or "person"; None = not recorded (1.48.0). |
| `source` | string |  | `"unknown"` |  |  |

## Roof

A roof the user DESIGNED (a plan never draws one). Added in 1.1.0.

Angles are degrees counter-clockwise from +x IN THIS DOCUMENT'S FRAME (+y down), so they are
the negation of the internal model's (+y up).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `kind` | string |  | `"flat"` |  |  |
| `pitch_deg` | number or absent |  | `null` |  |  |
| `ridge_deg` | number or absent |  | `null` |  | gable: the direction the ridge runs (mod 180). Absent = along each wing. |
| `rise_deg` | number or absent |  | `null` |  | shed: the direction the roof rises toward. Absent = across the footprint's short side. |
| `overhang_m` | number or absent |  | `null` |  |  |
| `thickness_m` | number or absent |  | `null` |  |  |
| `material` | string or absent |  | `null` |  |  |
| `footprint` | list of [Vec2](#vec2) or absent |  | `null` |  | The outline it covers, NOT closed. Absent = the top storey's envelope, derived on use. |
| `level` | string or absent |  | `null` |  | The level (by name) it sits on. Absent = the top storey. |

## Room

An enclosed (or open-plan) space with its boundary polygon and semantic type.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `type` | string |  | `"other"` |  | see ROOM_TYPES |
| `name` | string or absent |  | `null` |  | Custom display name shown instead of the type (e.g. "Master Suite"). Optional. |
| `polygon` | list of [Vec2](#vec2) | yes |  | items >= 3 | Ordered boundary, NOT closed (last != first). In meters, image frame. |
| `area_m2` | number or absent |  | `null` | >= 0 |  |
| `centroid` | [Vec2](#vec2) or absent |  | `null` |  |  |
| `is_outdoor` | boolean |  | `false` |  |  |
| `open_plan_group` | string or absent |  | `null` |  | Rooms sharing this group id occupy ONE contiguous open-plan space (open kitchen+dining+living). They may share a polygon; consumers draw the shell once per group. None = a closed room. |
| `up_deg` | number or absent |  | `null` |  | On a ``stairs`` room: the way its flight climbs, STATED — degrees from +x toward +y in this document's own frame (so an image-frame document, +y down, measures it clockwise on the page). None = not stated; a reader infers it from the room, its doors and its floor. |
| `stair_shape` | string or absent |  | `null` |  | The flight's shape, chosen by a person (1.10.0): "straight" \| "l" \| "u" \| "winder" \| "spiral". Absent = straight. And which way a turning flight turns at its landing, seen climbing: "left" \| "right"; absent = left. In THIS document's frame: a mirrored document (an image frame, +y down) carries the turn the mirror makes of it. |
| `stair_turn` | string or absent |  | `null` |  |  |
| `stair_sweep_deg` | number or absent |  | `null` | > 0, <= 360 | How far a curved stair ("spiral") turns between its first riser and its last, degrees (1.37.0). Absent = not stated: a reader works it out from the rise and the stairwell. |
| `stair_inner_radius_m` | number or absent |  | `null` | > 0 | A curved stair's radii as the plan draws them, metres (1.38.0): the open well its inner string runs round, and its outer string. Absent = not stated. |
| `stair_outer_radius_m` | number or absent |  | `null` | > 0 |  |
| `stair_center` | [Vec2](#vec2) or absent |  | `null` |  | Where the plan draws a curved stair's centre, a place in the document's frame (1.39.0). Absent = not stated. |
| `stair_rail` | string or absent |  | `null` |  | The staircase's style, chosen by a person (1.40.0). Which sides carry a handrail: "both" \| "open" (only a side with no wall along it) \| "wall" (only a side with one; wall-mounted, no posts). What fills the space under a rail: "open" (nothing) \| "balusters" \| "glass" \| "solid". The stringers: "closed" (a board each side, proud of the nosings) \| "open" (a cut string each side, under the treads) \| "spine" (one beam under the middle) \| "none". Absent = the first of each. Which side is walled is not stored: a reader works it out from the storey's walls. |
| `stair_balustrade` | string or absent |  | `null` |  |  |
| `stair_stringer` | string or absent |  | `null` |  |  |
| `source` | string |  | `"unknown"` |  |  |
| `confidence` | number or absent |  | `null` | >= 0, <= 1 |  |
| `label_pos` | [Vec2](#vec2) or absent |  | `null` |  | Where the room's name is drawn, when a person moved it (1.2.0). Absent = the centroid. |
| `is_manual` | boolean |  | `false` |  | An area a person drew themselves rather than one bounded by walls. |
| `floor_material` | string or absent |  | `null` |  | The floor: e.g. "oak", "walnut", "tile", "marble", "concrete", "carpet"; hex colour. |
| `floor_color` | string or absent |  | `null` |  |  |
| `ceiling_style` | string or absent |  | `null` |  | The ceiling: "flat" \| "tray" \| "coffered" \| "exposed_beams" \| "vaulted" \| "dropped"; hex colours (``ceiling_color2`` the cove or recess of a tray or dropped ceiling). |
| `ceiling_color` | string or absent |  | `null` |  |  |
| `ceiling_color2` | string or absent |  | `null` |  |  |
| `baseboard_color` | string or absent |  | `null` |  | The colour of the room's baseboards (skirting), hex (1.42.0). Absent = the renderer's own. |
| `baseboard_finish` | string or absent |  | `null` |  | What the baseboards are made of (1.43.0): "paint", "satin", "oak_veneer", "walnut_veneer", "maple_veneer", "oak", "walnut", "marble", "concrete", "slate". Absent = painted trim. |
| `stair_riser_finish` | string or absent |  | `null` |  | A stairs room's risers and stringers, each from the same vocabulary (1.43.0). Absent = the treads' own finish (risers) and a shade darker (stringers). The treads are the floor's. |
| `stair_stringer_finish` | string or absent |  | `null` |  |  |
| `floor_hatch` | string or absent |  | `null` |  | The hatch the technical sheet fills the room with (a drafting convention, not a finish). |
| `floor_params` | [MaterialParams](#materialparams) or absent |  | `null` |  |  |
| `ceiling_params` | [MaterialParams](#materialparams) or absent |  | `null` |  |  |
| `ceiling_height_m` | number or absent |  | `null` |  | The room's own ceiling height above its storey's floor. Absent = the storey's. |
| `floor_removed` | boolean |  | `false` |  | The floor was taken out (a void, a double-height hall): no floor is built here. |
| `accessible` | boolean |  | `false` |  | The designer names this room the wheelchair-accessible one — an accessible unisex toilet (1.33.0). A designation, not a measurement: absent = not named. |
| `balcony_kind` | string or absent |  | `null` |  | On a balcony: "cantilevered" \| "recessed" \| "juliet". Absent = fenced on every open edge. |
| `printed_tag` | string or absent |  | `null` |  | The room tag printed on the plan that a person says belongs to this room — its name and the size the sheet prints in it, e.g. ``BEDROOM · 17'-1" X 16'-2"`` (1.4.0). Absent = the read's own binding of printed names to rooms. |
| `floor_step_m` | number or absent |  | `null` |  | The room's floor relative to its storey's floor, metres; negative steps down — a STEPPED floor on a sloping lot (1.11.0). A whole number of 0.175 m risers, at most four. Absent = level with its storey. |
| `somewhere_else` | boolean |  | `false` |  | A person answered "Somewhere else" to what this room is (1.48.0). ``type`` is "other" then, as it is for a room nobody named; the flag is what tells them apart. Absent = false. |

## Scale

How pixels relate to meters, and how sure we are of it.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `pixels_per_meter` | number or absent |  | `null` | > 0 |  |
| `unit_system` | string or absent |  | `null` |  | The unit system the source drawing was authored in: "metric" \| "imperial". |
| `method` | string or absent |  | `null` |  | How the scale was determined, e.g. "ocr_anchors", "scale_bar", "door_inference". |
| `confidence` | number or absent |  | `null` | >= 0, <= 1 |  |
| `resize_since_read` | number or absent |  | `null` | > 0 | How far the whole plan has been resized since it was read (1.33.0): every length in the document is this many times what the read measured, and ``pixels_per_meter`` is the read's divided by it. 1 = never resized. Absent = not recorded (not "never resized"). It is the factor to take out of a storey's ``sheet_transform.scale`` to place the storey on its page. |

## ScanFrame

Where one LiDAR capture session's coordinates sit on the storey (1.5.0):
``level = scale · R(rotation_deg) · raw + origin``, in the document frame, where ``raw`` is the
capture's ARKit floor frame MIRRORED WITH THE DOCUMENT — (x, z) here, as (x, −z) is in a +y-up
drawing — so the record stays a rotation through the flip: ``rotation_deg`` turns the other way
and ``origin`` is a point like any other. ``id`` is the phone's session id; a later capture with
the same id is placed by this record exactly. ``chunks`` are the captures placed through it,
``absorbed_walls`` the measured wall records folded into another wall where they were one wall
(two rooms' faces of a shared wall, a run both scans saw part of, a face recorded twice), ``gaps``
the doorway-width seam gaps asked about (1.6.0). ``anchor`` (first | same_frame | door | face | pinned | drawing) and ``confident`` are provenance.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `rotation_deg` | number | yes |  |  |  |
| `origin` | [Vec2](#vec2) | yes |  |  |  |
| `scale` | number |  | `1.0` |  |  |
| `anchor` | string |  | `"first"` |  |  |
| `confident` | boolean |  | `false` |  |  |
| `chunks` | list of string |  |  |  |  |
| `absorbed_walls` | list of string |  |  |  |  |
| `gaps` | list of [SeamGap](#seamgap) |  |  |  | 1.6.0: the seam gaps asked about, and their answers. |
| `source` | string |  | `"unknown"` |  |  |

## SeamGap

A doorway-width gap placing a capture left between a measured wall's free end and the wall it
points at, with no door in it (1.6.0). Held by the wall END (``wall_id``'s ``end``: "start" or
"end") and the wall it faces, never by a point: where it is and how wide are read from the walls.
``answer`` is "wall" | "opening" | "door" | "open", or "" while it is still asked; a reader that
does not know an answer reads it as not answered.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `wall_id` | string | yes |  |  |  |
| `end` | string |  | `"end"` |  |  |
| `to_wall_id` | string |  | `""` |  |  |
| `answer` | string |  | `""` |  |  |

## Sheet

One numbered sheet of the drawing set (1.22.0). ``paper`` (a key such as "A3", "A1",
"letter") and ``orientation`` ("portrait" | "landscape") absent fall back to ``Plan.sheet``'s,
then to A3 landscape.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `number` | string or absent |  | `null` |  |  |
| `name` | string or absent |  | `null` |  |  |
| `paper` | string or absent |  | `null` |  |  |
| `orientation` | string or absent |  | `null` |  |  |
| `viewports` | list of [Viewport](#viewport) |  |  |  |  |
| `tables` | list of [SheetTable](#sheettable) |  |  |  |  |

## SheetSettings

The technical sheet's set-up (1.2.0): line weights by element, drawing scale (the N of
1:N), paper and orientation, and the title block.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `lineweights` | map of string |  |  |  |  |
| `scale` | integer or absent |  | `null` |  |  |
| `paper` | string or absent |  | `null` |  |  |
| `orientation` | string or absent |  | `null` |  |  |
| `title_project` | string or absent |  | `null` |  |  |
| `title_drawn_by` | string or absent |  | `null` |  |  |
| `title_date` | string or absent |  | `null` |  |  |
| `title_number` | string or absent |  | `null` |  |  |
| `title_revision` | string or absent |  | `null` |  |  |
| `dim_text_mm` | number or absent |  | `null` |  | 1.16.0: the plan's one dimension style and one text style. Sizes are PAPER millimetres. Absent = the reader's own default for that field. |
| `dim_terminator` | string or absent |  | `null` |  | "tick" \| "arrow" \| "dot". |
| `dim_units` | string or absent |  | `null` |  | "m" \| "cm" \| "mm" \| "ft_in"; absent = whatever the person reading it measures in. |
| `dim_precision` | integer or absent |  | `null` |  | Decimal places of a dimension's figure, 0-4. |
| `dim_ext_gap_mm` | number or absent |  | `null` |  |  |
| `dim_ext_beyond_mm` | number or absent |  | `null` |  |  |
| `text_mm` | number or absent |  | `null` |  | The height of every note that follows the style (``Note.by_style``). |
| `text_font` | string or absent |  | `null` |  | "sans" \| "serif" \| "mono". |

## SheetTable

A schedule, the revision table or the sheet index, PLACED on a sheet (1.22.0): where its
top-left corner is on the paper (millimetres) and, for a schedule, which storey it lists
(absent = the whole building). The rows are NOT in the file: a schedule is read from the
doors, windows and room finishes in ``levels`` whenever it is drawn, so it cannot disagree
with them. ``width_mm`` absent = the table's natural width.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `kind` | string | yes |  |  |  |
| `x_mm` | number |  | `0.0` |  |  |
| `y_mm` | number |  | `0.0` |  |  |
| `width_mm` | number or absent |  | `null` | > 0 |  |
| `storey` | string or absent |  | `null` |  |  |

## SheetTransform

Where a storey's coordinates, as read off its drawing sheet, were moved to stack the building
(1.2.0): ``building = scale · sheet + (tx, ty)``, both in the document frame. Absent = nothing
recorded (not "nothing moved"). ``anchor`` is provenance only.

``sheet`` is the storey AS READ, and the record composes everything that has moved the storey
since: so after a resize of the whole plan (a scale correction, a printed-size calibration)
``scale`` carries that resize as well, and following the record does not land on the page.
To place a storey on its page use ``plan_format.page_conforms``, or the rule in the spec under
"Placing a storey on its page"; never invert this record by hand. From 1.33.0 the resize is
also written on its own, ``scale.resize_since_read``.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `scale` | number | yes |  |  |  |
| `tx` | number | yes |  |  |  |
| `ty` | number | yes |  |  |  |
| `anchor` | string |  | `"identity"` |  |  |

## Site

The LOT the building stands on, as the person drew it (1.9.0). A floor plan never draws its
lot, so every field is the person's statement.

``boundary`` is the lot line: its corners in order, NOT closed, in the document's frame and
metres like every other point. Edge *i* runs from corner *i* to corner *(i + 1) mod n*;
``street_edges`` names, by that index, the edges a street runs along. Setbacks are metres in
from an edge: ``front`` applies to the street edges, ``rear`` to the edge farthest from them,
``side`` to the rest. ``wind_from_deg`` is the direction the prevailing wind comes FROM, degrees
from +x toward +y in this document's frame (so the negation of the internal model's, as every
direction here is).

THE LOT'S LEVELS (1.11.0). ``spot_heights`` are levels taken at places, metres above the lot's
datum (whatever datum the person uses — a survey's, or the kerb as 0.00 — one for the whole
lot). ``fall_pct`` with ``fall_toward_deg`` is a stated fall: how steep in percent (rise over
run × 100; 0 is a flat lot) and the direction the ground goes DOWN, degrees in this document's
frame like the wind. Three spot heights not in a line win over a stated fall. All absent is
"not said", never flat. Once a building is set on the lot: ``ffl_m`` is the ground storey's
finished floor level on the same datum, and ``floor_kind`` how that floor is built
(FLOOR_KINDS).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `boundary` | list of [Vec2](#vec2) | yes |  |  |  |
| `setback_front_m` | number or absent |  | `null` | >= 0 |  |
| `setback_side_m` | number or absent |  | `null` | >= 0 |  |
| `setback_rear_m` | number or absent |  | `null` | >= 0 |  |
| `street_edges` | list of integer |  |  |  |  |
| `sun_from` | string or absent |  | `null` |  |  |
| `wind_from_deg` | number or absent |  | `null` |  |  |
| `spot_heights` | list of [SpotHeight](#spotheight) |  |  |  |  |
| `fall_pct` | number or absent |  | `null` | >= 0, <= 100 |  |
| `fall_toward_deg` | number or absent |  | `null` |  |  |
| `ffl_m` | number or absent |  | `null` |  |  |
| `floor_kind` | string or absent |  | `null` |  |  |

## Solid

A plain modelled shape (1.29.0): a plinth, a beam, a platform, a block of joinery.

Placed as a `Fixture` is: `x`, `y` the middle of its footprint in the document frame,
`rotation_deg` counter-clockwise about the vertical as that frame draws it, `width_m` along
its own x and `depth_m` along its own y before the turn. `z_m` is its underside above the
storey's floor. It bounds no room and enters no area.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `kind` | string |  | `"box"` |  | "box" \| "cylinder" (a cylinder stands on its base; `width_m` is its diameter and `depth_m` equals it) \| "extrusion" (1.31.0: `profile` pushed up through `height_m`). A reader that does not know a kind draws the solid's box. |
| `x` | number | yes |  |  |  |
| `y` | number | yes |  |  |  |
| `width_m` | number | yes |  | > 0 |  |
| `depth_m` | number | yes |  | > 0 |  |
| `height_m` | number | yes |  | > 0 |  |
| `z_m` | number |  | `0.0` |  |  |
| `rotation_deg` | number |  | `0.0` |  |  |
| `color` | string or absent |  | `null` |  | Hex ("#rrggbb"); None = the reader's plain default. |
| `name` | string or absent |  | `null` |  |  |
| `profile` | list of [Vec2](#vec2) |  |  |  | 1.31.0: an extrusion's outline — corners in the solid's OWN frame (metres about `x`, `y`, before the turn), counter-clockwise, the last joining the first. Centred on its bounding box, whose size is `width_m` x `depth_m`. Empty for a box or a cylinder. |
| `group_id` | string or absent |  | `null` |  | 1.31.0: the group it shares with pieces, lamps and other shapes, as Fixture.group_id. |
| `finish` | string or absent |  | `null` |  | 1.31.0: what it is made of — the name of a floor material or a wall finish (oak, marble, concrete, brick, plaster, paint…), drawn as that surface's material. Absent = its colour. |
| `material_params` | [MaterialParams](#materialparams) or absent |  | `null` |  | 1.31.0: the Pro material settings over that finish, as a wall's (MaterialParams). |
| `source` | string |  | `"unknown"` |  |  |

## SourceImage

Identity of the raster the plan was derived from, so the document is traceable.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `filename` | string or absent |  | `null` |  |  |
| `image_width_px` | integer or absent |  | `null` | > 0 |  |
| `image_height_px` | integer or absent |  | `null` | > 0 |  |
| `sha256` | string or absent |  | `null` |  | SHA-256 of the source image bytes — lets a tool confirm a plan matches its raster. |

## SpotHeight

One level taken on the lot (1.11.0): the ground's height ``level_m`` (metres above the lot's
datum) at the place ``at``.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `at` | [Vec2](#vec2) | yes |  |  |  |
| `level_m` | number | yes |  |  |  |

## StudioCamera

A camera the Pro studio saved (1.25.0): where it stands, where it looks, and its lens.

Places are in this document's frame like every other point; the heights are metres up, the
datum the levels' elevations count from. A view of the home, never part of it.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `name` | string |  | `"Camera"` |  |  |
| `position` | [Vec2](#vec2) | yes |  |  |  |
| `target` | [Vec2](#vec2) | yes |  |  |  |
| `eye_z_m` | number | yes |  |  |  |
| `target_z_m` | number | yes |  |  |  |
| `fov_deg` | number |  | `42.0` |  | Vertical field of view, 20–90. |
| `aspect` | string |  | `"canvas"` |  | "canvas" \| "16:9" \| "4:3" \| "1:1" \| "a4". Fallback: "canvas". |
| `scene` | [CameraScene](#camerascene) or absent |  | `null` |  | 1.30.0: the doors, fronts and lamps as they stood when it was saved. Absent: a view only. |

## TitleBlock

The issuing practice's part of the title block, printed on every sheet (1.22.0): its name,
up to six lines of address, contact and registration, the client, and who checked the
drawing. ``template`` names the workspace template the values were copied from and is
provenance only. The drawing's own entries (project, drawn by, date, number, revision) are
``Plan.sheet``'s ``title_*``.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `template` | string or absent |  | `null` |  |  |
| `layout` | string or absent |  | `null` |  |  |
| `firm` | string or absent |  | `null` |  |  |
| `firm_lines` | list of string |  |  |  |  |
| `client` | string or absent |  | `null` |  |  |
| `checked_by` | string or absent |  | `null` |  |  |

## TourLook

How the person wants the tour to look (1.7.0): a look from Extruda's style library, named at
its version (``japandi@1`` — the id, not the name, so a later version of the look never repaints
a plan made under this one), and their own words about it. The words describe APPEARANCE
(materials, colour, decor, mood); a renderer takes the geometry from the plan, never from them.
Either may be absent.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `style_id` | string or absent |  | `null` |  |  |
| `wishes` | string or absent |  | `null` |  | Free text, at most 400 characters (``types.TOUR_WISHES_MAX``). |

## TourViewpoint

A place a person chose to stand in the 3D tour (1.41.0).

`level` is the name of the storey it is on; `position` is in this document's frame like every
other point. The room is not stored: it is whichever room holds the point when a tour is made.
`default`: its room's own panorama is shot from here (at most one a room). `replaces`: the
place of the tour's own viewpoint this one stands in for (a moved door viewpoint). `off`: no
viewpoint is wanted near `position`; it is not a place to stand. A view of the home, never
part of it.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `level` | string | yes |  |  |  |
| `position` | [Vec2](#vec2) | yes |  |  |  |
| `default` | boolean |  | `false` |  |  |
| `replaces` | [Vec2](#vec2) or absent |  | `null` |  |  |
| `off` | boolean |  | `false` |  |  |

## Underlay

Where a reference underlay sits on the storey (1.19.0): somebody else's drawing, laid under
the plan to be traced over. ``level = scale · R(rotation_deg) · raw + origin``, in the document
frame, where ``raw`` is the underlay's own frame MIRRORED WITH THE DOCUMENT, as a ScanFrame's
is: the asset is stored y-up with its content spanning (0, 0) … (``width``, ``height``), so
``raw`` here is (x, −y) of that, the record stays a rotation through the flip, ``rotation_deg``
turns the other way and ``origin`` is a point like any other. ``scale`` is metres per drawing
unit (``kind`` "vector": linework from a DXF or DWG) or per pixel ("raster": a rendered PDF
page).

``asset`` NAMES the stored object the underlay draws; the bytes are not in this document, as a
plan's source image is not. A reader without the asset still knows where the underlay was and
may draw its outline. It is an aid, never geometry: a reader must not build, measure or
export anything from it. ``fade`` is its opacity, ``locked`` refuses moving or detaching it.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `asset` | string | yes |  |  |  |
| `kind` | string |  | `"vector"` |  |  |
| `name` | string |  | `""` |  |  |
| `width` | number | yes |  |  |  |
| `height` | number | yes |  |  |  |
| `origin` | [Vec2](#vec2) | yes |  |  |  |
| `rotation_deg` | number |  | `0.0` |  |  |
| `scale` | number |  | `1.0` |  |  |
| `visible` | boolean |  | `true` |  |  |
| `fade` | number |  | `0.35` |  |  |
| `locked` | boolean |  | `false` |  |  |
| `source` | string |  | `"unknown"` |  |  |

## UserLayer

A layer a person named, for annotation and detail linework (1.15.0). The building's own
elements (walls, openings, rooms, fixtures) are never on one: they keep the fixed classes a
reader already tells apart by what each object is.

An annotation names its layer by ``id`` (its ``layer`` field), so a rename touches nothing
else. ``lineweight`` is one of "hairline" | "fine" | "medium" | "heavy" (the sheet's four pens);
absent = the reader's own width. A hidden layer is not drawn; a locked one is drawn and must
not be edited.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `name` | string | yes |  |  |  |
| `color` | string |  | `"#334155"` |  | "#rrggbb". |
| `linetype` | string |  | `"continuous"` |  | see LINETYPES |
| `lineweight` | string or absent |  | `null` |  |  |
| `visible` | boolean |  | `true` |  |  |
| `locked` | boolean |  | `false` |  |  |

## Vec2

A 2D point in METERS, image frame (origin top-left, +x right, +y down).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `x` | number | yes |  |  |  |
| `y` | number | yes |  |  |  |

## ViewMark

An elevation or section mark placed on the plan (1.23.0): a vertical picture plane standing
on the line ``start`` → ``end``, looking along ``look_deg`` (degrees from +x, in the document
frame like every direction; the view looks squarely across its line, so the direction only
chooses the side) for ``depth_m``. ``kind`` is "section" | "elevation" and is a title, not
geometry: a plane that crosses the building cuts it. ``name`` is the tag at the line's ends.
The view is DERIVED from the model by whoever draws it and is not stored here.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `start` | [Vec2](#vec2) | yes |  |  |  |
| `end` | [Vec2](#vec2) | yes |  |  |  |
| `look_deg` | number | yes |  |  |  |
| `kind` | string |  | `"section"` |  |  |
| `name` | string |  | `""` |  |  |
| `depth_m` | number |  | `30.0` |  |  |
| `source` | string |  | `"unknown"` |  |  |

## Viewport

One view of the building on a sheet (1.22.0).

``kind`` is what it shows: a storey's ``plan``, the ``roof`` plan, or the ``site`` (the lot
with the building on it). ``storey`` names the level shown (a ``Level.name``; absent = the
first). The frame ``x_mm``/``y_mm``/``width_mm``/``height_mm`` is on the PAPER, millimetres
from its top-left corner, x right and y down, and is not in the document frame. ``scale`` is
the N of 1:N; absent = fit what is shown to the frame. The crop is the part of the plan shown:
its centre ``crop_center``, a point in the document frame like every other place, and its size
in metres; absent = all of it. A reader that cannot draw viewports may ignore them: every
line a viewport shows is in ``levels``.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `kind` | string |  | `"plan"` |  |  |
| `storey` | string or absent |  | `null` |  |  |
| `x_mm` | number |  | `0.0` |  |  |
| `y_mm` | number |  | `0.0` |  |  |
| `width_mm` | number | yes |  | > 0 |  |
| `height_mm` | number | yes |  | > 0 |  |
| `scale` | integer or absent |  | `null` | > 0 |  |
| `crop_center` | [Vec2](#vec2) or absent |  | `null` |  |  |
| `crop_width_m` | number or absent |  | `null` | > 0 |  |
| `crop_height_m` | number or absent |  | `null` | > 0 |  |
| `caption` | string or absent |  | `null` |  | The caption printed under the view. Absent = the storey's name. |

## Wall

A wall as an ordered POLYLINE (>= 2 points) — not just start/end, so a single
physical wall that jogs is one object, and the mask's true centerline is preserved
rather than forced to two endpoints.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `polyline` | list of [Vec2](#vec2) | yes |  | items >= 2 |  |
| `thickness_m` | number | yes |  | > 0 |  |
| `height_m` | number or absent |  | `null` |  | Wall-plate to ceiling; None when the drawing doesn't state it (the renderer applies the level's ceiling height). |
| `type` | string |  | `"interior"` |  | see WALL_TYPES |
| `source` | string |  | `"unknown"` |  | see SOURCES |
| `confidence` | number or absent |  | `null` | >= 0, <= 1 |  |
| `finish` | string or absent |  | `null` |  | The finish both sides wear where no face says otherwise (1.2.0): e.g. "paint", "plaster", "brick", "stone", "concrete", "wood_panel", "wallpaper", "tile". Absent = the renderer's default. |
| `color` | string or absent |  | `null` |  | Hex colour ("#e8e4dc"). With ``color2`` and ``wainscot_m``, a two-tone wall: ``color2`` paints the band up to ``wainscot_m`` above the floor, ``color`` the rest. |
| `color2` | string or absent |  | `null` |  |  |
| `wainscot_m` | number or absent |  | `null` |  |  |
| `faces` | list of [WallFace](#wallface) |  |  |  | Per-side and per-stretch finishes (see WallFace). Empty = both sides wear the wall's own. |
| `material_params` | [MaterialParams](#materialparams) or absent |  | `null` |  |  |
| `scan_confidence` | string or absent |  | `null` |  | A scanner's own confidence in this surface: "high" \| "medium" \| "low". Absent = not scanned. |
| `ink_support` | number or absent |  | `null` |  | Share of the wall's length with ink beneath it on the drawing it was read from (0–1). Evidence to show a person, never a reason to drop a wall. |
| `locked` | boolean |  | `false` |  | Pinned in place: no edit moves, resizes or deletes it until it is unlocked (1.18.0). |
| `group_id` | string or absent |  | `null` |  | Elements of one storey that share a ``group_id`` are one group and move together (1.18.0). |
| `assembly` | string or absent |  | `null` |  | 1.20.0: the wall type this wall is built as (``Plan.wall_assemblies[].id``). The wall's own ``thickness_m`` stands; where it differs from the type's by more than a millimetre the type's layers do not describe this wall. |
| `thickness_set_by_person` | boolean |  | `false` |  | 1.36.0: the person set this wall's width by hand, so no automatic width (one per type at generation, the new type's on a retype) replaces it. |

## WallAssembly

A wall type (1.20.0): a named build-up walls reference by ``Wall.assembly``.

``layers`` run from the wall's side "a" (the left of its first point → last point, the side
convention ``WallFace`` uses) to side "b", and add up to ``thickness_m`` when there are any.
``poche`` is how a sheet fills the wall ("solid" or a hatch: "diagonal" | "cross" | "dots" |
"tile" | "brick"); ``fire_rating`` is as the writer stated it, never derived.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `id` | string | yes |  |  |  |
| `name` | string | yes |  |  |  |
| `thickness_m` | number | yes |  | > 0 |  |
| `layers` | list of [WallLayer](#walllayer) |  |  |  |  |
| `poche` | string or absent |  | `null` |  |  |
| `fire_rating` | string or absent |  | `null` |  |  |

## WallFace

One SIDE of a wall, or a stretch of it, overriding the wall's own finish field by field (1.2.0).

``side`` "a" is the side on your LEFT walking the wall from its first point to its last, looking
down on the plan; "b" is the other. ``from_m``/``to_m`` are distances along the wall from its
first point (absent = from the start / to the end). A field left absent inherits the wall's; ""
(or 0 for ``wainscot_m``) says explicitly NONE on this stretch. Later faces win where two overlap.

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `side` | string | yes |  |  |  |
| `finish` | string or absent |  | `null` |  |  |
| `color` | string or absent |  | `null` |  |  |
| `color2` | string or absent |  | `null` |  |  |
| `wainscot_m` | number or absent |  | `null` |  |  |
| `from_m` | number or absent |  | `null` |  |  |
| `to_m` | number or absent |  | `null` |  |  |
| `material_params` | [MaterialParams](#materialparams) or absent |  | `null` |  |  |

## WallLayer

One material layer of a wall type (1.20.0).

| field | type | required | default | limits | meaning |
|---|---|---|---|---|---|
| `material` | string | yes |  |  | The writer's own word for it ("Facing brick", "Mineral wool"). |
| `thickness_m` | number | yes |  | > 0 |  |
| `function` | string |  | `"structure"` |  | "structure" \| "insulation" \| "finish" \| "membrane" \| "air_gap" \| "substrate". Open. |
