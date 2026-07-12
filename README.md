# BHLab — Black Hole Lab

A real-time 3D black hole simulator, written in one Python file and powered
by [Taichi](https://www.taichi-lang.org/). It bends light around the black
hole the same way gravity does, so the shadow, the glowing ring and the
warped disk all come out of the physics — they are not painted on.

**Version:** v9.5 · **One file:** `black_hole_sim.py`

---

## What you can do

- Watch the glowing **accretion disk** swirl around the black hole, with one
  side brighter and bluer because that gas moves toward you at half the
  speed of light
- **Throw asteroids, planets and stars** at the hole and watch their orbits
  slowly decay until they fall in
- Turn on a background galaxy and line it up to see a full **Einstein ring**
- Run big events: the **birth of a black hole** from a dying star, two black
  holes **merging**, a star being **torn apart** by tides (TDE), two neutron
  stars colliding in a **kilonova**, and the hole slowly **evaporating**
  through Hawking radiation
- **Dive into the black hole** — a guided first-person trip through the
  event horizon, or a free mode where you fly the camera yourself
- Load **real black holes**: Cygnus X-1, Sagittarius A* and M87*, with their
  true masses and spins
- Read the **physics info box**: it explains what is happening on screen and
  shows the actual equations behind it

## How to run it

You need Python 3.9 or newer. A GPU is strongly recommended (the simulator
falls back to CPU at a lower resolution if needed).

```bash
pip install -r requirements.txt
python black_hole_sim.py
```

The **first** launch takes a while because the GPU code is being compiled.
Every launch after that is fast, because the result is cached.

### Libraries used

| Library | What it does here |
|---|---|
| [Taichi](https://github.com/taichi-dev/taichi) | Runs all the heavy math on the GPU: light bending, the disk, orbits, the window and UI |
| [NumPy](https://numpy.org/) | Moves data between Python and the GPU, and does the small helper math (orbit trails, overlays) |
| tkinter (comes with Python) | Reads your monitor size once, at startup |

### Optional settings

| Command | Effect |
|---|---|
| `BH_SIM_RES=1280x720 python black_hole_sim.py` | Higher quality (lower FPS) |
| `BH_SIM_CPU=1 python black_hole_sim.py` | Force CPU mode |

## The physics inside

The simulator uses "geometric units" (G = c = 1), a common trick in
relativity: it makes the equations simple, and one mass unit plays a black
hole of 10 Suns. Everything below is real physics, simplified just enough
to run in real time.

**Light** — every pixel is a light ray, traced step by step while gravity
bends it:

```
bend per step ~ (3/2) · Rs · h² / r⁵
```

Rays that come closer than about **2.6 Rs** are captured. That is the black
shadow you see — the simulator does not draw a black circle, the rays simply
never come back. Light can also orbit the hole at 1.5 Rs (the *photon
sphere*), which creates the thin bright ring hugging the shadow.

**The disk** — its brightness follows the standard accretion-disk model
(Novikov–Thorne): dark right at the inner edge, brightest in a ring just
outside it, fading outward. Its colors are real too: gas temperature falls
with distance (T ~ r^(-3/4)), and each pixel's color comes from that
temperature, shifted by two relativistic effects:

- **Doppler beaming** — gas moving toward you looks brighter and bluer,
  gas moving away looks dimmer and redder (`D = 1 / [γ(1 − β·μ)]`)
- **Gravitational redshift** — light climbing out of gravity loses energy
  (`g = √(1 − Rs/r)`)

**Spin** — a spinning (Kerr) black hole drags space around with it, which
skews the shadow and lets the disk survive closer to the hole (the inner
edge moves from 6M toward the horizon).

**Matter** — planets and stars move under the Paczyński–Wiita force
`a = −M/(r−Rs)²`, a well-known formula that reproduces the key behavior of
general relativity: the closest stable orbit sits at r = 6M, and anything
below that plunges in. Bodies passing through the disk feel gas drag, so
their orbits shrink over time. Get too close and tides stretch a body apart
("spaghettification", tidal force ~ 1/r³).

**Big events** —

- *Mergers:* two objects spiral together because gravitational waves carry
  energy away (`da/dt ∝ −1/a³`, Peters' law). They orbit faster and faster —
  the famous "chirp" — then merge and send out a ripple that visibly bends
  light.
- *Tidal disruption:* a star is shredded when it crosses the tidal radius
  `r_t = R★ · (M_hole/M_star)^(1/3)`. Before that it stays round — exactly
  as the math says.
- *Hawking evaporation:* smaller black holes are hotter (`T ~ 1/M`), so the
  hole shrinks slowly at first and then vanishes in a runaway flash
  (`M(t) = M₀(1 − t/τ)^(1/3)`). Sped up enormously: a real one would need
  ~10⁷⁰ years.
- *The dive:* your clock runs slower near the hole
  (`dτ/dt = √(1 − Rs/r)`) — the info box shows it live.

**What is approximated** — this is an educational visualization, not a
research code. Light and matter use simplified formulas that are tuned to
give the correct key numbers (shadow size, photon sphere, closest stable
orbit), rather than solving Einstein's full equations. Spin effects are
approximate, and the big events are sped up so you can watch them.

## Controls

**Main window:** everything is in the left panel.
Mouse: `left-drag` orbit · `right-drag` / `Q` / `E` zoom · `W A S D` pan.

**Fallback window** (opens automatically if the GPU window is unavailable):

| Key | Action | Key | Action |
|---|---|---|---|
| `1` `2` `3` | launch asteroid / planet / star | `G` | aim & launch (drag) |
| `F` | black hole formation | `B` | binary merger |
| `N` | pulsar merger | `M` | star torn apart (TDE) |
| `U` | neutron-star kilonova | `O` | donor star |
| `V` | dive into the hole | `I` | free dive |
| `H` | Hawking evaporation | `Y` | Einstein ring |
| `T` | orbit trails | `Z` | anatomy map |
| `X` | black background | `C` | clear objects |
| `SPACE` | pause | `J` / `K` | jets / disk on-off |
| `,` `.` | spin down / up | `[` `]` | mass down / up |
| `-` `=` | simulation speed | `ESC` | quit |

## Credits

Built with [Taichi](https://www.taichi-lang.org/). Inspired by the black
hole of *Interstellar* and the Event Horizon Telescope photos of M87* and
Sagittarius A*.
