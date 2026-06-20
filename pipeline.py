"""
Inferflow 2D & 3D Digital Media Pipeline
Covers: GIMP, Inkscape, Krita, Blender, Godot, Libresprite
Demonstrates: pixel art, vector graphics, digital painting,
              3D rendering, sprite animation, compositing
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import math, os

os.makedirs("/home/claude/digital-media/screenshots", exist_ok=True)
np.random.seed(42)

W, H = 1920, 1080
fig = plt.figure(figsize=(24, 13.5), facecolor='#0d0d14')
gs = gridspec.GridSpec(3, 4, figure=fig, hspace=0.35, wspace=0.25)

fig.text(0.5, 0.97, 'INFERFLOW — 2D & 3D Digital Media Pipeline',
         ha='center', va='top', color='#00d4ff', fontsize=16,
         fontweight='bold', fontfamily='monospace')
fig.text(0.5, 0.945, 'GIMP | Inkscape | Krita | Blender | Godot | Libresprite',
         ha='center', va='top', color='#cc88ff', fontsize=11, fontfamily='monospace')

def style_ax(ax, title, color='#00d4ff'):
    ax.set_title(title, color=color, fontsize=9, fontfamily='monospace', pad=4)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor(color)
        spine.set_linewidth(1.5)
    ax.set_facecolor('#080810')

# ── 1. LIBRESPRITE — Pixel Art Sprite Sheet ───────────────────────────────────
ax1 = fig.add_subplot(gs[0, 0])
style_ax(ax1, 'Libresprite — Pixel Art Sprite Sheet', '#ff88ff')

sprite_w, sprite_h = 16, 16
frames = 4
sheet = np.zeros((sprite_h, sprite_w * frames, 3), dtype=np.uint8)

palettes = [
    [(255,200,100),(220,160,80),(180,120,60),(255,100,100),(200,50,50)],
    [(100,200,255),(60,160,220),(40,120,180),(255,220,100),(220,180,60)],
    [(150,255,150),(100,220,100),(60,180,60),(255,150,150),(220,100,100)],
    [(255,150,255),(220,100,220),(180,60,180),(150,220,255),(100,180,220)],
]

for f in range(frames):
    pal = palettes[f]
    ox = f * sprite_w
    body_bounce = int(math.sin(f * math.pi / 2) * 1)

    # Body
    for y in range(6+body_bounce, 13+body_bounce):
        for x in range(4, 12):
            sheet[y, ox+x] = pal[0]
    # Head
    for y in range(2, 7):
        for x in range(5, 11):
            sheet[y, ox+x] = pal[0]
    # Eyes
    sheet[4, ox+6] = (40, 40, 40)
    sheet[4, ox+9] = (40, 40, 40)
    # Mouth
    sheet[5, ox+7] = (200, 80, 80)
    sheet[5, ox+8] = (200, 80, 80)
    # Outline
    for y in range(2, 13):
        for x in range(4, 12):
            if sheet[y, ox+x].tolist() != [0,0,0]:
                for dy, dx in [(-1,0),(1,0),(0,-1),(0,1)]:
                    ny, nx = y+dy, ox+x+dx
                    if 0<=ny<sprite_h and 0<=nx<sprite_w*frames:
                        if sheet[ny,nx].tolist() == [0,0,0]:
                            sheet[ny,nx] = (20,20,20)
    # Legs
    if f % 2 == 0:
        for y in range(12, 15):
            sheet[y, ox+5] = pal[2]
            sheet[y, ox+10] = pal[2]
    else:
        for y in range(12, 15):
            sheet[y, ox+6] = pal[2]
            sheet[y, ox+9] = pal[2]

# Scale up for visibility
from PIL import Image as PILImage
sprite_img = PILImage.fromarray(sheet)
sprite_img = sprite_img.resize((sprite_w*frames*8, sprite_h*8), PILImage.NEAREST)
ax1.imshow(np.array(sprite_img), aspect='auto')
ax1.text(0.02, 0.05, '16×16px | 4 frames | Walk cycle',
    transform=ax1.transAxes, color='white', fontsize=7, fontfamily='monospace')

# ── 2. INKSCAPE — Vector Graphics ─────────────────────────────────────────────
ax2 = fig.add_subplot(gs[0, 1])
style_ax(ax2, 'Inkscape — Vector Illustration', '#ffaa00')

# Draw SVG-style vector art
theta = np.linspace(0, 2*np.pi, 100)

# Background gradient
bg = np.zeros((200, 200, 3))
for y in range(200):
    for x in range(200):
        r = math.sqrt((x-100)**2 + (y-100)**2) / 141
        bg[y,x] = [0.1+0.2*r, 0.05+0.1*r, 0.3+0.2*(1-r)]
ax2.imshow(bg, extent=[0,1,0,1], aspect='auto', origin='lower')

# Vector shapes
colors_v = ['#ff6644', '#44aaff', '#44ff88', '#ffcc44', '#cc44ff']
for i, (r, angle, col) in enumerate(zip(
    [0.25, 0.18, 0.12, 0.08, 0.05],
    [0, 0.3, 0.6, 0.9, 1.2],
    colors_v)):
    sides = 3 + i
    pts = []
    for j in range(sides):
        a = angle + j * 2*math.pi/sides
        pts.append([0.5 + r*math.cos(a), 0.5 + r*math.sin(a)])
    poly = Polygon(pts, closed=True, facecolor=col, edgecolor='white',
                   linewidth=1.5, alpha=0.85)
    ax2.add_patch(poly)

# Bezier curves
for i in range(6):
    a = i * math.pi / 3
    r1, r2 = 0.3, 0.45
    x1 = 0.5 + r1*math.cos(a)
    y1 = 0.5 + r1*math.sin(a)
    x2 = 0.5 + r2*math.cos(a + 0.5)
    y2 = 0.5 + r2*math.sin(a + 0.5)
    ax2.plot([x1,x2], [y1,y2], color='white', alpha=0.4, lw=1)
    ax2.plot(x1, y1, 'o', color='#ffcc44', markersize=5)
    ax2.plot(x2, y2, 's', color='#44aaff', markersize=4)

ax2.set_xlim(0.05, 0.95)
ax2.set_ylim(0.05, 0.95)
ax2.text(0.02, 0.02, 'Vector paths | Bezier nodes | Layer compositing',
    transform=ax2.transAxes, color='white', fontsize=6, fontfamily='monospace')

# ── 3. KRITA — Digital Painting ───────────────────────────────────────────────
ax3 = fig.add_subplot(gs[0, 2])
style_ax(ax3, 'Krita — Digital Painting', '#ff4488')

# Generate painted landscape
paint = np.zeros((300, 400, 3), dtype=np.float32)

# Sky gradient
for y in range(180):
    t = y/180
    paint[y,:] = [0.1+0.4*t, 0.2+0.3*t, 0.6+0.3*t]

# Mountains
for x in range(400):
    h1 = int(80 + 60*math.sin(x*0.02) + 30*math.sin(x*0.05))
    h2 = int(120 + 40*math.sin(x*0.03+1) + 20*math.sin(x*0.08))
    for y in range(h1, 180):
        paint[y,x] = [0.25+0.1*(y-h1)/60, 0.35+0.1*(y-h1)/60, 0.45]
    for y in range(h2, 180):
        paint[y,x] = [0.3, 0.4+0.05*(y-h2)/40, 0.35]

# Ground
for y in range(180, 300):
    t = (y-180)/120
    paint[y,:] = [0.15+0.1*t, 0.35+0.1*t, 0.15]

# Add brush texture noise
noise = np.random.randn(*paint.shape) * 0.03
paint = np.clip(paint + noise, 0, 1)

# Sun
for y in range(300):
    for x in range(400):
        d = math.sqrt((x-320)**2 + (y-50)**2)
        if d < 25:
            paint[y,x] = np.clip(paint[y,x] + [0.9-d/30, 0.7-d/40, 0.1], 0, 1)
        elif d < 50:
            paint[y,x] = np.clip(paint[y,x] + [(50-d)/100, (50-d)/150, 0], 0, 1)

ax3.imshow(paint, aspect='auto')
ax3.text(0.02, 0.02, 'Digital brush | Layer blending | Texture painting',
    transform=ax3.transAxes, color='white', fontsize=6, fontfamily='monospace',
    bbox=dict(boxstyle='round', facecolor='black', alpha=0.5))

# ── 4. GIMP — Photo Compositing ───────────────────────────────────────────────
ax4 = fig.add_subplot(gs[0, 3])
style_ax(ax4, 'GIMP — Photo Compositing', '#44ccff')

comp = np.zeros((300, 400, 3), dtype=np.float32)

# Background layer
for y in range(300):
    for x in range(400):
        comp[y,x] = [0.05+x/800, 0.05+y/600, 0.2+x/600]

# Multiply blend layer
mask = np.zeros((300, 400), dtype=np.float32)
for y in range(300):
    for x in range(400):
        d = math.sqrt((x-200)**2 + (y-150)**2)
        mask[y,x] = max(0, 1 - d/180)

overlay = np.zeros((300, 400, 3), dtype=np.float32)
overlay[:,:,0] = 0.8 * mask
overlay[:,:,2] = 0.6 * mask
comp = np.clip(comp + overlay * 0.7, 0, 1)

# Screen blend
for y in range(300):
    for x in range(400):
        screen_val = math.sin(x*0.05) * math.cos(y*0.05) * 0.15
        comp[y,x] = np.clip(comp[y,x] + screen_val, 0, 1)

# Curves adjustment
comp[:,:,0] = np.power(comp[:,:,0], 0.8)
comp[:,:,2] = np.power(comp[:,:,2], 1.2)

ax4.imshow(comp, aspect='auto')

# Annotation overlays
rect = Rectangle((50, 60), 120, 80, fill=False, edgecolor='#ffff00', linewidth=1.5, linestyle='--')
ax4.add_patch(rect)
ax4.text(52, 58, 'Layer 1', color='#ffff00', fontsize=7, fontfamily='monospace')
rect2 = Rectangle((200, 100), 150, 100, fill=False, edgecolor='#00ff88', linewidth=1.5, linestyle=':')
ax4.add_patch(rect2)
ax4.text(202, 98, 'Adjustment', color='#00ff88', fontsize=7, fontfamily='monospace')
ax4.text(0.02, 0.02, 'Blend modes | Curves | Layer masks | Compositing',
    transform=ax4.transAxes, color='white', fontsize=6, fontfamily='monospace',
    bbox=dict(boxstyle='round', facecolor='black', alpha=0.5))

# ── 5. BLENDER — 3D Render ────────────────────────────────────────────────────
ax5 = fig.add_subplot(gs[1, 0:2])
style_ax(ax5, 'Blender — 3D Scene Rendering & Lighting', '#ff8844')

render = np.zeros((300, 600, 3), dtype=np.float32)

# Environment
for y in range(300):
    t = y/300
    render[y,:] = [0.05+0.1*t, 0.05+0.05*t, 0.15+0.1*t]

# Ground plane
for y in range(200, 300):
    t = (y-200)/100
    for x in range(600):
        cx = x-300
        render[y,x] = [0.15+0.1*t, 0.15+0.1*t, 0.2+0.05*t]

# 3D objects (ray-traced spheres)
objects = [
    (200, 160, 70, [0.9, 0.3, 0.1], 'diffuse'),
    (370, 170, 55, [0.2, 0.6, 0.9], 'metallic'),
    (490, 175, 45, [0.3, 0.9, 0.3], 'glossy'),
    (130, 180, 40, [0.9, 0.8, 0.1], 'emission'),
]

lights = [(50, 30, [1.0, 0.9, 0.7], 2.0), (550, 60, [0.3, 0.5, 1.0], 1.2)]

for y in range(300):
    for x in range(600):
        for ox, oy, r, col, mat in objects:
            dx, dy = x-ox, y-oy
            d2 = dx**2 + dy**2
            if d2 < r**2:
                d = math.sqrt(d2)
                nx_n, ny_n = dx/r, dy/r
                nz = math.sqrt(max(0, 1 - nx_n**2 - ny_n**2))
                total_light = [0.05, 0.05, 0.05]
                for lx, ly, lcol, lstr in lights:
                    ldx, ldy = lx-ox, ly-oy
                    ld = math.sqrt(ldx**2+ldy**2)
                    lnx, lny = ldx/ld, ldy/ld
                    diff = max(0, lnx*nx_n + lny*ny_n + 0.3*nz)
                    spec = max(0, diff)**8
                    for c in range(3):
                        total_light[c] += lcol[c]*lstr*(diff*0.7 + spec*0.5)

                if mat == 'metallic':
                    pixel = [min(1, total_light[c]*col[c]*1.5) for c in range(3)]
                elif mat == 'emission':
                    pixel = [min(1, col[c]*2.0 + total_light[c]*0.3) for c in range(3)]
                else:
                    pixel = [min(1, total_light[c]*col[c]) for c in range(3)]
                render[y,x] = pixel

                # Shadow
                if y > oy + int(r*0.3) and d2 < (r*1.3)**2:
                    shadow_alpha = (1 - (d2/(r*1.3)**2)) * 0.5
                    render[y,x] = [max(0, render[y,x][c] - shadow_alpha*0.3) for c in range(3)]

ax5.imshow(render, aspect='auto')
# Labels
for ox, oy, r, col, mat in objects:
    ax5.text(ox, oy-r-8, mat, color='white', fontsize=7,
        fontfamily='monospace', ha='center',
        bbox=dict(boxstyle='round', facecolor='black', alpha=0.6))

ax5.text(0.01, 0.04, 'Ray tracing | PBR materials | HDR lighting | Shadow casting',
    transform=ax5.transAxes, color='white', fontsize=7, fontfamily='monospace',
    bbox=dict(boxstyle='round', facecolor='black', alpha=0.5))

# ── 6. GODOT — Game Scene ─────────────────────────────────────────────────────
ax6 = fig.add_subplot(gs[1, 2:4])
style_ax(ax6, 'Godot — 2D Game Scene Editor', '#44ff88')

scene = np.zeros((300, 600, 3), dtype=np.float32)

# Sky
for y in range(200):
    t = y/200
    scene[y,:] = [0.3+0.3*t, 0.5+0.2*t, 0.9-0.2*t]

# Parallax clouds
for cx, cy, cw in [(80,40,80),(220,30,100),(400,50,90),(520,35,70)]:
    for y in range(300):
        for x in range(600):
            if abs(x-cx)<cw//2 and abs(y-cy)<20:
                d = math.sqrt(((x-cx)/(cw//2))**2 + ((y-cy)/20)**2)
                if d < 1:
                    alpha = (1-d)*0.8
                    scene[y,x] = [min(1,scene[y,x][0]+alpha*0.9),
                                   min(1,scene[y,x][1]+alpha*0.9),
                                   min(1,scene[y,x][2]+alpha*0.9)]

# Ground tiles
for y in range(200, 300):
    for x in range(600):
        tx, ty = x//40, (y-200)//30
        base = 0.3 + 0.05*(tx+ty)%2
        scene[y,x] = [base*0.5, base, base*0.4]

# Platform tiles
platforms = [(50,180,160,20), (250,160,120,20), (420,170,140,20)]
for px,py,pw,ph in platforms:
    for y in range(py,py+ph):
        for x in range(px,px+pw):
            if 0<=y<300 and 0<=x<600:
                scene[y,x] = [0.5, 0.35, 0.2]
    for x in range(px,px+pw):
        if 0<=py-1<300:
            scene[py-1,x] = [0.3, 0.6, 0.2]

# Player character (pixel art style)
px_,py_ = 140, 148
char_colors = {'body':[0.2,0.4,0.9],'skin':[0.9,0.7,0.5],'hair':[0.3,0.2,0.1]}
for y in range(py_,py_+30):
    for x in range(px_,px_+16):
        if 0<=y<300 and 0<=x<600:
            if y < py_+8:
                scene[y,x] = char_colors['hair']
            elif y < py_+14:
                scene[y,x] = char_colors['skin']
            else:
                scene[y,x] = char_colors['body']

# Collectibles
for cx,cy in [(100,155),(300,140),(460,150)]:
    for y in range(300):
        for x in range(600):
            if (x-cx)**2+(y-cy)**2 < 64:
                scene[y,x] = [1.0, 0.9, 0.1]

ax6.imshow(scene, aspect='auto')

# Scene tree overlay
tree_text = "Scene Tree\n├ Camera2D\n├ TileMap\n├ Player\n│  ├ Sprite\n│  └ CollisionShape\n└ Collectibles"
ax6.text(0.75, 0.95, tree_text, transform=ax6.transAxes,
    color='#00ff88', fontsize=6.5, fontfamily='monospace', va='top',
    bbox=dict(boxstyle='round', facecolor='#0a0a14', alpha=0.85, edgecolor='#00ff88'))
ax6.text(0.01, 0.04, 'GDScript | Node system | TileMap | Physics | Animation',
    transform=ax6.transAxes, color='white', fontsize=7, fontfamily='monospace',
    bbox=dict(boxstyle='round', facecolor='black', alpha=0.5))

# ── 7. Asset pipeline / workflow diagram ──────────────────────────────────────
ax7 = fig.add_subplot(gs[2, :])
ax7.set_facecolor('#080810')
ax7.set_xlim(0, 10)
ax7.set_ylim(0, 1)
ax7.set_xticks([])
ax7.set_yticks([])
for spine in ax7.spines.values():
    spine.set_edgecolor('#333355')

tools = [
    (0.6, 'Libresprite\nPixel Art', '#ff88ff'),
    (2.1, 'Inkscape\nVector', '#ffaa00'),
    (3.6, 'Krita\nPainting', '#ff4488'),
    (5.1, 'GIMP\nComposite', '#44ccff'),
    (6.6, 'Blender\n3D Render', '#ff8844'),
    (8.1, 'Godot\nGame Engine', '#44ff88'),
    (9.4, 'AI\nTraining\nData', '#ffffff'),
]

for i, (tx, label, col) in enumerate(tools):
    rect = FancyArrowPatch if i < len(tools)-1 else None
    box = Rectangle((tx-0.45, 0.2), 0.9, 0.6,
        facecolor=col+'22', edgecolor=col, linewidth=2, zorder=3)
    ax7.add_patch(box)
    ax7.text(tx, 0.5, label, ha='center', va='center',
        color=col, fontsize=7.5, fontfamily='monospace', fontweight='bold', zorder=4)
    if i < len(tools)-1:
        next_tx = tools[i+1][0]
        ax7.annotate('', xy=(next_tx-0.45, 0.5), xytext=(tx+0.45, 0.5),
            arrowprops=dict(arrowstyle='->', color='#555577', lw=1.5))

ax7.text(5.0, 0.07, 'Inferflow Digital Asset Pipeline — AI Training Data Generation',
    ha='center', color='#8888aa', fontsize=8, fontfamily='monospace')
style_ax(ax7, 'Asset Pipeline Workflow', '#8888ff')

out_path = "/home/claude/digital-media/screenshots/digital_media_pipeline.png"
plt.savefig(out_path, dpi=110, bbox_inches='tight',
    facecolor='#0d0d14', edgecolor='none')
plt.close()
print("✅ Digital media pipeline screenshot saved")
