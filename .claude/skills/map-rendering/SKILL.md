---
name: map-rendering
description: "Draw maps in our own games and tools: data kept in real coordinates, a separate display projection (Equal Earth default), layers built once in the drawing plane, political layers, lag checks. Use when building or fixing a map view."
keywords: "map rendering, render, rendering, map view, projection, equal earth, curvature, earth curvature, lat lon, latitude, longitude, geographic, map layer, political map, borders, front line, fill, alignment layer, axis allied neutral, map lag, drag lag, pan, zoom, map shaped weird, map built wrong, sinusoidal, azimuthal, our map, engine map, viewer map, tactical map, world map, globe"
---

# Map rendering - drawing maps in our own engines

**Origin (the user 2026-12-07, rule):** "we need to project to equal earth still or how it was earlier, the entire point of the
curvature/real life location math is that we don't have to make render match the data." Also: "a general mapping skill ... that
isn't dominions related that covers this case" (the game-playing map skills kept answering our engine's map work).
For PLAYING someone else's game map, use map-usage, photo-map, map-camera instead.

## Rules
1. **Data is geographic, rendering is a projection.** Store and compute in lat/lon and true metres (distances and areas on the
   sphere/ellipsoid). The screen applies one display projection on top. A data-side change (e.g. each latitude's own east-west
   scale) must not change how the map looks; if it does, the render is reading the data plane directly. 4X engine: the
   standard is `Projects/Our Games/4x Game Engine/plans/map-drawing-standard.md`.
2. **Default display projection: Equal Earth** (the user 2026-12-06); others switchable (4X: P key, MapProjView.cs).
3. **Build shapes once in the drawing plane, draw under a plain matrix.** Every vertex goes lat/lon -> plane once per (date,
   projection version); pan and zoom are a transform, never a per-frame rebuild. A local affine of the view centre is exact only at
   the centre (whole-front views drift); use it only for small views. 4X pattern: TacOpLayer.cs OpGeo / OpPt / OpMatrix.
4. **A grid cell is not a screen rectangle** once the projection bends: build each cell or run from its four corners, each from its
   own lat/lon (the view1 sliver bug: a box from the north-west and south-east corners only).
5. **Coverage is data, not rendering.** A fill that stops at a straight line is often the data's extent (4X: the 1943 front grid
   only spans its listed towns). Check the data's box before blaming the projection.
6. **Lag: measure, by part.** CPU-seconds per drag from /proc/PID/stat (not top samples), each layer toggled off in turn; check
   the measuring tool moves the number first (NC-6). Machine memory pressure (builds, workers) feels like render lag: check `free`.
7. **Political / alignment layers:** holder per cell by date (region overrides, else the country's holder), alignment per holder by
   date (axis / allied / neutral); translucent, under the battle layers. Sources graded; PROPOSAL where from memory.

## Check a map change
A/B screenshots with the data switch on and off (same zoom); whole view and close view; the drag cost before and after.

## Fails when
- The data itself is in a projected grid (then rule 1 needs a conversion step first).
- A view spans the projection's seam or a pole (antimeridian handling).

## Related skills
churn-fix (lag by part), engine4x-tactical (the viewer), counterfactual-testing (the A/B), map-usage / photo-map / map-camera
(playing other games' maps), license-check (border and flag data), draw-map (schematic pictures of game boards)
