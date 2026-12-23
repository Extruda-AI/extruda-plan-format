# EPF changelog

<!-- GENERATED from the models Extruda reads and writes this format with. Do not edit by hand: a change belongs in those models, and this page is regenerated from them. -->

1.0.0 was the first version (2026-07). Every later version is additive (SPEC.md section 3): a reader that knows an older version reads a newer file, and ignores what it does not know.

## 1.52.0

(2026-12-22): a drawing with NO source image is now written in the frame the header states. Through 1.51 such a drawing (sketched, or imported from DXF, IFC or a Pascal scene) was written with its internal +y-up numbers unchanged, so another tool drew it upside down; from 1.52 its y is mirrored about 0. No field added, no file becomes invalid: a reader that knows 1.51 reads a 1.52 file correctly, and this library still reads a 1.0-1.51 file with no image as it was written. Also from this version the library's import of a wall with no `height_m` records it as unrecorded (0) rather than 2.7 m, so it stands at its storey's ceiling and the editor shows it as assumed; a plan read keeps its 2.7.

## 1.51.0

(2026-12-11): `room.type` gains `guest_room`, `core`, `shaft`, `lift_lobby` and `retail_unit` in the documented core vocabulary. The vocabulary is open, so no file becomes invalid; a reader with a closed set reads each as `other` (or, for `guest_room`, as `bedroom`). No field added. Additive (rule 1).

## 1.50.0

(2026-12-05): `Fixture.handle_finish`, how a cabinet's HANDLES are finished: one of "brass", "black", "chrome", "stainless". A name, not a place or a direction, so no frame changes it. Optional, additive (rule 1): absent = the grey hardware every handle has always been drawn in; a reader that ignores it draws that.

## 1.49.0

(2026-12-06): `Room.somewhere_else`, a person's "Somewhere else" answer to what a room is. Without it a room answered that way is `other` exactly like an unnamed one, and was asked again on every scan review. Optional, additive (rule 1): absent = false, and a reader that ignores it sees the room as it always was (`other`).

## 1.48.0

(2026-12-06): `Railing.placed_by`, who put the run where it is: "reader" (the plan reading made it) or "person" (someone drew or moved it). `source` cannot say this: an exporter writes one `source` for the whole plan. A word, not a place or a direction: no frame changes it. Optional, additive (rule 1): absent = not recorded; a reader that ignores it loses nothing it drew before.

## 1.47.0

(2026-12-03): `Plan.default_floor_material` / `default_floor_color`, the floor laid wherever no room's own floor reaches (a hallway nobody drew as a room, the strip between a room and its wall, a walled block with no room). A finish name from the same open vocabulary as `Room.floor_material`, and a colour. Names, not places or directions: no frame changes them. Optional, additive (rule 1): absent = not chosen; a reader that ignores it floors that space as it likes (Extruda lays concrete).

## 1.46.0

(2026-12-01): what a room's millwork and a piece's body are MADE of, as a person chose them in the 3D walk: `Room.baseboard_finish`, `Room.stair_riser_finish`, `Room.stair_stringer_finish` and `Fixture.fixture_finish`, each a name from an open vocabulary. Names, not places or directions: no frame changes them. Optional, additive (rule 1): absent = not chosen, drawn as before (painted millwork, the piece's own model); a reader that ignores them draws that.

## 1.45.0

(2026-12-01): wall art. `Fixture.host_wall_id` / `host_side` / `host_at_m` say which wall face a picture or mirror hangs on and where along it its middle is (a wall's id, its side named as `WallFace.side` — carried untouched through the frame flip for the same reason — and a distance along the wall, which no frame changes), and `Fixture.artwork` which picture it shows. Optional, additive (rule 1): absent = a piece placed by its own centre, which is every fixture before it; a reader that ignores them draws the piece where its centre and turn say.

## 1.44.0

(2026-12-01): `Light.mount_height_m`, the height above its room's floor a wall or standing light is fixed at (a sconce's backplate, a table lamp's table top), and two light types, "picture_light" and "table_lamp". A height, not a place or a direction: no frame changes it. Optional, additive (rule 1): absent = the type's default, which is where every light before it stood; a reader that ignores it, or the two types (`type` is an open vocabulary), draws a light at that default.

## 1.43.0

(2026-12-01): the walk's light. `Light.kelvin`, a lamp's warmth in kelvin (1800-6500; overrides `temperature`, under `light_color`), and `Plan.daylight`, the light from outside a person chose: a SOLAR hour 0-24 and a street light. Neither is a place or a direction (the sun's direction is derived from the hour with `north_deg`, which is reframed already), so no frame changes them. Optional, additive (rule 1): absent = the tone, and no time chosen, which is every plan before it.

## 1.42.0

(2026-11-30): `Room.baseboard_color`, the colour a person chose for a room's baseboards in the 3D walk. A hex colour, not a place or a direction: no frame changes it. Optional, additive (rule 1): absent = not chosen, drawn in the renderer's own off-white millwork, which is every room before it; a reader that ignores it draws that default.

## 1.41.0

(2026-11-30): `Plan.tour_viewpoints`, the places a person chose to stand in the 3D tour: each a storey name and a point in the document's frame, and whether it is the picture its room opens on. Optional, additive (rule 1): absent = none placed, which is every plan before it, and the tour stands where it chooses. A view of the home, like a studio camera: no reader draws it.

## 1.40.0

(2026-11-29): `Room.stair_rail`, `Room.stair_balustrade` and `Room.stair_stringer`, the style a person chose for a staircase's handrails ("both" | "open" | "wall"), for what fills the space under them ("open" | "balusters" | "glass" | "solid") and for its stringers ("closed" | "open" | "spine" | "none"). Names of styles, not places or directions: no frame changes them. Optional, additive (rule 1): absent = not chosen, built as the first of each list, which is every stair before them; a reader that ignores them builds that default.

## 1.39.0

(2026-11-29): `Room.stair_center`, where the plan draws a curved stair's centre (the point its treads fan from), in the document's frame like every place. Optional, additive (rule 1): absent = not stated, which is every stair before it; no reader builds from it (a stair is laid in its stairwell), it is what a tool compares the stairs room against.

## 1.38.0

(2026-11-29): `Room.stair_inner_radius_m` and `Room.stair_outer_radius_m`, a curved stair's two radii as the plan draws them: the open well and the outer string, in metres. Optional, additive (rule 1): absent = not stated, and a reader sizes the curved stair from its stairwell.

## 1.37.0

(2026-11-29): `Room.stair_sweep_deg`, how far a curved stair (`stair_shape` "spiral") turns between its first riser and its last, in degrees, as the plan draws it: read off the fan of treads or stated by a person. A magnitude: no frame changes it. Optional, additive (rule 1): absent = not stated, which is every stair before it, and a reader that ignores it builds the curved stair its stairwell and rise work out.

## 1.36.0

(2026-11-25): `Wall.thickness_set_by_person`, the person set this wall's width by hand. A generated drawing gives every wall of one type one width (the median of the sheet's measured walls of that type), and retyping a wall brings its new type's width; a wall carrying this mark keeps its own through both. Optional, additive (rule 1): absent = not set by hand, which is every wall before it; a reader that ignores it loses only the protection.

## 1.35.0

(2026-11-24): `scale.resize_since_read`, how far the whole plan has been resized since it was read. Each storey's `sheet_transform.scale` carries that factor, and a reader placing a storey on its page had to infer it from the storeys that never moved; now it is written down. Additive: absent means "not recorded", and a reader then infers it as before (the spec, "Placing a storey on its page").

## 1.34.0

(2026-11-23): `Plan.source_view`, what kind of picture the plan was read from when it was not a flat plan ("3d_parallel": an isometric / dimetric 3D view, un-skewed before it was read). Optional, additive (rule 1); absent = a flat plan or not recorded.

## 1.33.0

(2026-11-24): `Room.accessible` — the designer names the room the wheelchair-accessible one (an accessible unisex toilet). Additive: absent = not named, which is what every room before it was; a reader that ignores it loses only the designation.

## 1.32.0

(2026-11-23): commercial room types — `meeting_room`, `classroom`, `retail_floor`, `restaurant_seating`, `assembly_hall`, `restroom`, `plant_room` — and `office` is kept as written instead of read as a `study`. Additive: a reader with a closed set falls back to `other`, as for any room type it doesn't know.

## 1.31.0

(2026-11-21): a Solid may be an `extrusion` — an outline (`Solid.profile`, in the solid's own frame) pushed straight up — a Solid may be in a group (`Solid.group_id`, as a Fixture's, 1.15.0), and a Solid may have a finish and Pro material settings (`finish`, `material_params`). Additive: a reader before it draws such a solid's box, ungrouped and in its colour.

## 1.30.0

(2026-11-21): `StudioCamera.scene`, what was open, shut, lit and dark when a camera was saved (a CameraScene: door, cabinet-front and lamp ids). VIEW state, never design: a reader restores it into its walk, or ignores it and loses nothing about the home. Optional, additive (rule 1).

## 1.29.0

(2026-11-21): `Level.solids`, the plain shapes modelled in the 3D studio (a box or a cylinder with a place, a size, a turn, a height off the floor and a colour). Additive: a document without them is a storey with none.

## 1.28.0

(2026-11-20): `Fixture.part_materials`, the colour, roughness and metalness of named parts of a piece's 3D model. Optional, additive (rule 1); a reader that ignores it draws the model as its author made it.

## 1.27.0

(2026-11-20): `MaterialParams.texture`, a pin to the workspace's own uploaded texture. Optional, additive (rule 1).

## 1.26.0

(2026-11-20): `Plan.camera_path`, a path through the saved cameras. Optional, additive (rule 1).

## 1.25.0

(2026-11-20): `Plan.cameras`, the Pro studio's saved cameras. Optional, additive (rule 1).

## 1.24.0

(2026-11-20): `Plan.latitude_deg`, where on the planet the building stands, for a sun study. Optional, additive (rule 1).

## 1.23.0

(2026-11-19): `Level.view_marks`, the elevation and section marks placed on a storey's plan: the line the picture plane stands on, the direction it looks and how deep. The view itself is derived and is not in the document. Optional, additive (rule 1).

## 1.22.0

(2026-11-19): SHEETS. `Plan.sheets`, the numbered sheets a person laid out, each with `viewports` (a storey's plan, the roof plan or the lot, at its own scale, optionally cropped) and `tables` (door, window and finish schedules, the revision table, the sheet index: placements only, never rows); `Plan.title_block`, the issuing practice's part of the title block; `Plan.cloud_since_rev`, the revision this drawing's revision clouds compare it with. A file with none of them is one technical sheet per storey, as every earlier file is. Optional, additive (rule 1). Sheet positions are PAPER millimetres from the top-left corner and are not in the document frame; a viewport's `crop_center` is a place on the plan and is.

## 1.21.0

(2026-11-19): `Plan.blocks`, symbols made of detail linework, and `Level.block_refs`, their instances on a storey (a place, a turn, a uniform scale, a user layer). A drawing carries every block its instances use. ANNOTATION ONLY, like the linework a block is made of. Also: `Linework.layer` may be "" (a block's own pieces take their instance's layer). Optional, additive (rule 1).

## 1.20.0

(2026-11-19): `Plan.wall_assemblies`, the drawing's wall types (a name, a total thickness, material layers, a poché, a stated fire rating), and `Wall.assembly`, the id of the type a wall is built as. A wall keeps its own `thickness_m`: a type never overrides it, and a reader must treat a wall whose thickness differs from its type's as NOT described by the type's layers. Optional, additive (rule 1).

## 1.19.0

(2026-11-19): `Level.underlays`, where each reference underlay (somebody else's DXF, DWG or PDF page, laid under the storey to trace over) sits: its placement, fade, visibility and lock, and the NAME of the stored asset it draws, never the asset. Optional, additive (rule 1).

## 1.18.0

(2026-11-19): `locked` on every element a person can move in the 2D editor (walls, openings, loose openings, fixtures, columns, lights, railings, dimensions, notes, construction lines) and `group_id` on all of those but openings, which go where their wall goes. A reader that ignores both draws the same plan; one that edits should leave a locked element where it is. Optional, additive (rule 1).

## 1.17.0

(2026-11-19): `Level.linework`, detail linework a person drew on the sheet: a polyline with arc segments, a circle, a filled or hatched region, a revision cloud, each on a user layer. ANNOTATION ONLY: it says nothing about the building, and a reader must not build rooms, walls, quantities or a model from it. Optional, additive (rule 1).

## 1.16.0

(2026-11-19): DIMENSIONS AND ANNOTATION THAT HOLD. A placed dimension may say what each end is attached to (`Dimension.start_ref` / `end_ref`, a `DimensionRef`: a wall end, a point along a wall, a wall face, an opening's centre or jamb, a curved wall), what it measures to (`measure`: centreline, face or opening) and the chain it was placed in (`chain`); `kind` gains "radial" and "diameter". A note may state its height in PAPER millimetres (`height_mm`) or follow the plan's text style (`by_style`), bend its leader (`leader_path`) and be a tag reading live fields off a room or opening (`tag`). The sheet set-up gains one dimension style and one text style (`dim_text_mm`, `dim_terminator`, `dim_units`, `dim_precision`, `dim_ext_gap_mm`, `dim_ext_beyond_mm`, `text_mm`, `text_font`), and a storey records which automatic dimensions were adopted as stored ones (`Level.adopted_dims`). All optional, all additive (rule 1). A file written before it reads exactly as it did: a dimension with no attachment is free, and a note with no paper size is still sized by `height_m`, in plan metres.

## 1.15.0

(2026-11-19): `Plan.user_layers`, the layers a person named for annotation and linework (a name, a colour, one of six linetypes, a lineweight, shown or hidden, locked or not), and `layer` on a placed dimension, a note and a construction line: the id of the user layer it is drawn on. Optional, additive (rule 1). A reader that does not know them draws every annotation on its own layer, as before.

## 1.14.0

(2026-11-17): `Fixture.door_style`, how a cabinet's doors and drawer fronts are made ("shaker", "slab", "glass"…), beside its design. Optional, additive (rule 1).

## 1.13.0

(2026-11-10): `room.type` gains `nursery` and `kids_room` in the documented core vocabulary. The vocabulary is open, so no file becomes invalid; a tool with a closed set reads either as it reads any type it does not know (`other`), and one that wants a nearer fit can read both as `bedroom`. No field added. Additive (rule 1).

## 1.12.0

(2026-11-08): `Plan.source.image_width_px` / `image_height_px` are now carried by the drawing itself, so an export of a read plan states the pixel frame it was read in and is written in EPF's image frame (flipped about that height), where before it carried no source and was written unflipped. No field added; what an exporter fills changed, and an import keeps the frame instead of dropping it. Optional, additive (rule 1).

## 1.11.0

(2026-11-08): the lot's levels — `Site.spot_heights`, `Site.fall_pct` and `Site.fall_toward_deg` — and how the building meets them: `Site.ffl_m`, `Site.floor_kind`, and `Room.floor_step_m` for a stepped floor. Optional, additive (rule 1).

## 1.10.0

(2026-11-07): `Room.stair_shape` and `Room.stair_turn`, the shape a person chose for a staircase (straight, L, U, winder, spiral) and which way it turns at its landing. The turn is a handedness: the image frame's mirror swaps left and right. Optional, additive (rule 1).

## 1.9.0

(2026-11-06): `Plan.site`, the lot the building stands on as the person drew it (its corners, setbacks, street side, sun side, wind), and `Plan.brief`, what they want built in their own words. Optional, additive (rule 1).

## 1.8.0

(2026-11-04): `Plan.sheet_floor_plans`, how many floor plans the sheet a plan was read from draws, counted from its ink — beside the plan's own storeys, it says whether a read joined floors the sheet drew apart. Optional, additive (rule 1).

## 1.7.0

(2026-11-04): `Plan.tour_look`, how the person wants the tour to look — a style id at its version and their own words. Optional, additive (rule 1).

## 1.6.0

(2026-11-03): `ScanFrame.gaps`, the doorway-width gaps stitching left at a seam with no door in them, and the person's answer to each. Optional, additive (rule 1).

## 1.5.0

(2026-10-31): `Level.scan_frames`, where each LiDAR capture session sits on the storey (scan stitching). Optional, additive (rule 1).

## 1.4.0

(2026-10-29): `Room.printed_tag`, the printed room tag a person moved onto the room it belongs to (the plan check's "move the tag"). Optional, additive (rule 1).

## 1.3.0

(2026-10-28): `bounding_box` is in the document frame like every other point (through 1.2 it was carried unflipped both ways, so a mask-first read stored a box mirrored from its own walls). No field added; the MEANING of one changed, hence the minor bump, and a reader reads a file older than 1.3 the way it was written.

## 1.2.0

(2026-10-28): EVERYTHING ELSE THE DRAWING HOLDS — finishes and colours, per-side wall faces, the Pro material settings, door hinges and frame colours, scan detail, railings, lights, curved walls, notes, construction lines, loose openings, the sheet set-up, north and the plan's own verdicts. All optional, all additive (rule 1). Until this version EPF had not kept up with the drawing since July: an export and re-import lost every one of them.

## 1.1.0

(2026-10-27): `Plan.roofs`, the roof the user designed — additive and optional (rule 1).
