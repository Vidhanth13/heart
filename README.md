# heart

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Three.js](https://img.shields.io/badge/Three.js-r160-000000?logo=three.js&logoColor=white)
![Python](https://img.shields.io/badge/Python-turtle-3776AB?logo=python&logoColor=white)
![No build step](https://img.shields.io/badge/build-none%20·%20open%20the%20file-success)

**A heart drawn three ways in code** — Python `turtle`, HTML canvas, and a 3D particle system in Three.js — all driven by the same heart curve. One equation, three engines, three very different feels.

## The heart, three ways

| | Python `turtle` | HTML canvas | Three.js (WebGL) |
|---|---|---|---|
| **File** | `heart_turtle.py` | `heart_canvas.html` | `heart_threejs.html` |
| **Idea** | thousands of outward pink strokes | 2 600 drifting, respawning particles | 40 000 particles through a 3D volume |
| **Motion** | draws itself, stroke by stroke | living, breathing, soft motion-blur | orbiting + a double-thump heartbeat |
| **Deps** | stdlib only | none | Three.js via CDN import-map |

<p align="center">
  <img src="media/heart-turtle.png"  width="32%" alt="Python turtle heart">
  <img src="media/heart-canvas.png"  width="32%" alt="HTML canvas heart">
  <img src="media/heart-threejs.png" width="32%" alt="Three.js particle heart">
</p>

<p align="center"><em>turtle · canvas · Three.js</em></p>

### In motion

<p align="center">
  <img src="media/heart-threejs.gif" width="45%" alt="Three.js particle heart, animated">
  <img src="media/heart-canvas.gif"  width="45%" alt="Canvas particle heart, animated">
</p>

## The maths

Every version uses the same parametric heart curve:

```
x(t) = 16·sin³(t)
y(t) = 13·cos(t) − 5·cos(2t) − 2·cos(3t) − cos(4t)
```

- **turtle** fires short lines from points on the curve, outward, in random pink shades — thousands of them give the "furry", alive look.
- **canvas** anchors particles to the curve, then lets them drift, fade and respawn, with a trailing fade for soft motion blur.
- **Three.js** scatters 40 000 particles through a 3D *volume* of the heart and pulses them on a sine wave — faster contraction, slower relax, so it beats like a real heart instead of just zooming.

## Run it

**Web pieces** — just open the file:

```bash
start heart_threejs.html      # Windows
open heart_threejs.html       # macOS
```

Or serve the folder:

```bash
python -m http.server 8000    # then visit http://localhost:8000
```

**Turtle piece** — Python 3, standard library only:

```bash
python heart_turtle.py
```

## License

MIT — see [LICENSE](LICENSE). Build something lovely with it.
