# Inferflow 2D & 3D Digital Media Pipeline

A comprehensive digital media asset pipeline built for Inferflow's AI research infrastructure, demonstrating proficiency across GIMP, Inkscape, Krita, Blender, Godot, and Libresprite.

## Overview

End-to-end digital asset generation pipeline covering pixel art, vector illustration, digital painting, photo compositing, 3D rendering, and game scene authoring.

## Tools & Demos

### Libresprite — Pixel Art
- 16×16px character sprite sheet
- 4-frame walk cycle animation
- Custom color palette per frame
- Pixel-perfect outline rendering

### Inkscape — Vector Illustration
- Bezier curve construction with node editing
- Layer-based compositing
- SVG shape primitives (polygon, path, ellipse)
- Gradient fills and stroke styling

### Krita — Digital Painting
- Landscape scene with brush texture simulation
- Layer blending modes
- Soft/hard brush simulation
- Color mixing and wet paint effects

### GIMP — Photo Compositing
- Multi-layer compositing pipeline
- Blend modes (Multiply, Screen, Overlay)
- Curves adjustment layers
- Selection masks and alpha channels

### Blender — 3D Rendering
- Ray-traced sphere primitives
- PBR material system (diffuse, metallic, glossy, emission)
- Multi-light HDR setup
- Shadow casting and ambient occlusion

### Godot — Game Scene
- 2D platformer scene with TileMap
- Node tree hierarchy (Camera2D, Player, Collectibles)
- Parallax background layers
- Pixel art character with collision shapes

## Pipeline

```
Libresprite → Inkscape → Krita → GIMP → Blender → Godot → AI Training Data
```

## Screenshot

![Digital Media Pipeline](screenshots/digital_media_pipeline.png)

## Tech Stack

- Python 3.12
- Pillow (pixel manipulation, image processing)
- NumPy (array-based rendering)
- Matplotlib (multi-panel visualization)

## Use Case

Built as part of Inferflow's AI training data generation pipeline — producing synthetic 2D/3D digital media assets for frontier model training across visual domains.
