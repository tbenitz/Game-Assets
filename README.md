# Field Atlas · Game Assets

Browse 105 self-contained GLBs for city scenes and games. The collection is about 112 MB before compression. The viewer loads one selected model at a time.

**[Open the viewer](https://tbenitz.github.io/Game-Assets/)** · [Browse the catalog](catalog.json) · [File checksums](checksums.sha256)

## Explore

Search by model name, category, creator or action. Use the arrow keys to move through results. Drag to orbit, right-drag to pan and scroll or pinch to zoom. Press **R** to reset the view or **F** to toggle fullscreen.

For animated models, choose a clip, adjust playback speed, pause or drag the timeline. **Save GLB** downloads the model with its embedded textures and any included clips. **Copy GLB link** copies the direct URL for a game. The browser address links to the current preview.

| Collection | Files | What's included |
| --- | ---: | --- |
| [Posed NPCs](npcs) | 9 | Static pedestrians, shop staff, police and construction workers |
| [Animated crowds](npcs/crowd) | 55 | Stylized characters with the same 10 motions on a shared skeleton |
| [Animation library](animations) | 1 | Quaternius mannequin with 43 clips including a reference pose |
| [Vehicles](vehicles) | 9 | Sports car, police car, sedan, SUV, pickup, van, ambulance, taxi and bus |
| [Buildings](buildings) | 10 | House exteriors, apartments, shops, offices and civic buildings |
| [Streets](streets) | 10 | Road segment, traffic signals, street lights, barriers and street furniture |
| [Interiors](interiors) | 7 | Furniture, cabinets and shelving |
| [Props](props) | 4 | Wheel and tire, workbench, drill and hammer |

## Try a model

- [Animation library](https://tbenitz.github.io/Game-Assets/#UAL1_Standard) · [Download GLB](https://raw.githubusercontent.com/tbenitz/Game-Assets/main/animations/UAL1_Standard.glb)
- [Red sports car](https://tbenitz.github.io/Game-Assets/#red-sports-car) · [Download GLB](https://raw.githubusercontent.com/tbenitz/Game-Assets/main/vehicles/red-sports-car.glb)
- [Suburban house](https://tbenitz.github.io/Game-Assets/#suburban-family-house) · [Download GLB](https://raw.githubusercontent.com/tbenitz/Game-Assets/main/buildings/suburban-family-house.glb)

Each catalog record includes a path relative to the repository root, size, triangle count, SHA-256, creator, source and animation clip names. Check scale, pivots and collision before use. Buildings need separate interiors for walkthroughs. Cars need a driving controller and wheel setup. The mannequin uses a different skeleton from the crowds. Retarget clips before sharing them between rigs.

If Pages is unavailable, download [index.html](index.html) using **Download raw file** and open it in Chrome. Thumbnails and the viewer are bundled in the HTML. Online access is needed to load a selected GLB this way. For a fully local copy, serve the entire checkout with a static HTTP server. To publish on Pages, select **main** and **/ (root)** under [Settings → Pages](https://github.com/tbenitz/Game-Assets/settings/pages).

## Credits

The assets are provided under [CC0 1.0](CC0-1.0.txt). Trademarks and third-party rights are separate. This independent collection includes 49 static models from [Mint](https://mint.gg/free-3d-models), 55 animated characters from [Kayquer](https://github.com/kayquer/low-poly-characters-rigged-animated) and the [Quaternius Universal Animation Library](https://quaternius.com/packs/universalanimationlibrary.html) Standard edition via [Atelier](https://github.com/WaviestSun/atelier-packs/releases/tag/characters-1). The embedded Three.js library includes its MIT license in the viewer.

[Explore nature](https://tbenitz.github.io/Photoreal-Nature-3D/) · [Terrain materials](https://tbenitz.github.io/Photoreal-Terrain-PBR/) · [360° panoramas](https://tbenitz.github.io/Photoreal-Skies-HDRI/)
