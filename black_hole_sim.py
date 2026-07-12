"""
================================================================================
  BHLab v9.5 -- RELATIVISTIC 3D BLACK HOLE SIMULATOR (Taichi)
  Ray-marched gravitational lensing | volumetric disk & jets | drag-to-launch
  formation | binary/pulsar/giant-star/NS-NS mergers | Kerr spin | horizon
  dive + FREE dive | Einstein ring | Hawking evaporation | donor star
================================================================================

WHAT'S NEW IN V9.5
------------------
  * v9.4's window-sizing system removed by request: the window opens
    at the render resolution again, exactly like v9.3.
  * FPS: internal render resolution back at 540p (v9.3's 720p halved
    the frame rate) and the physics-info box now reuses the toggle /
    slider values the panel already read, instead of re-reading device
    fields every frame (each read is a GPU sync).
  * Raise quality manually with BH_SIM_RES=WxH if your GPU allows.

WHAT'S NEW IN V9.4
------------------
  * The REAL pixelation culprit found and fixed: the canvas stretches
    the rendered frame to the window with NEAREST-NEIGHBOUR sampling,
    so a maximised window showed blocky 2x2 staircases no matter how
    clean the render was. The window now opens near full-screen size
    and the frame is upscaled to it with a proper BILINEAR kernel.
  * FPS restored: the internal render resolution is back at 540p (the
    720p experiment halved the frame rate without fixing the blocks).
    Override with BH_SIM_RES=WxH / BH_SIM_WINDOW=WxH if you like.
  * WINDOW SIZE is adjustable: cycle the preset in the panel (saved to
    bh_sim_settings.json, applies on the next launch) or simply drag
    the window edges while running.

WHAT'S NEW IN V9.3
------------------
  * SHADOW-EDGE pixelation solved: pixels whose rays graze the hole
    (a true discontinuity -- a ray either falls in or whips around)
    now get a DOUBLE mask-weighted anti-alias pass, strongest in the
    chaotic winding zone; stars and the disk body stay pixel-crisp.
    Isolated speckle pixels: 229 -> 37 on the reference view.
  * GPU default resolution raised 540p -> 720p (less upscaling block-
    iness on large windows; override with BH_SIM_RES=WxH).
  * NOTE: the very first launch compiles the render kernel (Taichi);
    later launches reuse the offline cache and start much faster.
  * STUTTER FIX: all per-frame Taichi field writes from Python (TDE
    debris trail, donor stream) are batched into single from_numpy
    uploads, and the time-dilation read-back is cached (each of those
    used to force a device sync -> visible freezes during scenarios).
  * BLACK BACKGROUND toggle (X in the legacy window) for a clean view.
  * Richer sky: three star populations with colours, two faint distant
    galaxies, dust lanes threading the galactic band.
  * THE MATH: the physics-info box now shows the governing equations
    of whatever is active (Kepler III + Peters chirp, tidal radius,
    Hawking temperature, time dilation, beaming, Blandford-Znajek...).
  * ANATOMY MAP overlay (Z in legacy): colour-coded rings at the true
    event-horizon / photon-sphere / ISCO / disk-edge radii + legend.

WHAT'S NEW IN V9.2
------------------
  * The glassy translucent shell around the shadow is GONE: the
    plunging-region gas is now faint (the shadow-to-disk gap looks
    nearly empty, as in GRMHD renders), its texture matches the outer
    disk exactly at the ISCO, and the photon-sphere step refinement
    blends in smoothly instead of switching across a sphere.
  * DIVE now works even mid-formation: it fast-forwards the collapse
    and plunges into the newly formed hole.
  * "Back to the DEFAULT hole" button under FAMOUS BLACK HOLES and a
    "RESET everything to defaults" button under RENDER/PHYSICS.
  * v7.1 backup file removed (single-file release).

WHAT'S NEW IN V9.1
------------------
  * FREE DIVE (interactive): YOU pilot the camera into the hole with
    the normal zoom controls; aberration, blue-shift, the interior
    view and the final light-flood all react live to your radius.
  * DISK: the classic sheared-STREAK texture is back (v7.1 look) --
    now sampled with bounded rotation phases, so no moire builds up;
    the ISCO edge is filled smoothly (no more glassy rim circle).
  * Spin no longer dims the disk: higher spin -> higher radiative
    efficiency (real NT disks: ~6% -> ~32%), offsetting the deeper
    gravitational redshift of the shrunken inner disk.
  * DIVE polish: ends in a physically-motivated blue light-flood
    (infalling starlight piles up) instead of pixel chaos; interior
    ray steps refined; scripted descent stops at 0.3 Rs.
  * Donor star: limb darkening, two-scale granulation, tidally heated
    L1 nose, clumpy stream that heats up toward the disk.
  * Photon launcher removed (per user request).

WHAT'S NEW IN V9
----------------
  * NS-NS MERGER -> KILONOVA: two neutron stars chirp together and
    merge into a brand-new small black hole (GW170817 style); the
    ejecta flash is where gold and platinum are forged. Both stars are
    real point masses: light bends around them.
  * DONOR STAR (Cygnus X-1 mode): a Roche-lobe-filling blue supergiant
    streams gas through L1; the stream curls ahead (angular-momentum
    conservation) and keeps the disk fed and bright.
  * DIVE FIX: the button now always responds -- it shuts competing
    scenarios down automatically, and the fall starts with an ease-out
    so motion is felt immediately on click.
  * DISK REALISM: Novikov-Thorne radial flux  F ~ x^-3 (1 - 1/sqrt(x))
    (dark at the ISCO edge, bright ring at x = 49/36, dimming outward)
    plus a finer second turbulence scale.

WHAT'S NEW IN V8.1
------------------
  * EINSTEIN RING demo: switch on a background galaxy and press ALIGN --
    its light bends around the hole into a complete ring (drag slightly
    off-axis to watch the ring split into two lensed arcs).
  * FAMOUS BLACK HOLES: Cygnus X-1 (21 Msun), Sagittarius A* (4.3M Msun)
    and M87* (6.5B Msun) presets -- the sim is scale-free (G = c = 1),
    so a preset rescales the mass unit, sets the measured spin, and the
    panel/narrator show the real Rs (km or AU) and a fact card.
  * ORBIT TRAILS: launched bodies leave a fading sky-blue track, making
    the relativistic PERIAPSIS PRECESSION (rosette orbits) and the gas-
    drag inspiral plainly visible. Toggle in the panel (T in legacy).
  * HAWKING EVAPORATION: dM/dt = -K/M^2  ->  M(t) = M0 (1-t/T)^(1/3);
    the hole shrinks slowly, then runs away in a hot blue flash and is
    GONE (a real 10-Msun hole would need ~1e70 years).

WHAT'S NEW IN V8
----------------
  * MOVING MOIRE "WAVES" in the disk fixed: the gas texture is now
    advected with the local Keplerian rotation using two phase-reset
    noise samples cross-faded in time (flow noise), so the winding
    shear stays bounded and no interference patterns build up.
  * PHYSICAL DISK COLOURS: Shakura-Sunyaev temperature profile
    T ~ r^(-3/4), blue/red-shifted by the combined Doppler+gravity
    factor (D*g) and mapped through a blackbody colour ramp -- the
    approaching side is genuinely bluer AND brighter, the far edge
    cools to deep red.
  * GAS DRAG: launched bodies ploughing through the disk now feel
    rho*v_rel^2 drag against the local Keplerian flow, so orbits slowly
    circularise, decay and END in the hole (no more eternal orbits).
  * DIVE INTO THE HOLE: scripted first-person plunge -- past the last
    stable orbit and the photon sphere, through the horizon, down to
    the singularity, with aberration, blue-shift, live narration and
    automatic camera restore.
  * v7.1: high-mass disk ring artefacts fixed; real TDE tidal onset
    at r_t = R*(M/M*)^(1/3); quick launch bound + scaled spawn radius.
  * v7: PAUSE control; TDE core slides into the shadow; stronger spin.
  * v6: version stamp, top-right PHYSICS INFO narrator, ~21 s formation.
  * v5: per-frame fullscreen/resize aspect fix, Kerr-approx spin slider,
    solar-mass/km readout, live time-dilation readout.

PHYSICS (G = c = 1)
-------------------
  Rays:    d(dir)/ds = -(3/2) Rs h^2 / r^5 * r_vec   (Schwarzschild null
           geodesics; capture below b_crit = 2.598 Rs -> pitch-black shadow)
           + approximate Lense-Thirring frame dragging ~ 2 a M^2 / r^3
  Bodies:  Paczynski-Wiita  a = -M/(r-Rs)^2 r_hat  (exact ISCO r = 6M),
           vectorised RK4; tidal stretch ~ 2M/r^3 (spaghettification).
  Disk:    Doppler beaming D^3, gravitational redshift g = sqrt(1-Rs/r),
           plunging inflow inside the (spin-dependent) ISCO.
  Mergers: Peters-law shaped inspiral da/dt = -K/a^3; BH/BH and BH/pulsar
           mergers radiate a gravitational-wave shell that bends light.

CONTROLS (modern UI)
--------------------
  LMB drag . orbit    RMB drag / Q / E . zoom    W/A/S/D . pan
  Panel: object select -> Aim & launch / Quick launch / Clear,
         Formation / Binary / Pulsar / Giant-star (TDE) + PAUSE,
         BH spin, jets, disk, mass, physics info.

COMPATIBILITY WINDOW (auto-fallback if no Vulkan/Metal)
  1/2/3 select+quick-launch | G aim (drag) | F formation | B binary
  N pulsar | M giant-star TDE | V dive into the hole | J jets | K disk
  C clear | SPACE pause | , . spin | [ ] mass | - = speed | ESC quit

REQUIREMENTS:  pip install taichi     RUN:  python black_hole_sim.py
A GPU is strongly recommended; on CPU the resolution auto-lowers.
================================================================================
"""

import math
import os
import sys
import time
import traceback

# ---- friendly dependency check (so double-click users see a clear hint) --
try:
    import taichi as ti
    import numpy as np
except ImportError:
    print("=" * 62)
    print("  The 'taichi' library is not installed.")
    print("  Install it with:   python -m pip install taichi")
    print("=" * 62)
    input("Press Enter to close...")
    sys.exit(1)

# --------------------------------------------------------------------------
#  Init (GPU if available, otherwise CPU automatically)
# --------------------------------------------------------------------------
_HEADLESS = os.environ.get("BH_SIM_HEADLESS") == "1"

if os.environ.get("BH_SIM_CPU") == "1":
    ti.init(arch=ti.cpu, default_fp=ti.f32)
else:
    try:
        ti.init(arch=ti.gpu, default_fp=ti.f32)
    except Exception:
        print("[sim] No usable GPU backend found -> running on CPU.")
        ti.init(arch=ti.cpu, default_fp=ti.f32)

_ON_CPU = ti.lang.impl.current_cfg().arch == ti.x64


def _detect_screen():
    """Monitor size via tkinter (stdlib). Falls back to 1600x900."""
    try:
        import tkinter
        root = tkinter.Tk()
        root.withdraw()
        w, h = root.winfo_screenwidth(), root.winfo_screenheight()
        root.destroy()
        if w > 0 and h > 0:
            return w, h
    except Exception:
        pass
    return 1600, 900


_SCR_W, _SCR_H = _detect_screen()

if os.environ.get("BH_SIM_RES"):
    RES = tuple(int(v) for v in os.environ["BH_SIM_RES"].split("x"))
else:
    _base_h = 270 if _ON_CPU else 540
    _asp = _SCR_W / _SCR_H
    _w = int(_base_h * _asp / 2) * 2          # even width, monitor aspect
    RES = (min(max(_w, 480), 1760), _base_h)
    if _ON_CPU:
        print(f"[sim] CPU mode: resolution lowered to {RES[0]}x{RES[1]} "
              "(override with BH_SIM_RES=WxH)")

VERSION = "v9.5"
print(f"[sim] BHLab {VERSION}")

MAX_STEPS = 120 if _ON_CPU else 190    # ray-march steps per pixel
SCENE_R   = 78.0                       # everything lives inside this sphere
ESCAPE_R  = 81.0                       # receding rays beyond this -> sky
FOV       = math.radians(55)

MAX_OBJ   = 8
MAX_FLARE = 6

T_ASTEROID, T_PLANET, T_STAR = 0, 1, 2
OBJ_RADIUS = (0.35, 0.75, 1.35)
OBJ_NAMES  = ("Asteroid", "Planet", "Star")

# --------------------------------------------------------------------------
#  Device fields
# --------------------------------------------------------------------------
img     = ti.Vector.field(3, ti.f32, shape=RES)
img_tmp = ti.Vector.field(3, ti.f32, shape=RES)   # scratch for the AA pass
edge_mask = ti.field(ti.f32, shape=RES)  # 1 where the ray grazed the hole

bh_pos  = ti.Vector.field(3, ti.f32, shape=2)   # slot 1 = binary companion
bh_mass = ti.field(ti.f32, shape=2)
n_bh    = ti.field(ti.i32, shape=())

obj_pos     = ti.Vector.field(3, ti.f32, shape=MAX_OBJ)
obj_vel     = ti.Vector.field(3, ti.f32, shape=MAX_OBJ)
obj_type    = ti.field(ti.i32, shape=MAX_OBJ)
obj_active  = ti.field(ti.i32, shape=MAX_OBJ)
obj_stretch = ti.field(ti.f32, shape=MAX_OBJ)
obj_radius  = ti.field(ti.f32, shape=MAX_OBJ)
obj_seed    = ti.field(ti.f32, shape=MAX_OBJ)

flare_pos = ti.Vector.field(3, ti.f32, shape=MAX_FLARE)
flare_age = ti.field(ti.f32, shape=MAX_FLARE)   # < 0 -> inactive

# gravitational-wave ripple (blue, bends light)
gw_pos = ti.Vector.field(3, ti.f32, shape=())
gw_age = ti.field(ti.f32, shape=())             # < 0 -> inactive
# supernova shell (orange, emissive)
sn_age = ti.field(ti.f32, shape=())             # < 0 -> inactive

# proto-star for the formation sequence (emissive sphere at the origin)
proto_on   = ti.field(ti.i32, shape=())
proto_r    = ti.field(ti.f32, shape=())
proto_heat = ti.field(ti.f32, shape=())         # 0 = blue giant, 1 = dying red
proto_glow = ti.field(ti.f32, shape=())

# pulsar (spinning neutron star with lighthouse beams)
pul_on    = ti.field(ti.i32, shape=())
pul_pos   = ti.Vector.field(3, ti.f32, shape=())
pul_phase = ti.field(ti.f32, shape=())

# giant star for the tidal-disruption merger (BIGGER than the hole)
gs_on      = ti.field(ti.i32, shape=())
gs_pos     = ti.Vector.field(3, ti.f32, shape=())
gs_r       = ti.field(ti.f32, shape=())
gs_stretch = ti.field(ti.f32, shape=())
GS_TRAIL_N = 16                                  # glowing debris stream
gs_trail   = ti.Vector.field(3, ti.f32, shape=GS_TRAIL_N)
gs_trail_w = ti.field(ti.f32, shape=GS_TRAIL_N)

# quarter-resolution bloom buffers (cinematic glow post-process)
BLOOM_W, BLOOM_H = max(RES[0] // 4, 1), max(RES[1] // 4, 1)
bloom_a = ti.Vector.field(3, ti.f32, shape=(BLOOM_W, BLOOM_H))
bloom_b = ti.Vector.field(3, ti.f32, shape=(BLOOM_W, BLOOM_H))

# camera
cam_pos   = ti.Vector.field(3, ti.f32, shape=())
cam_fwd   = ti.Vector.field(3, ti.f32, shape=())
cam_right = ti.Vector.field(3, ti.f32, shape=())
cam_up    = ti.Vector.field(3, ti.f32, shape=())

# knobs
show_disk = ti.field(ti.i32, shape=())
show_jets = ti.field(ti.i32, shape=())
disk_gain = ti.field(ti.f32, shape=())
sim_clock = ti.field(ti.f32, shape=())

# 2-vertex line used to draw the aiming drag on screen (modern UI)
aim_verts = ti.Vector.field(2, ti.f32, shape=2)

# aspect ratio of the ACTUAL window, updated every frame: rays are generated
# with this ratio, so however the window is resized/maximised, the stretched
# image compensates and geometry stays correct (circles stay circles).
render_aspect = ti.field(ti.f32, shape=())

# black-hole spin parameter a in [0, 0.95] (Kerr, approximate)
bh_spin = ti.field(ti.f32, shape=())

# first-person horizon-dive visual controls
dive_on   = ti.field(ti.i32, shape=())  # 1 while the dive runs
dive_kill = ti.field(ti.f32, shape=())  # ray-capture radius / Rs
dive_blue = ti.field(ti.f32, shape=())  # blue-shift mix of infalling light
dive_fade = ti.field(ti.f32, shape=())  # global fade (blackout at r -> 0)
fov_mul   = ti.field(ti.f32, shape=())  # aberration: widens the view

# background galaxy for the Einstein-ring demonstration
gal_on  = ti.field(ti.i32, shape=())
GAL_DIR = (0.3188, 0.1993, 0.9266)      # unit direction of the galaxy

# sky on/off (pitch-black background for a clean view of the hole)
sky_on = ti.field(ti.i32, shape=())

# Hawking evaporation glow (temperature ~ 1/M: brighter+bluer as M drops)
hawk_glow = ti.field(ti.f32, shape=())
hawk_heat = ti.field(ti.f32, shape=())

# screen-space orbit trails (projected on the Python side each frame)
TRAIL_PTS = 240                          # stored points per object
MAX_TRAIL_SEGS = MAX_OBJ * (TRAIL_PTS - 1)
trail_verts = ti.Vector.field(2, ti.f32, shape=2 * MAX_TRAIL_SEGS)

# anatomy-map overlay: schematic rings at the physical radii
MAP_SEG = 48
map_ring_verts = [ti.Vector.field(2, ti.f32, shape=2 * MAP_SEG)
                  for _ in range(4)]
MAP_RING_COLORS = ((1.00, 0.36, 0.30),   # event horizon
                   (0.35, 0.90, 1.00),   # photon sphere
                   (0.45, 1.00, 0.50),   # ISCO
                   (1.00, 0.85, 0.40))   # disk outer edge
MAP_RING_HEX = (0xFF5C4D, 0x59E6FF, 0x73FF80, 0xFFD966)

# neutron-star pair (NS-NS kilonova merger scenario)
ns_on  = ti.field(ti.i32, shape=())
ns_pos = ti.Vector.field(3, ti.f32, shape=2)
NS_R = 0.34

# donor star feeding the hole through its Roche lobe (Cygnus X-1 mode)
don_on  = ti.field(ti.i32, shape=())
don_pos = ti.Vector.field(3, ti.f32, shape=())
DON_R = 2.6
DON_STREAM_N = 26
don_stream = ti.Vector.field(3, ti.f32, shape=DON_STREAM_N)


# ==========================================================================
#  Noise
# ==========================================================================
@ti.func
def hash3(p):
    q = ti.Vector([p.dot(ti.Vector([127.1, 311.7, 74.7])),
                   p.dot(ti.Vector([269.5, 183.3, 246.1])),
                   p.dot(ti.Vector([113.5, 271.9, 124.6]))])
    return ti.math.fract(ti.sin(q) * 43758.5453)


@ti.func
def vnoise(p):
    i = ti.floor(p)
    f = ti.math.fract(p)
    u = f * f * (3.0 - 2.0 * f)
    n = 0.0
    for dx in ti.static(range(2)):
        for dy in ti.static(range(2)):
            for dz in ti.static(range(2)):
                corner = i + ti.Vector([dx, dy, dz], dt=ti.f32)
                v = hash3(corner).x
                w = ((u.x if dx == 1 else 1.0 - u.x)
                     * (u.y if dy == 1 else 1.0 - u.y)
                     * (u.z if dz == 1 else 1.0 - u.z))
                n += v * w
    return n


@ti.func
def fbm(p):
    a, s, q = 0.5, 0.0, p
    for _ in ti.static(range(4)):
        s += a * vnoise(q)
        q = q * 2.03 + 11.7
        a *= 0.5
    return s


# ==========================================================================
#  Background: near-black space, crisp stars, very subtle dust
# ==========================================================================
@ti.func
def sky(d):
    col = ti.Vector([0.0, 0.0, 0.0])
    if sky_on[None] == 1:
        col = ti.Vector([0.0015, 0.0018, 0.004])
        # faint interstellar dust wisps (kept very dark on purpose)
        n1 = fbm(d * 3.1 + 5.0)
        wisp = ti.max(n1 * n1 - 0.30, 0.0)
        col += wisp * ti.Vector([0.020, 0.014, 0.032])
        # galactic band with dark dust lanes threading through it
        band = ti.exp(-(d.y * 2.2) ** 2)
        lane = 1.0 - 0.6 * ti.math.smoothstep(0.52, 0.72, fbm(d * 6.5 - 3.0))
        col += band * ti.Vector([0.020, 0.017, 0.024]) \
            * (0.4 + 0.6 * fbm(d * 5.0 + 2.0)) * lane
        # two faint far-away galaxies (fixed on the sky)
        for gdir, gsz in ti.static((((-0.615, 0.340, 0.712), 0.045),
                                    ((0.205, -0.503, 0.840), 0.030))):
            gv = ti.Vector([gdir[0], gdir[1], gdir[2]])
            dd2 = (d - gv).norm()
            if dd2 < 0.30:
                col += ti.Vector([0.55, 0.50, 0.44]) \
                    * (ti.exp(-(dd2 / gsz) ** 2) * 0.20
                       + ti.exp(-(dd2 / (gsz * 3.0)) ** 2) * 0.05)
        # optional bright galaxy: a compact source that the hole lenses
        # into a full EINSTEIN RING when observer-hole-galaxy align
        if gal_on[None] == 1:
            gd = ti.Vector([GAL_DIR[0], GAL_DIR[1], GAL_DIR[2]])
            dd = (d - gd).norm()
            if dd < 0.35:
                core = ti.exp(-(dd / 0.030) ** 2)
                halo = ti.exp(-(dd / 0.10) ** 2)
                tex = 0.7 + 0.6 * fbm(d * 40.0 + 9.0)
                col += (ti.Vector([1.30, 1.12, 0.85]) * core * 2.4
                        + ti.Vector([0.50, 0.46, 0.70]) * halo * 0.35) * tex
        # stars, three cell sizes: a handful of bright coloured ones,
        # some medium, and a dense sprinkle of faint ones
        for scale in ti.static((26.0, 48.0, 90.0)):
            cell = ti.floor(d * scale)
            h = hash3(cell)
            thresh = 0.975 if scale < 40.0 else \
                (0.938 if scale < 60.0 else 0.950)
            if h.x > thresh:
                centre = cell + 0.2 + 0.6 * ti.Vector([h.y, h.z, h.x])
                dd = (d * scale - centre).norm()
                amp = 3.2 if scale < 40.0 else (0.5 + 2.0 * h.z)
                s = ti.exp(-dd * dd * 70.0) * amp
                # blue-white / white / orange-red star colours
                tint = ti.Vector([0.75 + 0.5 * h.y,
                                  0.82 + 0.18 * h.z,
                                  0.80 + 0.5 * (1.0 - h.y)])
                col += s * tint
    return col


@ti.func
def bb_color(t):
    """Approximate blackbody hue for a normalised temperature t in [0,1]:
    deep red -> orange -> warm white -> blue-white (Planckian-locus-like)."""
    tt = ti.math.clamp(t, 0.0, 1.0)
    c = ti.Vector([0.0, 0.0, 0.0])
    if tt < 0.33:
        u = tt / 0.33
        c = ti.Vector([0.95, 0.10, 0.01]) * (1.0 - u) \
            + ti.Vector([1.00, 0.42, 0.08]) * u
    elif tt < 0.66:
        u = (tt - 0.33) / 0.33
        c = ti.Vector([1.00, 0.42, 0.08]) * (1.0 - u) \
            + ti.Vector([1.03, 0.90, 0.70]) * u
    else:
        u = (tt - 0.66) / 0.34
        c = ti.Vector([1.03, 0.90, 0.70]) * (1.0 - u) \
            + ti.Vector([0.72, 0.82, 1.35]) * u
    return c


# ==========================================================================
#  Physics
# ==========================================================================
@ti.func
def accel_massive(p):
    """Paczynski-Wiita from every active hole:  a = -M/(r-Rs)^2 r_hat."""
    a = ti.Vector([0.0, 0.0, 0.0])
    for k in range(n_bh[None]):
        rv = p - bh_pos[k]
        r = rv.norm()
        rs = 2.0 * bh_mass[k]
        dr = ti.max(r - rs, 1e-3)
        a += -bh_mass[k] / (dr * dr) * rv / ti.max(r, 1e-6)
    return a


@ti.kernel
def step_objects(dt: ti.f32):
    """Vectorised RK4 + tidal stretching + horizon consumption."""
    for i in range(MAX_OBJ):
        if obj_active[i] == 1:
            p, v = obj_pos[i], obj_vel[i]
            k1v = accel_massive(p);                  k1x = v
            k2v = accel_massive(p + 0.5 * dt * k1x); k2x = v + 0.5 * dt * k1v
            k3v = accel_massive(p + 0.5 * dt * k2x); k3x = v + 0.5 * dt * k2v
            k4v = accel_massive(p + dt * k3x);       k4x = v + dt * k3v
            obj_pos[i] = p + dt / 6.0 * (k1x + 2 * k2x + 2 * k3x + k4x)
            obj_vel[i] = v + dt / 6.0 * (k1v + 2 * k2v + 2 * k3v + k4v)

            # HYDRODYNAMIC GAS DRAG:  a = -k rho v_rel |v_rel|  against
            # the local gas flow. Two gas components (both are real
            # features of accreting systems):
            #   * the THIN DISK, dense, rotating 15% below Keplerian
            #     (pressure-supported gas orbits sub-Keplerian) -> a body
            #     on a "perfect" orbit still feels a headwind, so orbits
            #     circularise AND keep decaying instead of lasting forever;
            #   * a HOT CORONA / disk wind: a tenuous halo ~ e^(-r/7Rs),
            #     slowly rotating, that gently bleeds energy from bodies
            #     passing near the hole on wide eccentric orbits.
            # (No disk -> no gas -> no drag: vacuum orbits stay Keplerian.)
            if show_disk[None] == 1:
                for k in range(n_bh[None]):
                    rvk = obj_pos[i] - bh_pos[k]
                    rs_k = 2.0 * bh_mass[k]
                    if rs_k > 0.05:
                        rk = rvk.norm()
                        rxz = ti.sqrt(rvk.x * rvk.x + rvk.z * rvk.z)
                        r_out = 8.5 * rs_k
                        rho_d = 0.0
                        if rxz > 1.15 * rs_k and rxz < r_out:
                            hth = 0.16 * rs_k * (0.5 + rxz / r_out)
                            if ti.abs(rvk.y) < 3.0 * hth:
                                rho_d = ti.exp(-rvk.y * rvk.y
                                               / (hth * hth * 0.4)) \
                                    * (1.0 - rxz / r_out)
                        rho_h = 0.03 * ti.exp(-rk / (5.0 * rs_k))
                        rho = rho_d + rho_h
                        if rho > 1e-5:
                            tng = ti.Vector([-rvk.z, 0.0, rvk.x]) \
                                / ti.max(rxz, 1e-5)
                            v_kep = ti.sqrt(bh_mass[k]
                                            * ti.max(rxz, 0.3 * rs_k)) \
                                / ti.max(rxz - rs_k, 0.5)
                            wrot = (0.85 * rho_d + 0.60 * rho_h) / rho
                            vrel = obj_vel[i] - tng * v_kep * wrot
                            scale = ti.min(3.0 * rho * vrel.norm() * dt, 0.4)
                            obj_vel[i] -= scale * vrel

            rmin, rs_n = 1e9, 1.0
            for k in range(n_bh[None]):
                r = (obj_pos[i] - bh_pos[k]).norm()
                if r < rmin:
                    rmin, rs_n = r, 2.0 * bh_mass[k]
            if rmin < 3.0 * rs_n:                    # spaghettification zone
                tid = 2.0 * (rs_n * 0.5) / ti.max(rmin, 0.3) ** 3
                obj_stretch[i] = ti.min(obj_stretch[i] + 22.0 * tid * dt, 7.0)
            else:
                obj_stretch[i] = ti.max(obj_stretch[i] - 1.5 * dt, 1.0)

            if rmin < rs_n * 1.05 or rmin > 140.0:
                obj_active[i] = 0
                if rmin < rs_n * 1.05:
                    for f in range(MAX_FLARE):
                        if flare_age[f] < 0.0:
                            flare_pos[f] = obj_pos[i]
                            flare_age[f] = 0.0
                            break


@ti.kernel
def bloom_extract():
    """Grab bright pixels into a quarter-res buffer."""
    for i, j in bloom_a:
        c = img[ti.min(i * 4 + 1, RES[0] - 1), ti.min(j * 4 + 1, RES[1] - 1)]
        bloom_a[i, j] = ti.max(c - 0.58, 0.0)


@ti.kernel
def bloom_blur_ab():
    for i, j in bloom_b:
        acc = ti.Vector([0.0, 0.0, 0.0])
        wsum = 0.0
        for dx in ti.static(range(-2, 3)):
            for dy in ti.static(range(-2, 3)):
                wgt = ti.exp(-(dx * dx + dy * dy) / 4.0)
                ii = ti.math.clamp(i + dx, 0, BLOOM_W - 1)
                jj = ti.math.clamp(j + dy, 0, BLOOM_H - 1)
                acc += bloom_a[ii, jj] * wgt
                wsum += wgt
        bloom_b[i, j] = acc / wsum


@ti.kernel
def bloom_blur_ba():
    for i, j in bloom_a:
        acc = ti.Vector([0.0, 0.0, 0.0])
        wsum = 0.0
        for dx in ti.static(range(-2, 3)):
            for dy in ti.static(range(-2, 3)):
                wgt = ti.exp(-(dx * dx + dy * dy) / 4.0)
                ii = ti.math.clamp(i + dx, 0, BLOOM_W - 1)
                jj = ti.math.clamp(j + dy, 0, BLOOM_H - 1)
                acc += bloom_b[ii, jj] * wgt
                wsum += wgt
        bloom_a[i, j] = acc / wsum


@ti.kernel
def bloom_apply():
    """Add the blurred glow back on top (cinematic halo on the disk,
    jets, stars and flares)."""
    for px, py in img:
        bb = bloom_a[ti.min(px // 4, BLOOM_W - 1),
                     ti.min(py // 4, BLOOM_H - 1)]
        img[px, py] = ti.min(img[px, py] + bb * 0.55, 1.0)


@ti.kernel
def edge_aa():
    """Selective anti-aliasing around the shadow. The capture boundary
    is a true discontinuity (a ray either falls in or whips around), so
    neighbouring pixels can differ wildly there no matter how fine the
    march steps are; a 3x3 tent filter applied ONLY where rays grazed
    the hole smooths the crescents and the photon ring without touching
    stars or the disk body."""
    for px, py in img_tmp:
        img_tmp[px, py] = img[px, py]
    for px, py in img:
        if edge_mask[px, py] > 0.5:
            acc = ti.Vector([0.0, 0.0, 0.0])
            wsum = 0.0
            for dx in ti.static(range(-1, 2)):
                for dy in ti.static(range(-1, 2)):
                    wgt = (2.0 - ti.abs(dx)) * (2.0 - ti.abs(dy))
                    ii = ti.math.clamp(px + dx, 0, RES[0] - 1)
                    jj = ti.math.clamp(py + dy, 0, RES[1] - 1)
                    acc += img_tmp[ii, jj] * wgt
                    wsum += wgt
            # strong smoothing in the chaotic winding zone (mask = 2),
            # gentle elsewhere near the shadow (mask = 1)
            wb = 0.80 if edge_mask[px, py] > 1.5 else 0.45
            img[px, py] = img[px, py] * (1.0 - wb) + (acc / wsum) * wb


def render_frame():
    """Full frame: ray-march + double edge AA + bloom glow."""
    render()
    edge_aa()
    edge_aa()
    bloom_extract()
    bloom_blur_ab()
    bloom_blur_ba()
    bloom_apply()


@ti.kernel
def age_effects(dt: ti.f32):
    for f in range(MAX_FLARE):
        if flare_age[f] >= 0.0:
            flare_age[f] += dt
            if flare_age[f] > 1.6:
                flare_age[f] = -1.0
    if gw_age[None] >= 0.0:
        gw_age[None] += dt
        if gw_age[None] > 3.5:
            gw_age[None] = -1.0
    if sn_age[None] >= 0.0:
        sn_age[None] += dt
        if sn_age[None] > 6.5:
            sn_age[None] = -1.0


# ==========================================================================
#  Surface shading for celestial bodies
# ==========================================================================
@ti.func
def shade_body(kind, n, hitp, seed, to_cam):
    col = ti.Vector([0.0, 0.0, 0.0])
    q = hitp * 2.2 + seed * 17.3
    ldir = (bh_pos[0] - hitp).normalized()
    ndl = ti.max(n.dot(-ldir), 0.0) * 0.9 + 0.18

    if kind == T_ASTEROID:
        rock = fbm(q * 2.4)
        crater = ti.math.smoothstep(0.62, 0.75, fbm(q * 5.0 + 3.0))
        base = ti.Vector([0.42, 0.36, 0.30]) * (0.55 + 0.7 * rock)
        base *= 1.0 - 0.45 * crater
        col = base * ndl
    elif kind == T_PLANET:
        cont = fbm(q * 1.4)
        ocean = ti.Vector([0.05, 0.16, 0.42])
        land = ti.Vector([0.16, 0.38, 0.14]) * (0.7 + 0.6 * fbm(q * 4.0))
        surf = ocean if cont < 0.52 else land
        # small, subtle polar caps (only the very poles, blended softly)
        ice = ti.math.smoothstep(0.93, 0.99, ti.abs(n.y))
        surf = surf * (1.0 - 0.75 * ice) \
             + ti.Vector([0.9, 0.93, 0.97]) * 0.75 * ice
        cloud = ti.math.smoothstep(0.55, 0.8, fbm(q * 2.6 + 40.0))
        surf = surf * (1.0 - 0.6 * cloud) + ti.Vector([1.0, 1.0, 1.0]) * 0.6 * cloud
        rim = ti.pow(1.0 - ti.max(n.dot(to_cam), 0.0), 3.0)
        col = surf * ndl + ti.Vector([0.25, 0.45, 0.95]) * rim * 0.5
    else:                                             # star (emissive)
        gran = fbm(q * 3.0 + sim_clock[None] * 0.35)
        heat = 0.75 + 0.5 * gran
        col = ti.Vector([1.6, 1.05, 0.45]) * heat + \
              ti.Vector([1.0, 0.55, 0.2]) * ti.pow(1.0 - ti.max(n.dot(to_cam), 0.0), 2.0)
    return col
# ==========================================================================
#  THE RENDERER
# ==========================================================================
@ti.kernel
def render():
    for px, py in img:
        u = (px + 0.5) / RES[0] * 2.0 - 1.0
        v = (py + 0.5) / RES[1] * 2.0 - 1.0
        aspect = render_aspect[None]
        # relativistic aberration while diving: the view widens as the
        # infalling observer's speed grows (approximate, via the FOV)
        tanf = ti.tan(FOV * 0.5) * fov_mul[None]
        d = (cam_fwd[None] + cam_right[None] * (u * aspect * tanf)
             + cam_up[None] * (v * tanf)).normalized()
        p = cam_pos[None]

        col = ti.Vector([0.0, 0.0, 0.0])
        T = 1.0
        alive = 1
        ratio_min = 1e9        # closest approach to any hole, in units of Rs

        # ---- ZOOM FIX part 1: jump analytically over the empty space
        # between the camera and the scene sphere, so no march steps are
        # wasted (this is what made the hole vanish when zooming out).
        oc = p
        b_ = oc.dot(d)
        c_ = oc.dot(oc) - SCENE_R * SCENE_R
        if c_ > 0.0:                                  # camera outside scene
            disc = b_ * b_ - c_
            if disc <= 0.0:
                col = sky(d)                          # ray misses everything
                alive = 0
            else:
                t_in = -b_ - ti.sqrt(disc)
                if t_in > 0.0:
                    p += d * t_in
                else:
                    col = sky(d)
                    alive = 0

        # per-pixel dither breaks up disk banding; its amplitude scales
        # with Rs so it stays comparable to the in-disk march step at
        # high mass (fixed rings when viewing a heavy hole from above),
        # and shrinks when the camera is very close to the hole (dive),
        # where a large start offset would cause heavy speckle noise
        dith = ti.math.fract(ti.sin(px * 12.9898 + py * 78.233) * 43758.5453)
        near = ti.min(cam_pos[None].norm()
                      / ti.max(12.0 * bh_mass[0], 1e-3), 1.0)
        p += d * dith * 0.25 * ti.max(bh_mass[0], 1.0) * near

        for _ in range(MAX_STEPS):
            if alive == 0:
                continue

            rmin = 1e9
            rs_near = 1.0
            for k in range(n_bh[None]):
                rr = (p - bh_pos[k]).norm()
                if rr < rmin:
                    rmin = rr
                    rs_near = 2.0 * bh_mass[k]
            ratio_cur = rmin / ti.max(rs_near, 1e-4)
            if ratio_cur < ratio_min:
                ratio_min = ratio_cur

            dobj = 1e9
            for i in range(MAX_OBJ):
                if obj_active[i] == 1:
                    rel = p - obj_pos[i]
                    st = obj_stretch[i]
                    if st > 1.01:                     # spaghettified body
                        rad_dir = (obj_pos[i] - bh_pos[0]).normalized()
                        par = rel.dot(rad_dir)
                        perp = rel - par * rad_dir
                        rel = perp * ti.sqrt(st) + rad_dir * (par / st)
                    dobj = ti.min(dobj, rel.norm() - obj_radius[i])
            if proto_on[None] == 1:                   # collapsing star
                dobj = ti.min(dobj, (p - ti.Vector([0.0, 0.0, 0.0])).norm()
                              - proto_r[None])
            if pul_on[None] == 1:                     # neutron star
                dobj = ti.min(dobj, (p - pul_pos[None]).norm() - 0.42)
            if ns_on[None] == 1:                      # NS pair (kilonova)
                for q in ti.static(range(2)):
                    dobj = ti.min(dobj, (p - ns_pos[q]).norm() - NS_R)
            if don_on[None] == 1:                     # Roche-lobe donor:
                reld = p - don_pos[None]              # slightly egg-shaped,
                ddir = (bh_pos[0] - don_pos[None]).normalized()  # nose at L1
                pard = reld.dot(ddir)
                perpd = reld - pard * ddir
                reld = perpd * ti.sqrt(1.30) + ddir * (pard / 1.30)
                dobj = ti.min(dobj, reld.norm() - DON_R)
            if gs_on[None] == 1 and gs_r[None] > 0.05:  # giant star (TDE)
                relg = p - gs_pos[None]
                stg = gs_stretch[None]
                if stg > 1.01:
                    gdir = (bh_pos[0] - gs_pos[None]).normalized()
                    parg = relg.dot(gdir)
                    perpg = relg - parg * gdir
                    relg = perpg * ti.sqrt(stg) + gdir * (parg / stg)
                dobj = ti.min(dobj, relg.norm() - gs_r[None])

            # ---- ZOOM FIX part 2: distance-scaled step ceiling ------------
            ds_hi = 0.9
            if rmin > 20.0:
                ds_hi = ti.min(0.9 + (rmin - 20.0) * 0.14, 3.2)
            ds = ti.math.clamp(ti.min(0.22 * rmin, dobj + 0.03), 0.03, ds_hi)

            # refine near the photon sphere: light winds around the hole
            # here, so smaller steps -> a crisp photon ring + shadow edge.
            # The refinement BLENDS in smoothly -- a hard switch changes
            # the sampling statistics across a sphere and that boundary
            # itself becomes faintly visible as a glassy shell.
            if ratio_cur < 3.4:
                wref = 1.0 - ti.math.smoothstep(2.2, 3.4, ratio_cur)
                ds_f = 0.10 * rmin + 0.006
                ds = ti.min(ds, ds * (1.0 - wref) + ds_f * wref)
            # very fine steps in the winding zone (b ~ b_crit): rays here
            # are chaotically sensitive to tiny differences, and coarse
            # steps show up as speckle on the bright lensed arcs that hug
            # the shadow's edge
            if ratio_cur < 2.0:
                ds = ti.min(ds, 0.042 * rmin + 0.003)
            # while the camera is INSIDE the horizon rays behave
            # chaotically; much finer steps kill the pixel noise there
            if dive_kill[None] < 1.0 and ratio_cur < 2.2:
                ds = ti.min(ds, 0.05 * rmin + 0.004)

            # refine near the thin disk slabs (smooth gas, no banding)
            if show_disk[None] == 1:
                for k in range(n_bh[None]):
                    rv = p - bh_pos[k]
                    rs = 2.0 * bh_mass[k]
                    rxz = ti.sqrt(rv.x * rv.x + rv.z * rv.z)
                    if rxz > 1.05 * rs and rxz < 9.5 * rs:
                        hthick = 0.16 * rs * (0.5 + rxz / (8.5 * rs))
                        dplane = ti.abs(rv.y) - hthick
                        # trigger distance must exceed the largest possible
                        # march step (3.2), otherwise rays approaching a
                        # big-mass disk from above can leap across the thin
                        # slab between samples -> concentric ring artefacts
                        if dplane < 3.6:
                            ds = ti.min(ds, ti.max(0.28 * hthick, 0.02)
                                        + ti.max(dplane, 0.0) * 0.5)

            # ---- solid-surface hits --------------------------------------
            if dobj < 0.012:
                for i in range(MAX_OBJ):
                    if obj_active[i] == 1 and alive == 1:
                        rel = p - obj_pos[i]
                        st = obj_stretch[i]
                        if st > 1.01:
                            rad_dir = (obj_pos[i] - bh_pos[0]).normalized()
                            par = rel.dot(rad_dir)
                            perp = rel - par * rad_dir
                            rel = perp * ti.sqrt(st) + rad_dir * (par / st)
                        if rel.norm() - obj_radius[i] < 0.02:
                            nrm = rel.normalized()
                            col += T * shade_body(obj_type[i], nrm, p,
                                                  obj_seed[i], -d)
                            alive = 0
                if proto_on[None] == 1 and alive == 1:
                    rel = p
                    if rel.norm() - proto_r[None] < 0.03:
                        # collapsing star surface: blue giant -> dying red
                        heat = proto_heat[None]
                        gran = fbm(p * (2.0 + 4.0 / ti.max(proto_r[None], 0.4))
                                   + sim_clock[None] * 0.5)
                        hotc = ti.Vector([0.9, 1.05, 1.6])   # blue-white
                        redc = ti.Vector([1.6, 0.55, 0.18])  # red giant
                        base = hotc * (1.0 - heat) + redc * heat
                        col += T * base * (0.7 + 0.6 * gran) * proto_glow[None]
                        alive = 0
                if pul_on[None] == 1 and alive == 1:
                    if (p - pul_pos[None]).norm() - 0.42 < 0.03:
                        col += T * ti.Vector([2.0, 2.2, 3.0])   # NS surface
                        alive = 0
                if ns_on[None] == 1 and alive == 1:
                    for q in ti.static(range(2)):
                        if (p - ns_pos[q]).norm() - NS_R < 0.03 and alive == 1:
                            col += T * ti.Vector([1.8, 2.0, 2.9])
                            alive = 0
                if don_on[None] == 1 and alive == 1:
                    reld = p - don_pos[None]
                    ddir = (bh_pos[0] - don_pos[None]).normalized()
                    pard = reld.dot(ddir)
                    perpd = reld - pard * ddir
                    reld = perpd * ti.sqrt(1.30) + ddir * (pard / 1.30)
                    if reld.norm() - DON_R < 0.04:
                        nrm = reld.normalized()
                        mu = ti.max(nrm.dot(-d), 0.0)
                        limb = 0.42 + 0.58 * mu          # limb darkening
                        gran = fbm(p * 1.9 + sim_clock[None] * 0.35) \
                            + 0.35 * fbm(p * 5.5 + 3.0)  # 2-scale granules
                        base = ti.Vector([0.95, 1.10, 1.55]) \
                            * (0.65 + 0.45 * gran)
                        # the face pulled toward the hole is tidally
                        # heated and streams gas: a warm glowing nose
                        nose = ti.math.smoothstep(0.35, 0.95, nrm.dot(ddir))
                        base = base * (1.0 - 0.6 * nose) \
                            + ti.Vector([1.65, 0.85, 0.40]) * nose \
                            * (0.75 + 0.45 * gran)
                        col += T * base * limb * 1.25
                        alive = 0
                if gs_on[None] == 1 and gs_r[None] > 0.05 and alive == 1:
                    relg = p - gs_pos[None]
                    stg = gs_stretch[None]
                    if stg > 1.01:
                        gdir = (bh_pos[0] - gs_pos[None]).normalized()
                        parg = relg.dot(gdir)
                        perpg = relg - parg * gdir
                        relg = perpg * ti.sqrt(stg) + gdir * (parg / stg)
                    if relg.norm() - gs_r[None] < 0.04:
                        gran = fbm(p * 1.1 + sim_clock[None] * 0.4)
                        col += T * ti.Vector([1.55, 0.62, 0.22]) \
                               * (0.7 + 0.6 * gran)
                        alive = 0
                if alive == 0:
                    continue

            # ---- per-hole: capture, bending, disk ------------------------
            for k in range(n_bh[None]):
                rv = p - bh_pos[k]
                r = rv.norm()
                rs = 2.0 * bh_mass[k]
                # dive_kill is 1.02 normally; while the camera is inside
                # the horizon it drops so rays can traverse the interior
                # (light from outside DOES reach an infalling observer)
                if r < rs * dive_kill[None]:
                    alive = 0                          # pitch-black shadow
                if alive == 1:
                    h = rv.cross(d).norm()
                    bend = 1.0
                    if dive_on[None] == 1 and r < rs:
                        # while WE are inside the horizon, backward-traced
                        # rays must still be able to climb out: light from
                        # the outside universe genuinely reaches an
                        # infalling observer. Soften the (pseudo-Newtonian)
                        # bending smoothly below r = Rs, otherwise it
                        # diverges and swallows every ray -> black screen.
                        bend = (r / rs) ** 3
                    d += (-1.5 * rs * h * h / (r ** 5)) * rv * ds * bend

                    # APPROXIMATE KERR FRAME DRAGGING (Lense-Thirring):
                    # a spinning hole drags spacetime around its axis with
                    # angular strength ~ 2 J / r^3 (J = a M^2). Rays get an
                    # azimuthal push -> the shadow grows visibly lopsided
                    # at high spin. (Visual approximation, not full Kerr.)
                    sp_ = bh_spin[None]
                    if sp_ > 0.01:
                        rxz_d = ti.sqrt(rv.x * rv.x + rv.z * rv.z)
                        tang = ti.Vector([-rv.z, 0.0, rv.x]) \
                               / ti.max(rxz_d, 1e-4)
                        drag = 2.0 * sp_ * bh_mass[k] ** 2 / (r ** 3)
                        d += tang * drag * 3.8 * ds

                    if show_disk[None] == 1 and rs > 0.05:
                        rxz = ti.sqrt(rv.x * rv.x + rv.z * rv.z)
                        # spin pulls the ISCO (disk inner edge) inward:
                        # prograde orbits survive much closer to a spinning
                        # hole (r_isco: 6M at a=0 -> toward the horizon)
                        r_isco = ti.max(3.0 * rs * (1.0 - 0.72 * bh_spin[None]),
                                        1.30 * rs)
                        r_out = 8.5 * rs
                        r_edge = 1.15 * rs             # plunging flow reaches
                        hthick = 0.16 * rs * (0.5 + rxz / r_out)
                        if rxz > r_edge and rxz < r_out and ti.abs(rv.y) < hthick:
                            # FLOW NOISE: the gas texture is advected with
                            # the local Keplerian rotation Omega ~ r^(-3/2).
                            # A single winding phase would shear without
                            # bound and build moving moire patterns, so two
                            # samples with periodically reset phases are
                            # cross-faded (their shear stays bounded).
                            omk = 18.0 * ti.sqrt(ti.max(bh_mass[k], 1e-4)) \
                                / (rxz * ti.sqrt(rxz))
                            tp = sim_clock[None] / 3.0
                            f0 = ti.math.fract(tp)
                            f1 = ti.math.fract(tp + 0.5)
                            wB = ti.abs(f0 * 2.0 - 1.0)
                            thA = omk * (f0 - 0.5) * 3.0
                            thB = omk * (f1 - 0.5) * 3.0
                            sc = 1.9 / rs              # texture scales with Rs
                            cA, sA_ = ti.cos(thA), ti.sin(thA)
                            cB, sB_ = ti.cos(thB), ti.sin(thB)
                            qA = ti.Vector([(cA * rv.x + sA_ * rv.z) * sc,
                                            rv.y * 6.0 / rs,
                                            (-sA_ * rv.x + cA * rv.z) * sc])
                            qB = ti.Vector([(cB * rv.x + sB_ * rv.z) * sc,
                                            rv.y * 6.0 / rs,
                                            (-sB_ * rv.x + cB * rv.z) * sc])
                            swirl = fbm(qA) * (1.0 - wB) + fbm(qB) * wB
                            # fine azimuthal STREAKS (the classic sheared-
                            # flow look): polar coordinates, high radial
                            # frequency, advected with the SAME bounded
                            # rotation phases -> streaky but moire-free
                            ang_ = ti.atan2(rv.z, rv.x)
                            rr_ = rxz * 4.5 / rs
                            yy_ = rv.y * 3.0 / rs
                            streak = fbm(ti.Vector([rr_, (ang_ - thA) * 1.5,
                                                    yy_])) * (1.0 - wB) \
                                + fbm(ti.Vector([rr_, (ang_ - thB) * 1.5,
                                                 yy_])) * wB
                            dens = ti.exp(-rv.y * rv.y / (hthick * hthick * 0.4))
                            # ONE shared turbulence factor for the whole
                            # disk. The plunging zone once used a different
                            # formula, and that statistical seam at the
                            # ISCO read as a glassy translucent sphere
                            # around the shadow.
                            tex = (0.35 + 1.3 * swirl * swirl) \
                                * (0.55 + 0.90 * streak)
                            if rxz >= r_isco:
                                # Novikov-Thorne-like radial flux profile
                                #   F ~ x^-3 (1 - sqrt(1/x)),  x = r/r_isco:
                                # peaks in a bright ring at x = 49/36 and
                                # falls outward. A floor fills the inner
                                # edge so no hard rim shows at the ISCO.
                                x_ = rxz / r_isco
                                nt = x_ ** (-3.0) * (1.0 - 1.0 / ti.sqrt(x_))
                                fill = 0.30 * ti.max(1.0 - (x_ - 1.0) / 0.45,
                                                     0.0)
                                prof = ti.min(ti.max(nt / 0.0566, fill), 1.25)
                                fade = 1.0 - ti.math.smoothstep(
                                    0.75 * r_out, r_out, rxz)
                                dens *= prof * fade * tex
                            else:
                                # PLUNGING REGION: kept FAINT on purpose.
                                # The gap between the shadow and the disk's
                                # inner edge should look nearly EMPTY (as
                                # in GRMHD renders); a half-bright filling
                                # here reads as a glassy sphere hugging
                                # the shadow. Concave ramp: dark through
                                # most of the gap, rising to 0.32 at the
                                # ISCO = seamless with the outer floor.
                                pt = (rxz - r_edge) / (r_isco - r_edge)
                                dens *= (0.02 + 0.30 * pt ** 2.5) * tex
                            beta = ti.min(ti.sqrt(bh_mass[k] / rxz), 0.62)
                            tangent = ti.Vector([-rv.z, 0.0, rv.x]) / ti.max(rxz, 1e-5)
                            mu = tangent.dot(-d)
                            gam = 1.0 / ti.sqrt(1.0 - beta * beta)
                            D = 1.0 / (gam * (1.0 - beta * mu))
                            g = ti.sqrt(ti.max(1.0 - rs / ti.max(r, rs), 0.0))
                            # capping the beaming a bit tighter softens the
                            # razor-thin saturated arcs at the shadow edge
                            boost = ti.min((D * g) ** 3, 6.0)
                            # PHYSICAL COLOUR: Shakura-Sunyaev temperature
                            # profile T ~ r^(-3/4), then the OBSERVED
                            # temperature is shifted by the same combined
                            # Doppler+gravity factor D*g that beams the
                            # brightness -> approaching gas is bluer AND
                            # brighter, the receding rim cools to deep red
                            t_loc = (3.0 * rs / ti.max(rxz, 0.1)) ** 0.75
                            t_obs = t_loc * D * g
                            tn = ti.math.clamp((t_obs - 0.25) / 1.50, 0.0, 1.0)
                            # spin compensation: real disks radiate MORE
                            # efficiently around fast-spinning holes
                            # (eta: ~6% at a=0 -> ~32% near a=1), which
                            # offsets the deeper gravitational redshift
                            # of the shrunken inner disk
                            eff = 1.0 + 2.4 * bh_spin[None] * bh_spin[None]
                            emis = bb_color(tn) * dens * boost \
                                * disk_gain[None] * 2.6 * eff
                            # clamp the per-STEP contribution: one chaotic
                            # sample near the shadow edge can otherwise
                            # deposit a huge spike -> salt-and-pepper dots
                            col += T * ti.min(emis * ds, 0.35)
                            T *= ti.exp(-dens * 2.2 * ds)

                    # smooth volumetric jets (gaussian profile, no hard edge)
                    if show_jets[None] == 1 and rs > 0.05:
                        rxz = ti.sqrt(rv.x * rv.x + rv.z * rv.z)
                        ay = ti.abs(rv.y)
                        jl = ti.min(30.0 * rs, 72.0)   # long jets
                        if ay < jl:
                            base_on = ti.math.smoothstep(0.55 * rs, 1.4 * rs, ay)
                            cone = 0.40 * rs + 0.15 * ay
                            radial = ti.exp(-(rxz / cone) ** 2 * 2.4)
                            puff = fbm(ti.Vector([rv.x * 1.3,
                                                  rv.y * 0.4 - sim_clock[None]
                                                  * 5.0 * (1.0 if rv.y > 0 else -1.0),
                                                  rv.z * 1.3]))
                            # smooth fade at the tip: no visible truncation
                            tip = 1.0 - ti.math.smoothstep(0.70 * jl, jl, ay)
                            jd = radial * base_on * tip * (0.35 + 0.75 * puff) \
                                 * ti.exp(-ay / (0.70 * jl))
                            emis = (ti.Vector([0.40, 0.50, 1.35]) * jd
                                    + ti.Vector([0.9, 0.9, 1.2]) * jd * jd * 1.4) * 1.7
                            col += T * emis * ds
                            T *= ti.exp(-jd * 0.5 * ds)

            if alive == 1:
                # star coronas
                for i in range(MAX_OBJ):
                    if obj_active[i] == 1 and obj_type[i] == T_STAR:
                        dr = (p - obj_pos[i]).norm()
                        R0 = obj_radius[i]
                        if dr < 3.2 * R0:
                            glow = ti.exp(-(dr - R0) * 2.2) * 0.8
                            col += T * ti.Vector([1.2, 0.7, 0.3]) * glow * ds

                # proto-star corona (formation mode)
                if proto_on[None] == 1:
                    dr = p.norm()
                    R0 = proto_r[None]
                    if dr < R0 + 4.0:
                        heat = proto_heat[None]
                        gc = ti.Vector([0.8, 0.9, 1.4]) * (1.0 - heat) \
                           + ti.Vector([1.4, 0.6, 0.25]) * heat
                        glow = ti.exp(-(dr - R0) * 1.6) * 0.5 * proto_glow[None]
                        col += T * gc * glow * ds

                # Hawking radiation: a halo hugging the horizon that grows
                # brighter and bluer as the hole shrinks (T ~ 1/M)
                if hawk_glow[None] > 0.001:
                    rs0 = 2.0 * bh_mass[0]
                    dr = (p - bh_pos[0]).norm()
                    if dr < 6.0 * rs0 + 2.0:
                        ht = hawk_heat[None]
                        gc = ti.Vector([1.3, 0.75, 0.35]) * (1.0 - ht) \
                           + ti.Vector([0.85, 0.95, 1.55]) * ht
                        glow = ti.exp(-(dr - rs0) / (0.6 * rs0 + 0.15)) \
                            * hawk_glow[None]
                        col += T * gc * glow * 0.5 * ds

                # giant star: corona + glowing tidal debris stream
                if gs_on[None] == 1:
                    if gs_r[None] > 0.05:
                        drg = (p - gs_pos[None]).norm()
                        if drg < gs_r[None] + 5.0:
                            glow = ti.exp(-(drg - gs_r[None]) * 1.4) * 0.5
                            col += T * ti.Vector([1.4, 0.6, 0.25]) * glow * ds
                    for t_i in range(GS_TRAIL_N):
                        wgt = gs_trail_w[t_i]
                        if wgt > 0.02:
                            drt = (p - gs_trail[t_i]).norm()
                            rad_b = 0.6 + 1.4 * (1.0 - wgt)
                            if drt < rad_b * 2.6:
                                e = ti.exp(-(drt / rad_b) ** 2) * wgt
                                col += T * ti.Vector([1.45, 0.75, 0.30]) \
                                       * e * 0.5 * ds

                # NS pair: blue glow around each star
                if ns_on[None] == 1:
                    for q in ti.static(range(2)):
                        drn = (p - ns_pos[q]).norm()
                        if drn < 2.2:
                            col += T * ti.Vector([0.55, 0.65, 1.25]) \
                                * ti.exp(-(drn - NS_R) * 2.6) * 0.8 * ds

                # donor star: blue corona + clumpy orange gas stream that
                # heats up (brightens, yellows) as it nears the disk
                if don_on[None] == 1:
                    dr0 = (p - don_pos[None]).norm()
                    if dr0 < DON_R + 4.0:
                        col += T * ti.Vector([0.65, 0.80, 1.35]) \
                            * ti.exp(-(dr0 - DON_R) * 1.5) * 0.4 * ds
                    for t_i in range(DON_STREAM_N):
                        dst = (p - don_stream[t_i]).norm()
                        f_ = t_i / (DON_STREAM_N - 1.0)
                        rad_b = 0.30 + 0.48 * f_          # thin at L1
                        if dst < rad_b * 2.6:
                            clump = 0.60 + 0.70 * fbm(
                                p * 1.4 + ti.Vector([0.0, 0.0,
                                                     sim_clock[None] * 1.4]))
                            scol = ti.Vector([1.20, 0.58, 0.24]) \
                                * (1.0 - 0.5 * f_) \
                                + ti.Vector([1.40, 0.95, 0.55]) * 0.5 * f_
                            heat = 0.30 + 0.55 * f_
                            col += T * scol * ti.exp(-(dst / rad_b) ** 2) \
                                * clump * heat * ds

                # pulsar: glow + two sweeping lighthouse beams
                if pul_on[None] == 1:
                    rel = p - pul_pos[None]
                    dr = rel.norm()
                    if dr < 2.4:
                        col += T * ti.Vector([0.6, 0.7, 1.2]) \
                               * ti.exp(-(dr - 0.42) * 3.0) * 0.9 * ds
                    ph = pul_phase[None]
                    bdir = ti.Vector([ti.cos(ph), 0.30, ti.sin(ph)]).normalized()
                    for sgn in ti.static((1.0, -1.0)):
                        uu = rel.dot(bdir) * sgn
                        if uu > 0.45 and uu < 11.0:
                            perp = (rel - sgn * uu * bdir).norm()
                            bw = 0.05 + 0.07 * uu
                            wgt = ti.exp(-(perp / bw) ** 2) * ti.exp(-uu / 5.5)
                            col += T * ti.Vector([0.7, 0.85, 1.5]) * wgt * 0.55 * ds

                # disruption flares
                for f in range(MAX_FLARE):
                    if flare_age[f] >= 0.0:
                        a = flare_age[f]
                        dr = (p - flare_pos[f]).norm()
                        rad = 0.6 + a * 5.0
                        sh = ti.exp(-((dr - rad) / 0.8) ** 2) * ti.max(1.0 - a / 1.6, 0.0)
                        col += T * ti.Vector([1.5, 0.9, 0.4]) * sh * ds * 1.4

                # supernova shell (formation mode, slow majestic expansion)
                if sn_age[None] >= 0.0:
                    a = sn_age[None]
                    dr = p.norm()
                    shell = 1.0 + a * 7.0
                    w = ti.exp(-((dr - shell) / 1.6) ** 2) \
                        * ti.max(1.0 - a / 6.3, 0.0)
                    col += T * ti.Vector([1.6, 0.85, 0.35]) * w * 0.5 * ds
                    if dr < shell:                     # hot interior afterglow
                        col += T * ti.Vector([0.5, 0.25, 0.1]) \
                               * ti.max(1.0 - a / 1.2, 0.0) * 0.06 * ds

                # gravitational-wave ripple (bends passing light)
                if gw_age[None] >= 0.0:
                    a = gw_age[None]
                    dr = (p - gw_pos[None]).norm()
                    shell = a * 22.0
                    w = ti.exp(-((dr - shell) / 2.2) ** 2) \
                        * ti.max(1.0 - a / 3.5, 0.0)
                    if w > 0.002:
                        radial = (p - gw_pos[None]) / ti.max(dr, 1e-4)
                        d = (d + radial * w * 0.22
                             * ti.sin((dr - shell) * 2.6)).normalized()
                        col += T * ti.Vector([0.5, 0.6, 1.0]) * w * 0.045 * ds

                # the bending force is extreme deep inside the horizon:
                # renormalising the direction keeps the march stable there
                if dive_on[None] == 1:
                    d = d.normalized()
                p += d * ds
                # escape only while actually receding from the scene
                if p.norm() > ESCAPE_R and p.dot(d) > 0.0:
                    col += T * sky(d.normalized())
                    alive = 0

        # ---- end of march: if the step budget ran out AWAY from the
        # hole, blend in the sky (zoom fix). If it ran out while winding
        # near the photon sphere (closest approach < 1.75 Rs), the ray is
        # effectively captured -> keep it dark: this is exactly what makes
        # the photon ring edge crisp and the shadow physically correct.
        if alive == 1 and ratio_min > 1.75:
            col += T * sky(d.normalized())

        # graze mask for the double AA pass:
        # 2 = strong smoothing (chaotic winding zone), 1 = light, 0 = off
        m = 0.0
        if ratio_min < 3.2:
            m = 1.0
        if ratio_min < 2.9:
            m = 2.0
        edge_mask[px, py] = m
        # dive post-effects: infalling light blue-shifts, and everything
        # fades to black at the singularity
        bl = dive_blue[None]
        if bl > 0.001:
            lum = col.dot(ti.Vector([0.299, 0.587, 0.114]))
            col = col * (1.0 - bl) + ti.Vector([0.55, 0.70, 1.40]) * lum * bl
        col *= dive_fade[None]

        # ACES-approx filmic tonemap + gamma (nicer highlight roll-off)
        x = col * 0.72
        mapped = (x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14)
        img[px, py] = ti.math.clamp(mapped, 0.0, 1.0) ** (1.0 / 2.2)


# ==========================================================================
#  Python-side controllers
# ==========================================================================
class Camera:
    """Orbital camera: yaw/pitch around a target, zoomable, pannable."""

    def __init__(self):
        self.yaw, self.pitch = 0.6, 0.32
        self.dist = 46.0
        self.target = [0.0, 0.0, 0.0]
        self.min_dist = 6.0        # free-dive mode lowers this
        self._last = None

    def handle_mouse(self, window, panel_w=0.28, rotate_enabled=True):
        self.handle_mouse_raw(window.get_cursor_pos(),
                              window.is_pressed(ti.ui.LMB),
                              window.is_pressed(ti.ui.RMB),
                              panel_w, rotate_enabled)

    def handle_mouse_raw(self, cur, lmb, rmb, panel_w=0.0,
                         rotate_enabled=True):
        if (lmb or rmb) and self._last is not None:
            dx = cur[0] - self._last[0]
            dy = cur[1] - self._last[1]
            if lmb and rotate_enabled and cur[0] > panel_w:
                self.yaw -= dx * 3.4
                self.pitch = max(-1.45, min(1.45, self.pitch + dy * 2.6))
            if rmb:
                self.dist = max(self.min_dist,
                                min(150.0, self.dist * (1.0 - dy * 2.0)))
        self._last = cur if (lmb or rmb) else None

    def handle_keys(self, window, dt):
        self.handle_keys_raw(window.is_pressed, dt)

    def handle_keys_raw(self, pressed, dt):
        sp = 22.0 * dt
        fwd, right, up = self.basis()
        # zoom speed scales down near the hole so the free dive stays
        # controllable at sub-Rs distances
        zsp = min(30.0, 8.0 + 0.6 * self.dist) * dt
        if pressed('q'):
            self.dist = max(self.min_dist, self.dist - zsp)
        if pressed('e'):
            self.dist = min(150.0, self.dist + zsp)
        if pressed('w'):
            for i in range(3):
                self.target[i] += up[i] * sp
        if pressed('s'):
            for i in range(3):
                self.target[i] -= up[i] * sp
        if pressed('a'):
            for i in range(3):
                self.target[i] -= right[i] * sp
        if pressed('d'):
            for i in range(3):
                self.target[i] += right[i] * sp

    def basis(self):
        cy, sy = math.cos(self.yaw), math.sin(self.yaw)
        cp, sp = math.cos(self.pitch), math.sin(self.pitch)
        fwd = (-cp * sy, -sp, -cp * cy)
        right = (cy, 0.0, -sy)
        up = (fwd[1] * right[2] - fwd[2] * right[1],
              fwd[2] * right[0] - fwd[0] * right[2],
              fwd[0] * right[1] - fwd[1] * right[0])
        return fwd, right, up

    def eye(self):
        fwd, _, _ = self.basis()
        return tuple(self.target[i] - fwd[i] * self.dist for i in range(3))

    def upload(self):
        fwd, right, up = self.basis()
        cam_pos[None] = self.eye()
        cam_fwd[None] = fwd
        cam_right[None] = right
        cam_up[None] = tuple(-u for u in up)

    # -- unprojection: cursor (0..1, origin bottom-left) -> world ray ------
    def screen_ray(self, cur):
        fwd, right, up = self.basis()
        nup = tuple(-u for u in up)                    # same flip as kernel
        sx = (cur[0] * 2.0 - 1.0) * float(render_aspect[None]) \
             * math.tan(FOV / 2)
        sy = (cur[1] * 2.0 - 1.0) * math.tan(FOV / 2)
        d = [fwd[i] + right[i] * sx + nup[i] * sy for i in range(3)]
        n = math.sqrt(sum(c * c for c in d))
        return self.eye(), tuple(c / n for c in d)

    def world_to_screen(self, p):
        """Project a world point to cursor coords (0..1, v up);
        None if behind the camera."""
        fwd, right, up = self.basis()
        nup = tuple(-u for u in up)
        e = self.eye()
        rel = tuple(p[i] - e[i] for i in range(3))
        z = sum(rel[i] * fwd[i] for i in range(3))
        if z < 0.25:
            return None
        tanf = math.tan(FOV / 2)
        asp = float(render_aspect[None])
        x = sum(rel[i] * right[i] for i in range(3)) / (z * asp * tanf)
        y = sum(rel[i] * nup[i] for i in range(3)) / (z * tanf)
        return (0.5 + 0.5 * x, 0.5 + 0.5 * y)

    def world_to_screen_np(self, pts):
        """Vectorised world_to_screen for an (N,3) numpy array.
        Returns (screen (N,2), valid mask)."""
        fwd, right, up = self.basis()
        nup = tuple(-u for u in up)
        e = np.array(self.eye(), np.float32)
        rel = pts - e
        z = rel @ np.array(fwd, np.float32)
        ok = z > 0.25
        zs = np.where(ok, z, 1.0)
        tanf = math.tan(FOV / 2)
        asp = float(render_aspect[None])
        x = (rel @ np.array(right, np.float32)) / (zs * asp * tanf)
        y = (rel @ np.array(nup, np.float32)) / (zs * tanf)
        return np.stack([0.5 + 0.5 * x, 0.5 + 0.5 * y], axis=1), ok

    def cursor_on_disk_plane(self, cur):
        """Intersect the cursor's world ray with the y = 0 (disk) plane."""
        o, d = self.screen_ray(cur)
        if abs(d[1]) < 1e-4:                           # looking edge-on
            t = 24.0
        else:
            t = -o[1] / d[1]
            if t < 1.0 or t > 400.0:
                t = 24.0
        return (o[0] + d[0] * t, 0.0, o[2] + d[2] * t)


class AimLauncher:
    """Drag-to-launch: press = spawn point (on the disk plane),
    drag = direction, drag length = speed. Shared by both UIs."""

    def __init__(self):
        self.arming = False        # aim mode is on, waiting for a drag
        self.start_cur = None      # cursor at press
        self.start_world = None

    def toggle(self):
        self.arming = not self.arming
        self.start_cur = None

    def _drag_velocity(self, cam, cur):
        """Drag -> launch velocity, scaled to the local circular-orbit
        speed: short drag ~ 0.3 v_circ (infall), medium ~ v_circ (orbit),
        long ~ 1.55 v_circ (wide ellipse / escape)."""
        end_world = cam.cursor_on_disk_plane(cur)
        dvec = [end_world[i] - self.start_world[i] for i in range(3)]
        L = math.sqrt(sum(c * c for c in dvec))
        if L <= 1e-3:
            return None
        m = float(bh_mass[0])
        rs = 2.0 * m
        r = math.sqrt(sum(c * c for c in self.start_world)) or 1e-6
        v_circ = math.sqrt(max(m, 1e-4) * r) / max(r - rs, 0.5)
        speed = v_circ * min(max(L * 0.09, 0.30), 1.55)
        speed = min(speed, 0.80)                       # keep sub-luminal
        return tuple(c / L * speed for c in dvec)

    def update(self, cam, cur, lmb, launch_cb):
        """Returns True while it owns the mouse (disables orbit)."""
        if not self.arming:
            return False
        if lmb and self.start_cur is None:             # press: anchor
            self.start_cur = cur
            self.start_world = cam.cursor_on_disk_plane(cur)
        elif lmb and self.start_cur is not None:       # dragging: feedback
            aim_verts[0] = self.start_cur
            aim_verts[1] = cur
        elif (not lmb) and self.start_cur is not None:  # release: fire!
            vel = self._drag_velocity(cam, cur)
            if vel is not None:
                launch_cb(self.start_world, vel)
            self.start_cur = None
            self.arming = False
        return True


class Launcher:
    """Spawns celestial bodies (quick orbital spawn or aimed spawn)."""

    def __init__(self):
        self.count = 0

    def _slot(self):
        for i in range(MAX_OBJ):
            if obj_active[i] == 0:
                return i
        return -1

    def spawn_at(self, kind, pos, vel):
        i = self._slot()
        if i < 0:
            return False
        self.count += 1
        # never spawn inside the shadow: push out radially if needed
        rs = 2.0 * float(bh_mass[0])
        r = math.sqrt(sum(c * c for c in pos)) or 1e-6
        if r < 3.2 * rs:
            pos = tuple(c / r * 3.2 * rs for c in pos)
        obj_pos[i] = pos
        obj_vel[i] = vel
        obj_type[i] = kind
        obj_active[i] = 1
        obj_stretch[i] = 1.0
        obj_radius[i] = OBJ_RADIUS[kind]
        obj_seed[i] = (self.count * 0.618) % 1.0
        return True

    def quick_launch(self, kind, cam, speed_factor):
        _, right, _ = cam.basis()
        m = float(bh_mass[0])
        rs = 2.0 * m
        # spawn radius scales with the hole: near the disk's outer edge
        # (8.5 Rs), so the body visibly interacts with the hole at any mass
        R = max((6.5 + (self.count % 3) * 1.5) * rs, 8.0)
        px, pz = right[0] * R, right[2] * R
        py = ((self.count * 37) % 7 - 3) * 0.8
        r = math.sqrt(px * px + py * py + pz * pz)
        # Paczynski-Wiita circular speed:  M/(r-Rs)^2 = v^2/r
        v_circ = math.sqrt(max(m, 1e-4) * r) / max(r - rs, 1.0)
        # escape speed in the same potential:  v_esc = sqrt(2M/(r-Rs));
        # cap the launch just below it so every quick launch stays BOUND
        # (at full slider, 1.6 v_circ would otherwise exceed v_esc and
        # the body would sail away unaffected)
        v_esc = math.sqrt(2.0 * max(m, 1e-4) / max(r - rs, 1.0))
        v = min(v_circ * speed_factor, 0.95 * v_esc)
        tx, tz = -pz / r, px / r
        return self.spawn_at(kind, (px, py, pz), (tx * v, -0.02 * v, tz * v))


class Formation:
    """How a stellar-mass black hole is born, in five slow stages."""

    STAGES = ("",
              "1/5  Red supergiant: nuclear fuel is running out",
              "2/5  Iron core grows - fusion can no longer fight gravity",
              "3/5  CORE COLLAPSE - the core implodes in milliseconds",
              "4/5  SUPERNOVA - the shockwave blows the star apart",
              "5/5  Gravity wins: event horizon forms, disk settles")

    def __init__(self):
        self.stage = 0
        self.t = 0.0
        self.target_mass = 1.0

    @property
    def active(self):
        return self.stage > 0

    def finish_now(self):
        """Fast-forward: the hole forms instantly (used when the user
        wants to dive in without waiting for the whole sequence)."""
        if not self.active:
            return
        self.stage = 0
        proto_on[None] = 0
        sn_age[None] = -1.0
        gw_age[None] = -1.0
        bh_mass[0] = self.target_mass
        disk_gain_base[0] = 1.0

    def start(self, target_mass):
        self.stage, self.t = 1, 0.0
        self.target_mass = target_mass
        bh_mass[0] = 0.001                 # no hole yet
        disk_gain_base[0] = 0.0
        proto_on[None] = 1
        proto_r[None] = 6.5
        proto_heat[None] = 0.0
        proto_glow[None] = 1.0

    def update(self, dt):
        if not self.active:
            return
        self.t += dt
        if self.stage == 1:                # fuel runs out: swell + redden
            proto_heat[None] = min(self.t / 8.5, 1.0)
            proto_r[None] = 6.5 + 0.6 * math.sin(self.t * 1.0)
            if self.t > 9.0:
                self.stage, self.t = 2, 0.0
        elif self.stage == 2:              # iron core grows: the star
            # becomes unstable -- it dims and pulsates ever faster
            proto_heat[None] = 1.0
            proto_r[None] = 6.5 + 0.6 * math.sin(self.t * (1.2 + 0.7 * self.t))
            proto_glow[None] = 1.0 - 0.35 * min(self.t / 5.5, 1.0)
            if self.t > 6.0:
                self.stage, self.t = 3, 0.0
        elif self.stage == 3:              # core collapse (accelerating)
            k = min(self.t / 2.8, 1.0)
            proto_r[None] = 6.5 * (1.0 - k) ** 2 + 0.5
            proto_glow[None] = 0.65 + 4.0 * k * k     # final white flash
            if self.t > 3.0:
                self.stage, self.t = 4, 0.0
                proto_on[None] = 0
                sn_age[None] = 0.0                    # BOOM
                gw_age[None] = 0.0                    # core-bounce ripple
                gw_pos[None] = (0.0, 0.0, 0.0)
        elif self.stage == 4:              # supernova expands (slower now)
            bh_mass[0] = 0.02 + 0.10 * min(self.t / 5.5, 1.0)
            if self.t > 6.0:
                self.stage, self.t = 5, 0.0
        elif self.stage == 5:              # horizon grows, disk settles
            k = min(self.t / 8.5, 1.0)
            bh_mass[0] = 0.12 + (self.target_mass - 0.12) * k
            disk_gain_base[0] = k
            if self.t > 9.0:
                self.stage = 0             # done


class Binary:
    """Second black hole: Peters-law inspiral -> merger -> GW ripple."""

    def __init__(self, m_primary):
        self.active = False
        self.a = 26.0
        self.angle = 0.0
        self.m1 = m_primary
        self.m2 = 0.65 * m_primary

    def toggle(self, on, m_primary):
        self.active = on
        if on:
            self.a, self.angle = 26.0, 0.0
            self.m1, self.m2 = m_primary, 0.65 * m_primary
            n_bh[None] = 2
        else:
            n_bh[None] = 1
            bh_pos[0] = (0.0, 0.0, 0.0)

    def step(self, dt):
        if not self.active:
            return None
        mt = self.m1 + self.m2
        omega = math.sqrt(mt / self.a ** 3)
        self.angle += omega * dt * 8.0
        self.a -= (140.0 * mt ** 3 / self.a ** 3) * dt
        if self.a <= (2.0 * self.m1 + 2.0 * self.m2) * 1.1:   # MERGER
            merged = 0.95 * mt
            self.active = False
            n_bh[None] = 1
            bh_pos[0] = (0.0, 0.0, 0.0)
            bh_mass[0] = merged
            gw_pos[None] = (0.0, 0.0, 0.0)
            gw_age[None] = 0.0
            return merged
        f1, f2 = self.m2 / mt, self.m1 / mt
        c, s = math.cos(self.angle), math.sin(self.angle)
        bh_pos[0] = (self.a * f1 * c, 0.0, self.a * f1 * s)
        bh_pos[1] = (-self.a * f2 * c, 0.0, -self.a * f2 * s)
        bh_mass[0] = self.m1
        bh_mass[1] = self.m2
        return None


class PulsarMerger:
    """A spinning neutron star (lighthouse beams) inspirals into the hole,
    is tidally shredded near ~3 Rs, briefly super-feeds the disk and
    launches a gravitational-wave ripple."""

    def __init__(self):
        self.active = False
        self.a = 20.0
        self.angle = 0.0
        self.m_ns = 0.12

    def toggle(self, on):
        self.active = on
        pul_on[None] = 1 if on else 0
        if on:
            self.a, self.angle = 20.0, 0.0

    def step(self, dt, bh_m, boost):
        """Returns (new_bh_mass or None, disk_boost)."""
        if not self.active:
            return None, boost
        mt = bh_m + self.m_ns
        omega = math.sqrt(mt / self.a ** 3)
        self.angle += omega * dt * 8.0
        self.a -= (90.0 * mt ** 3 / self.a ** 3) * dt
        pul_phase[None] += 24.0 * dt                    # fast spin
        rs = 2.0 * bh_m
        if self.a <= max(3.0 * rs, 1.2):                # tidal disruption
            self.active = False
            pul_on[None] = 0
            # shredded star: flare + GW + the debris super-feeds the disk
            for f in range(MAX_FLARE):
                if flare_age[f] < 0.0:
                    flare_pos[f] = pul_pos[None]
                    flare_age[f] = 0.0
                    break
            gw_pos[None] = (0.0, 0.0, 0.0)
            gw_age[None] = 0.0
            return bh_m + 0.9 * self.m_ns, 2.6          # mass + disk boost
        c, s = math.cos(self.angle), math.sin(self.angle)
        pul_pos[None] = (self.a * c, 0.6 * math.sin(self.angle * 0.7),
                         self.a * s)
        return None, boost


class GiantMerger:
    """TIDAL DISRUPTION EVENT: a star BIGGER than the black hole itself
    inspirals, crosses the tidal radius and is shredded into a glowing
    debris stream that super-feeds the disk. (Real TDEs blaze for months
    but emit no detectable gravitational waves -- so this scenario ends
    in a brilliant flare rather than a spacetime ripple.)
    Phases: 1 approach | 2 disruption | 3 final plunge into the shadow
            | 4 stream drains."""

    def __init__(self):
        self.active = False
        self.a = 36.0
        self.angle = 0.0
        self.phase = 0
        self.t = 0.0
        self.trail_timer = 0.0
        self.plunge_a0 = 0.0
        self.plunge_r0 = 0.0
        self.m_star = 0.4              # star mass (G = c = 1 units)
        self._tr_p, self._tr_w = [], []

    def toggle(self, on):
        self.active = on
        gs_on[None] = 1 if on else 0
        if on:
            self.a, self.angle = 36.0, 0.0
            self.phase, self.t, self.trail_timer = 1, 0.0, 0.0
            gs_r[None] = 6.0                     # ~2.3x the shadow radius
            gs_stretch[None] = 1.0
            self._tr_p, self._tr_w = [], []
            gs_trail_w.from_numpy(np.zeros(GS_TRAIL_N, np.float32))

    def _tidal_radius(self, bh_m):
        # r_t = R_* (M_bh / M_*)^(1/3): inside this radius the hole's
        # tidal field beats the star's self-gravity and disruption begins
        return max(float(gs_r[None]), 1.0) \
            * (max(bh_m, 1e-3) / self.m_star) ** (1.0 / 3.0)

    def _tidal_stretch(self, bh_m):
        # linear tidal deformation: epsilon ~ (M_bh/M_*) (R_*/a)^3
        #                                   = (r_t/a)^3  exactly.
        # So the star stays essentially SPHERICAL far away (epsilon << 1)
        # and only elongates visibly once a approaches the tidal radius,
        # gently capped at 2.8x (no absurd spears).
        x = self._tidal_radius(bh_m) / max(self.a, 1e-3)
        return min(1.0 + x ** 3, 2.8)

    def step(self, dt, bh_m, boost):
        """Returns (new_bh_mass or None, disk_boost)."""
        if not self.active:
            return None, boost
        mt = bh_m + self.m_star
        omega = math.sqrt(mt / self.a ** 3)
        self.angle += omega * dt * 8.0
        rs = 2.0 * bh_m

        if self.phase == 1:                      # approach + inspiral
            self.a -= (60.0 * mt ** 3 / self.a ** 3) * dt + 1.2 * dt
            gs_stretch[None] = self._tidal_stretch(bh_m)
            # disruption starts AT the tidal radius (kept just outside the
            # plunge threshold so every phase is visible even at high mass)
            r_t = max(self._tidal_radius(bh_m),
                      2.6 * rs + 0.2 * float(gs_r[None]) + 1.5)
            if self.a < r_t:
                self.phase, self.t = 2, 0.0      # crossed the tidal radius
        elif self.phase == 2:                    # disruption while inspiraling
            self.t += dt
            self.a = max(self.a - 2.4 * dt * (1.0 + 1.5 * rs
                                              / max(self.a, rs)), 0.0)
            gs_r[None] = max(6.0 * math.exp(-0.30 * self.t), 1.2)
            gs_stretch[None] = self._tidal_stretch(bh_m)
            boost = min(boost + 0.9 * dt, 3.6)   # debris feeds the disk
            # the black circle you SEE (the shadow) has apparent radius
            # ~2.6 Rs; start the final plunge exactly at its edge, so the
            # star visibly crosses INTO the darkness before vanishing
            if self.a <= 2.6 * rs + 0.2 * float(gs_r[None]):
                self.phase, self.t = 3, 0.0
                self.plunge_a0 = self.a
                self.plunge_r0 = float(gs_r[None])
        elif self.phase == 3:                    # sliding into the shadow
            self.t += dt
            k = min(self.t / 1.4, 1.0)
            self.a = self.plunge_a0 + (rs * 0.95 - self.plunge_a0) * k
            gs_r[None] = self.plunge_r0 * (1.0 - k)      # shrinks as it sinks
            gs_stretch[None] = max(float(gs_stretch[None])
                                   - 1.2 * dt, 1.0)
            if k >= 1.0:
                self.phase, self.t = 4, 0.0
                gs_r[None] = 0.0                 # fully swallowed
                cc, ss = math.cos(self.angle), math.sin(self.angle)
                for f in range(MAX_FLARE):       # modest flare AT the horizon
                    if flare_age[f] < 0.0:
                        flare_pos[f] = (rs * 1.4 * cc, 0.0, rs * 1.4 * ss)
                        flare_age[f] = 0.0
                        break
        else:                                    # stream drains away
            self.t += dt
            gs_r[None] = 0.0
            if self.t > 2.5:
                self.active = False
                gs_on[None] = 0
                return bh_m + 0.25, boost        # the hole grew

        c, s = math.cos(self.angle), math.sin(self.angle)
        pos = (self.a * c, 0.0, self.a * s)
        gs_pos[None] = pos
        self.trail_timer += dt
        if self.trail_timer > 0.07:
            self.trail_timer = 0.0
            # trail kept as Python lists and uploaded in ONE batched
            # call: per-element field writes each cost a device round
            # trip and caused visible stutter during the TDE
            if self.phase in (2, 3):             # lay down stream blobs
                self._tr_p.insert(0, pos)
                self._tr_w = [1.0] + [w * 0.86 for w in self._tr_w]
                del self._tr_p[GS_TRAIL_N:]
                del self._tr_w[GS_TRAIL_N:]
            elif self.phase == 4:                # stream fades out
                self._tr_w = [w * 0.90 for w in self._tr_w]
            arr_p = np.zeros((GS_TRAIL_N, 3), np.float32)
            arr_w = np.zeros(GS_TRAIL_N, np.float32)
            n = len(self._tr_p)
            if n:
                arr_p[:n] = np.array(self._tr_p, np.float32)
                arr_w[:n] = np.array(self._tr_w, np.float32)
            gs_trail.from_numpy(arr_p)
            gs_trail_w.from_numpy(arr_w)
        return None, boost


class DiveMode:
    """Scripted first-person plunge into the black hole.

    The camera free-falls from its current distance: past the last stable
    circular orbit (3 Rs), the photon sphere (1.5 Rs), through the event
    horizon (1 Rs) and down toward the singularity, then fades to black
    and restores the previous camera. Physics shown along the way:
      * gravitational time dilation  d(tau)/dt = sqrt(1 - Rs/r)
      * relativistic aberration (the view widens as the fall speeds up)
      * inside the horizon light from outside still reaches you,
        increasingly blue-shifted; the tidal field grows ~ 1/r^3
    Phase durations (seconds of sim time):"""

    DUR = (6.0, 6.0, 5.0, 8.0, 3.0)          # approach/3Rs/1.5Rs/inside/end
    KEYS = (None, 3.0, 1.5, 1.0, 0.30)       # radial keyframes in Rs units

    def __init__(self):
        self.active = False
        self.t = 0.0
        self.phase = 0
        self.saved = None

    def start(self, cam):
        if self.active:
            return
        self.active = True
        self.t = 0.0
        self.phase = 0
        self.saved = (cam.dist, tuple(cam.target), cam.yaw, cam.pitch)
        cam.target = [0.0, 0.0, 0.0]

    def abort(self, cam):
        if not self.active:
            return
        self.active = False
        d0, tg, yaw, pitch = self.saved
        cam.dist, cam.target = d0, list(tg)
        cam.yaw, cam.pitch = yaw, pitch
        dive_on[None] = 0
        dive_kill[None] = 1.02
        dive_blue[None] = 0.0
        dive_fade[None] = 1.0
        fov_mul[None] = 1.0

    def update(self, dt, cam, mass, blocked=False):
        """dt = sim-time step (0 while paused). blocked aborts the dive
        (formation reset / binary second hole would break the script)."""
        if not self.active:
            return
        if blocked:
            self.abort(cam)
            return
        self.t += dt
        rs = max(2.0 * mass, 1e-3)
        r0 = max(self.saved[0] / rs, 4.0)     # start altitude, in Rs
        keys = (r0,) + self.KEYS[1:]

        t, phase = self.t, 0
        while phase < 4 and t > self.DUR[phase]:
            t -= self.DUR[phase]
            phase += 1
        self.phase = phase
        if phase >= 4 and t > self.DUR[4]:    # journey over: restore
            self.abort(cam)
            return

        if phase < 4:
            u = t / self.DUR[phase]
            if phase == 0:
                s = u * (2.0 - u)             # ease-OUT: the fall is felt
            else:                             # IMMEDIATELY on click
                s = u * u * (3.0 - 2.0 * u)   # smooth ease per segment
            r_rs = keys[phase] * (1.0 - s) + keys[phase + 1] * s
        else:
            r_rs = self.KEYS[4]
        # deep inside, infalling light piles up ever bluer and brighter:
        # a rising FLASH that whites the view out (and covers the
        # numerically chaotic deepest region), then darkness
        fade = 1.0 + 2.6 * min(max((1.0 - r_rs) / 0.7, 0.0), 1.0)
        if phase >= 4:                        # blackout at the singularity
            fade *= max(1.0 - t / self.DUR[4], 0.0)

        # camera altitude + view swing. Near the hole the shadow fills
        # the whole forward view (at the photon sphere it covers half
        # the sky), so the camera gradually turns toward the shadow's
        # EDGE, where the photon ring and the lensed universe remain
        # visible; once inside, it swings back to face the singularity.
        r_cam = max(r_rs * rs, 0.05)
        g_out = min(max((3.4 - r_rs) / 2.2, 0.0), 1.0)
        if r_rs < 1.0:
            g_out *= max((r_rs - self.KEYS[4]) / (1.0 - self.KEYS[4]), 0.0)
        gam = 1.30 * g_out                    # up to ~74 deg off-centre
        _, right, _ = cam.basis()
        off = r_cam * math.sin(gam)
        cam.dist = max(r_cam * math.cos(gam), 0.03)
        cam.target = [right[j] * off for j in range(3)]
        dive_on[None] = 1
        # only let rays traverse the interior once WE are inside, so the
        # shadow looks normal for the whole exterior approach
        dive_kill[None] = 1.02 if r_rs > 1.04 else 0.10
        # aberration ramps up below ~3 Rs (free-fall speed v/c grows)
        fov_mul[None] = 1.0 + 0.55 * min(max((3.0 - r_rs) / 2.0, 0.0), 1.0)
        # infalling light blue-shifts as we go deeper
        dive_blue[None] = 0.60 * min(max((1.25 - r_rs) / 1.0, 0.0), 1.0)
        dive_fade[None] = fade

    def info_lines(self, mass):
        rs = max(2.0 * mass, 1e-3)
        r_rs = cam_pos_r(rs)
        lines = []
        if self.phase == 0:
            lines += ["DIVE: engines off - free fall begins.",
                      "Gravity is not a force: you fall along",
                      "a geodesic of curved spacetime."]
        elif self.phase == 1:
            lines += ["Passing 3 Rs: the LAST STABLE ORBIT.",
                      "Below this, no free orbit can save you.",
                      "Aberration squeezes the sky ahead."]
        elif self.phase == 2:
            lines += ["1.5 Rs: THE PHOTON SPHERE.",
                      "Here light itself orbits in circles -",
                      "you could see the back of your own head."]
        elif self.phase == 3:
            lines += [">>> HORIZON CROSSED <<<",
                      "To outsiders you froze and faded forever.",
                      "Inside, 'toward the centre' is now a TIME",
                      "direction: the singularity is your future.",
                      "Outside starlight still falls in behind",
                      "you - compressed and blue-shifted.",
                      f"Tidal stress ~ 1/r^3: x{min(1.0 / max(r_rs, 0.05) ** 3, 999):.0f} vs horizon"]
        else:
            lines += ["THE SINGULARITY.",
                      "Curvature diverges; density -> infinite.",
                      "General relativity itself breaks down",
                      "here. Known physics ends. Goodbye!"]
        if r_rs > 1.001:
            tau = math.sqrt(max(1.0 - 1.0 / r_rs, 0.0))
            lines.append("")
            lines.append(f"r = {r_rs:.2f} Rs   your clock: {tau:.2f}x")
        else:
            lines.append("")
            lines.append(f"r = {r_rs:.2f} Rs   (inside the horizon)")
        return lines


def cam_pos_r(rs):
    """Camera distance from the origin, in units of Rs."""
    e = cam_pos[None]
    return float(math.sqrt(e[0] ** 2 + e[1] ** 2 + e[2] ** 2)) / rs


class NSMerger:
    """NS-NS MERGER -> KILONOVA. Two ~1.4-solar-mass neutron stars
    (each m = 0.14 sim units) inspiral by gravitational-wave emission
    (Peters da/dt ~ -mt^3/a^3, audible-style 'chirp' as omega rises),
    touch, and merge into a small black hole. The ejected neutron-rich
    debris flashes as a KILONOVA -- the event that forges gold and
    platinum (GW170817). Both stars ARE point masses in the bh slots,
    so light genuinely bends around them and launched bodies feel both."""

    M_NS = 0.14

    def __init__(self):
        self.active = False
        self.a = 15.0
        self.angle = 0.0
        self._saved_dj = None

    def toggle(self, on):
        self.active = on
        ns_on[None] = 1 if on else 0
        if on:
            self.a, self.angle = 15.0, 0.0
            n_bh[None] = 2
            bh_mass[0] = self.M_NS
            bh_mass[1] = self.M_NS
            # no accretion structures around a clean NS pair
            self._saved_dj = (int(show_disk[None]), int(show_jets[None]))
            show_disk[None] = 0
            show_jets[None] = 0
            self._place()
        else:
            n_bh[None] = 1
            bh_pos[0] = (0.0, 0.0, 0.0)
            if self._saved_dj is not None:
                show_disk[None], show_jets[None] = self._saved_dj
                self._saved_dj = None

    def _place(self):
        c, s = math.cos(self.angle), math.sin(self.angle)
        half = self.a * 0.5
        bh_pos[0] = (half * c, 0.0, half * s)
        bh_pos[1] = (-half * c, 0.0, -half * s)
        ns_pos[0] = bh_pos[0]
        ns_pos[1] = bh_pos[1]

    def step(self, dt):
        """Returns the new BH mass on merger, else None."""
        if not self.active:
            return None
        mt = 2.0 * self.M_NS
        omega = math.sqrt(mt / self.a ** 3)
        self.angle += omega * dt * 30.0          # rising chirp
        self.a -= (16400.0 * mt ** 3 / self.a ** 3) * dt
        if self.a <= 2.6 * NS_R:                 # surfaces touch: MERGER
            self.active = False
            ns_on[None] = 0
            n_bh[None] = 1
            bh_pos[0] = (0.0, 0.0, 0.0)
            merged = 0.95 * mt                   # ~5% radiated + ejected
            bh_mass[0] = merged
            gw_pos[None] = (0.0, 0.0, 0.0)
            gw_age[None] = 0.0
            sn_age[None] = 0.0                   # KILONOVA flash
            if self._saved_dj is not None:
                show_disk[None], show_jets[None] = self._saved_dj
                self._saved_dj = None
            return merged
        self._place()
        return None


class DonorStar:
    """CYGNUS X-1 MODE: a blue supergiant fills its Roche lobe; its
    outer layers spill through the inner Lagrange point and stream
    toward the hole, curving AHEAD of the orbit (infalling gas keeps
    its angular momentum, so it rotates faster as it falls) and keeping
    the accretion disk continuously fed and bright."""

    def __init__(self):
        self.active = False
        self.angle = 0.0
        self.a = 20.0

    def toggle(self, on):
        self.active = on
        don_on[None] = 1 if on else 0
        if on:
            self.angle = 0.0

    def step(self, dt, bh_m, boost):
        if not self.active:
            return boost
        rs = 2.0 * bh_m
        self.a = 8.5 * rs + DON_R + 0.8          # just outside the disk
        omega = math.sqrt((bh_m + 0.5) / self.a ** 3)
        self.angle += omega * dt * 8.0
        c, s = math.cos(self.angle), math.sin(self.angle)
        don_pos[None] = (self.a * c, 0.0, self.a * s)
        r_in = max(6.0 * rs, 1.0)
        # build the stream in numpy and upload in ONE batched call
        # (26 per-element field writes every frame caused stutter)
        f = np.linspace(0.0, 1.0, DON_STREAM_N)
        rr = (self.a - DON_R * 1.05) * (1.0 - f) + r_in * f
        aa = self.angle + 0.9 * f * f            # curls forward
        pts = np.stack([rr * np.cos(aa), np.zeros_like(rr),
                        rr * np.sin(aa)], axis=1).astype(np.float32)
        don_stream.from_numpy(pts)
        return max(boost, 1.7)                   # steady feeding


class Hawking:
    """HAWKING EVAPORATION (hugely sped up). Quantum pair production at
    the horizon makes a black hole radiate with temperature T ~ 1/M, so
    dM/dt = -K/M^2  ->  M(t) = M0 (1 - t/T_life)^(1/3): the hole shrinks
    slowly at first, then runs away and ends in a final flash. (For a
    real 10-solar-mass hole T_life ~ 1e70 years -- here it's 22 s.)
    After the burst the hole is GONE until the user rebuilds one."""

    DUR = 22.0

    def __init__(self):
        self.t = -1.0                       # < 0 -> idle
        self.m0 = 1.0
        self.gone = False                   # evaporated, nothing left

    @property
    def active(self):
        return 0.0 <= self.t < self.DUR

    @property
    def narrating(self):
        return self.active or self.gone

    def start(self, m0):
        self.t = 0.0
        self.m0 = max(m0, 0.5)
        self.gone = False

    def cancel(self):
        self.t = -1.0
        self.gone = False
        hawk_glow[None] = 0.0
        hawk_heat[None] = 0.0

    def update(self, dt):
        """Returns the current mass while it controls the hole, else None."""
        if self.gone:
            bh_mass[0] = 0.001
            return 0.001
        if self.t < 0.0:
            return None
        self.t += dt
        if self.t >= self.DUR:              # final burst
            self.t = -1.0
            self.gone = True
            bh_mass[0] = 0.001
            hawk_glow[None] = 0.0
            hawk_heat[None] = 0.0
            sn_age[None] = 0.0              # flash shell
            return 0.001
        frac = max(1.0 - self.t / self.DUR, 1e-6)
        m = self.m0 * frac ** (1.0 / 3.0)
        bh_mass[0] = m
        hawk_heat[None] = min(1.3 * self.t / self.DUR, 1.0)
        hawk_glow[None] = min(0.22 * (self.m0 / max(m, 0.02)) ** 1.5, 3.0)
        return m


def clear_objects():
    """Remove every launched body and any active flares."""
    for i in range(MAX_OBJ):
        obj_active[i] = 0
    for f in range(MAX_FLARE):
        flare_age[f] = -1.0


# disk brightness = user slider x transient boost (pulsar debris)
disk_gain_base = [1.0]


def reset_world(mass=1.0):
    n_bh[None] = 1
    bh_pos[0] = (0.0, 0.0, 0.0)
    bh_pos[1] = (1e5, 1e5, 1e5)
    bh_mass[0] = mass
    bh_mass[1] = 0.0
    for i in range(MAX_OBJ):
        obj_active[i] = 0
    for f in range(MAX_FLARE):
        flare_age[f] = -1.0
    gw_age[None] = -1.0
    sn_age[None] = -1.0
    proto_on[None] = 0
    pul_on[None] = 0
    gs_on[None] = 0
    show_disk[None] = 1
    show_jets[None] = 1
    disk_gain[None] = 1.0
    disk_gain_base[0] = 1.0
    sim_clock[None] = 0.0
    render_aspect[None] = RES[0] / RES[1]
    bh_spin[None] = 0.0
    dive_on[None] = 0
    dive_kill[None] = 1.02
    dive_blue[None] = 0.0
    dive_fade[None] = 1.0
    fov_mul[None] = 1.0
    gal_on[None] = 0
    sky_on[None] = 1
    hawk_glow[None] = 0.0
    hawk_heat[None] = 0.0
    ns_on[None] = 0
    don_on[None] = 0


FORMATION_DETAILS = {
    1: ("The star fused hydrogen for millions of years.",
        "Fuel is gone: it swells into a red supergiant."),
    2: ("An inert iron core builds up inside.",
        "Iron fusion EATS energy - the star is doomed."),
    3: ("The core implodes at ~25% light speed.",
        "Neutron pressure halts it; a shockwave rebounds."),
    4: ("The shock blasts the outer layers into space:",
        "a supernova, briefly outshining its galaxy."),
    5: ("The leftover core is too heavy to resist gravity.",
        "It collapses past its own horizon: a black hole."),
}

# real black holes: (solar masses, spin a). The sim is scale-free
# (G = c = 1), so a preset just rescales what "1 mass unit" means.
BH_PRESETS = (
    ("Cygnus X-1", 21.0, 0.95),
    ("Sagittarius A*", 4.3e6, 0.50),
    ("M87*", 6.5e9, 0.90),
)

PRESET_FACTS = {
    "Cygnus X-1": ("Cygnus X-1: the first black hole ever",
                   "identified (1971). A blue supergiant",
                   "feeds its disk. 21 solar masses."),
    "Sagittarius A*": ("Sgr A*: the 4.3-million-solar-mass hole",
                       "at the centre of OUR OWN galaxy,",
                       "26,000 light-years away (Nobel 2020)."),
    "M87*": ("M87*: 6.5 BILLION suns. The first black",
             "hole ever photographed - the EHT image",
             "of 2019 looks just like this view."),
}


def fmt_solar(solar):
    if solar >= 1e9:
        return f"{solar / 1e9:.1f} billion solar masses"
    if solar >= 1e6:
        return f"{solar / 1e6:.1f} million solar masses"
    return f"{solar:.0f} solar masses"


def fmt_rs(solar):
    km = solar * 2.95                       # Rs = 2.95 km per solar mass
    if km >= 3e7:
        return f"Rs = {km / 1.496e8:.0f} AU"
    if km >= 1e5:
        return f"Rs = {km / 1e6:.1f} million km"
    return f"Rs = {km:.0f} km"


TDE_DETAILS = {
    1: ("A star larger than the hole itself",
        "drifts too close..."),
    2: ("Near side pulled harder than far side:",
        "the star stretches, leaking a gas stream."),
    3: ("The stripped core crosses the shadow's",
        "edge and sinks toward the horizon."),
    4: ("The debris rains onto the disk, flaring",
        "as the hole swallows it and grows."),
}


def equation_lines(w0):
    """The governing equations of whatever is currently happening."""
    eq = []
    if w0.formation.active:
        eq = ["Rs = 2GM/c^2   (Schwarzschild radius)",
              "collapse when P_deg < GM^2/R^4"]
    elif w0.binary.active or w0.nsns.active or w0.pulsar.active:
        eq = ["omega^2 = G M_tot / a^3   (Kepler III)",
              "da/dt = -K M^3 / a^3   (Peters, GW)",
              "f_GW = omega/pi -> rising 'chirp'"]
    elif w0.giant.active:
        eq = ["r_t = R* (M_bh/M*)^(1/3)  tidal radius",
              "stretch eps = (r_t/a)^3   (linear tide)"]
    elif w0.hawking.narrating:
        eq = ["T_H = hbar c^3 / (8 pi G M k_B)",
              "dM/dt = -K/M^2  ->  t_life ~ M^3"]
    elif w0.dive.active or w0.free_dive:
        eq = ["dtau/dt = sqrt(1 - Rs/r)  (your clock)",
              "tidal accel ~ 2GM/r^3  (diverges)"]
    else:
        eq = ["light: d(dir)/ds = -(3/2)Rs h^2/r^5 rv",
              "gravity: a = -M/(r-Rs)^2   (P-Wiita)"]
        disk_on = w0.ui_disk if w0.ui_disk is not None \
            else int(show_disk[None]) == 1
        jets_on = w0.ui_jets if w0.ui_jets is not None \
            else int(show_jets[None]) == 1
        spin = w0.ui_spin if w0.ui_spin is not None else float(bh_spin[None])
        if disk_on:
            eq.append("disk: T ~ r^(-3/4);  I_obs = D^3 I_em")
            eq.append("      D = 1/[gamma (1 - beta mu)]")
        if jets_on:
            eq.append("jets: P ~ a^2 B^2 M^2  (Blandford-Znajek)")
        if spin > 0.05:
            eq.append("drag: Omega_LT = 2 G J / (c^2 r^3)")
    return ["", "--- THE MATH ---"] + eq


def build_info_lines(w0):
    """Live narration + equations for the top-right PHYSICS INFO box."""
    lines = _info_main(w0)
    lines += equation_lines(w0)
    if w0.show_map:
        lines += ["", "--- MAP RINGS (schematic) ---",
                  "red    event horizon   r = 1 Rs",
                  "cyan   photon sphere   r = 1.5 Rs",
                  "green  ISCO disk edge",
                  "yellow disk outer edge  8.5 Rs",
                  "(singularity = the centre point)"]
    return lines


def _info_main(w0):
    lines = []
    if w0.dive.active:
        return w0.dive.info_lines(w0.mass)
    if w0.free_dive:
        rs = max(2.0 * w0.mass, 1e-3)
        r_rs = cam_pos_r(rs)
        lines.append("FREE DIVE - you are the pilot.")
        lines.append("Zoom with RMB-drag or Q / E keys.")
        if r_rs > 3.0:
            lines.append("Approach: spacetime is still gentle.")
        elif r_rs > 1.5:
            lines.append("Below 3 Rs: no stable orbit exists;")
            lines.append("a real ship would need engines here.")
        elif r_rs > 1.02:
            lines.append("PHOTON SPHERE: light circles around")
            lines.append("you; the sky warps into a tunnel.")
        else:
            lines.append(">>> INSIDE THE HORIZON <<<")
            lines.append("Only a simulation can HOVER here -")
            lines.append("in reality every path leads inward.")
            lines.append("Infalling starlight piles up, blue")
            lines.append("and blinding, behind you.")
        if r_rs > 1.001:
            tau = math.sqrt(max(1.0 - 1.0 / r_rs, 0.0))
            lines.append("")
            lines.append(f"r = {r_rs:.2f} Rs   your clock: {tau:.2f}x")
        else:
            lines.append("")
            lines.append(f"r = {r_rs:.2f} Rs   (inside the horizon)")
        return lines
    if w0.aim.arming:
        lines.append("AIMING: drag length sets the speed")
        lines.append("Drag SIDEWAYS (tangent) to get an orbit;")
        lines.append("drag AT the hole to plunge straight in.")
        lines.append("")
    if w0.hawking.narrating:
        if w0.hawking.active:
            lines += ["HAWKING EVAPORATION (hugely sped up)",
                      "Vacuum pairs split at the horizon: one",
                      "falls in, one escapes as radiation.",
                      f"Mass {float(bh_mass[0]):.2f} and falling. T ~ 1/M:",
                      "smaller = HOTTER = faster... runaway!",
                      "(a real 10 Msun hole needs ~1e70 years)"]
        else:
            lines += ["GONE. The hole evaporated completely,",
                      "ending in a burst of gamma rays.",
                      "Run FORMATION (or pick a famous hole)",
                      "to build a new one."]
        return lines
    if w0.formation.active:
        st = w0.formation.stage
        lines.append(Formation.STAGES[st])
        lines += list(FORMATION_DETAILS.get(st, ()))
    elif w0.giant.active:
        ph = w0.giant.phase
        lines.append(("Giant star approaching", "TIDAL DISRUPTION",
                      "Falling into the shadow...",
                      "Debris stream")[ph - 1])
        lines += list(TDE_DETAILS.get(ph, ()))
    elif w0.binary.active:
        lines.append(f"Two black holes, separation {w0.binary.a:.1f}")
        lines.append("Gravitational waves carry energy away,")
        lines.append("so the orbit shrinks: an inspiral 'chirp'.")
    elif w0.pulsar.active:
        lines.append(f"Pulsar inspiral, orbit {w0.pulsar.a:.1f}")
        lines.append("A city-sized star spinning many times a")
        lines.append("second, sweeping lighthouse beams of light.")
    elif w0.nsns.active:
        lines.append(f"Two neutron stars, separation {w0.nsns.a:.1f}")
        lines.append("City-sized but heavier than the Sun.")
        lines.append("GW emission shrinks the orbit - a rising")
        lines.append("'chirp' - until they touch: KILONOVA!")
        lines.append("(gold & platinum are forged in the")
        lines.append("neutron-rich ejecta - like GW170817)")
    elif w0.donor.active:
        lines.append("ROCHE-LOBE FEEDING (Cygnus X-1 style)")
        lines.append("The supergiant's outer layers spill")
        lines.append("through the L1 point; the infalling gas")
        lines.append("keeps its angular momentum, curls ahead")
        lines.append("and keeps the disk fed and bright.")
    else:
        if w0.preset in PRESET_FACTS:
            lines += list(PRESET_FACTS[w0.preset])
            lines.append("")
        lines.append("Shadow: light captured below 2.6 Rs")
        lines.append("Thin ring: photons orbiting the hole")
        lines.append("Bright disk side: gas racing toward you")
        spin_i = w0.ui_spin if w0.ui_spin is not None \
            else float(bh_spin[None])
        gal_i = w0.ui_gal if w0.ui_gal is not None \
            else int(gal_on[None]) == 1
        if spin_i > 0.05:
            lines.append("Spin drags spacetime: lopsided shadow")
        if gal_i:
            lines.append("Background galaxy on: its light bends")
            lines.append("around the hole - a full EINSTEIN RING")
            lines.append("when it sits exactly behind the shadow.")
    if gw_age[None] >= 0.0:
        lines.append("")
        lines.append(">>> GRAVITATIONAL WAVE passing -")
        lines.append("    space itself is rippling! <<<")
    tau = w0.nearest_time_dilation()
    if tau is not None:
        lines.append("")
        lines.append(f"Nearest object's clock: {tau:.2f}x yours")
        lines.append("(gravity slows time near the horizon)")
    return lines


class World:
    """Shared per-frame stepping used by both UI loops."""

    def __init__(self):
        self.cam = Camera()
        self.launcher = Launcher()
        self.aim = AimLauncher()
        self.binary = Binary(1.0)
        self.pulsar = PulsarMerger()
        self.giant = GiantMerger()
        self.formation = Formation()
        self.dive = DiveMode()
        self.hawking = Hawking()
        self.nsns = NSMerger()
        self.donor = DonorStar()
        self.mass = 1.0
        self.sim_speed = 1.0
        self.launch_speed = 1.0
        self.sel = T_PLANET
        self.disk_slider = 1.0
        self.disk_boost = 1.0
        self.show_info = True
        self.paused = False
        self.mass_scale = 10.0      # solar masses per sim mass unit
        self.preset = None          # active famous-hole preset name
        self.show_trails = True
        self.trail_hist = [[] for _ in range(MAX_OBJ)]
        self.trail_timer = 0.0
        self.free_dive = False
        self.black_bg = False
        self.show_map = False
        self._tau_time = 0.0
        self._tau_cache = None
        # UI mirrors: the panel stashes the toggle/slider values it has
        # already read, so the info box doesn't re-read device fields
        # every frame (each read is a GPU sync)
        self.ui_disk = None
        self.ui_jets = None
        self.ui_gal = None
        self.ui_spin = None
        reset_world(self.mass)

    def clear_all(self):
        """Clear launched bodies and their trails."""
        clear_objects()
        self.trail_hist = [[] for _ in range(MAX_OBJ)]

    def reset_default_hole(self):
        """Back to the standard 10-solar-mass-per-unit hole, spin 0."""
        if self.binary.active or self.formation.active:
            return
        self.solo_scenario(None)
        self.preset = None
        self.mass_scale = 10.0
        self.mass = 1.0
        bh_mass[0] = 1.0
        bh_spin[None] = 0.0

    def reset_defaults(self):
        """Reset EVERYTHING (scenarios, sliders, toggles, objects) to the
        state the simulator starts in. Camera is left where it is."""
        self.formation.finish_now()
        self.formation.stage = 0
        self.solo_scenario(None)
        self.dive.abort(self.cam)
        self.set_free_dive(False)
        self.clear_all()
        self.mass, self.mass_scale, self.preset = 1.0, 10.0, None
        self.sim_speed = 1.0
        self.launch_speed = 1.0
        self.disk_slider = 1.0
        self.disk_boost = 1.0
        self.sel = T_PLANET
        self.show_trails = True
        self.show_info = True
        self.paused = False
        self.black_bg = False
        self.show_map = False
        self._tau_time = 0.0
        self._tau_cache = None
        reset_world(1.0)

    def map_ring_segments(self):
        """Screen-space segments for the anatomy rings, drawn in the
        disk plane at the true radii (schematic: not lensed)."""
        rs = max(2.0 * float(bh_mass[0]), 1e-3)
        spin = float(bh_spin[None])
        r_isco = max(3.0 * rs * (1.0 - 0.72 * spin), 1.30 * rs)
        out = []
        ang = np.linspace(0.0, 2.0 * np.pi, MAP_SEG + 1)
        for R in (1.0 * rs, 1.5 * rs, r_isco, 8.5 * rs):
            pts = np.stack([R * np.cos(ang), np.zeros_like(ang),
                            R * np.sin(ang)], axis=1).astype(np.float32)
            scr, ok = self.cam.world_to_screen_np(pts)
            verts = np.zeros((2 * MAP_SEG, 2), np.float32)
            good = ok[:-1] & ok[1:]
            verts[0::2][good] = scr[:-1][good]
            verts[1::2][good] = scr[1:][good]
            out.append(verts)
        return out

    def set_free_dive(self, on):
        """FREE DIVE: the user pilots the camera into the hole with the
        normal zoom controls; lensing, aberration, blue-shift and the
        interior view all react live to the camera's radius."""
        self.free_dive = on
        if on:
            self.dive.abort(self.cam)
        else:
            self.cam.min_dist = 6.0
            if self.cam.dist < 8.0:
                self.cam.dist = 14.0
            dive_on[None] = 0
            dive_kill[None] = 1.02
            dive_blue[None] = 0.0
            dive_fade[None] = 1.0
            fov_mul[None] = 1.0

    def update_free_dive(self):
        if not self.free_dive or self.dive.active:
            return
        rs = max(2.0 * self.mass, 1e-3)
        self.cam.min_dist = max(0.28 * rs, 0.05)
        self.cam.target = [0.0, 0.0, 0.0]
        r_rs = self.cam.dist / rs
        dive_on[None] = 1
        dive_kill[None] = 1.02 if r_rs > 1.04 else 0.10
        fov_mul[None] = 1.0 + 0.55 * min(max((3.0 - r_rs) / 2.0, 0.0), 1.0)
        dive_blue[None] = 0.60 * min(max((1.25 - r_rs) / 1.0, 0.0), 1.0)
        dive_fade[None] = 1.0 + 2.6 * min(max((1.0 - r_rs) / 0.7, 0.0), 1.0)

    def solo_scenario(self, keep=None):
        """Turn every scenario off except `keep` (called before starting
        one, so scenarios never fight over the hole)."""
        if keep != "binary":
            self.binary.toggle(False, self.mass)
        if keep != "pulsar":
            self.pulsar.toggle(False)
        if keep != "giant":
            self.giant.toggle(False)
        if keep != "nsns" and self.nsns.active:
            self.nsns.toggle(False)
            bh_mass[0] = self.mass
        if keep != "donor":
            self.donor.toggle(False)
        if keep != "hawking":
            self.cancel_hawking()

    def cancel_hawking(self):
        """Stop the evaporation; if the hole was already gone, restore a
        standard one so the next scenario has something to act on."""
        if self.hawking.gone:
            self.mass = 1.0
            bh_mass[0] = 1.0
        self.hawking.cancel()

    def apply_preset(self, name, solar, spin):
        """Famous-hole preset: rescale the mass unit + set the spin."""
        self.hawking.cancel()
        self.preset = name
        self.mass_scale = solar
        self.mass = 1.0
        if not (self.binary.active or self.formation.active):
            bh_mass[0] = 1.0
        bh_spin[None] = spin

    def align_to_galaxy(self):
        """Point the camera so the hole sits exactly in front of the
        background galaxy -> full Einstein ring."""
        gx, gy, gz = GAL_DIR
        self.cam.target = [0.0, 0.0, 0.0]
        self.cam.pitch = math.asin(max(-1.0, min(1.0, -gy)))
        cp = math.cos(self.cam.pitch)
        self.cam.yaw = math.atan2(-gx / cp, -gz / cp)
        self.cam.dist = max(min(self.cam.dist, 60.0), 24.0)

    def update_trails(self, dt):
        """Record orbit points; trails are drawn as screen-space lines."""
        self.trail_timer += dt
        if self.trail_timer < 0.25:
            return
        self.trail_timer = 0.0
        act = obj_active.to_numpy()
        pos = obj_pos.to_numpy()
        for i in range(MAX_OBJ):
            if act[i]:
                self.trail_hist[i].append(tuple(float(c) for c in pos[i]))
                if len(self.trail_hist[i]) > TRAIL_PTS:
                    self.trail_hist[i].pop(0)
            elif self.trail_hist[i]:
                self.trail_hist[i] = []

    def trail_segments(self):
        """(begin, end) screen-coord arrays for every trail segment."""
        segs_b, segs_e = [], []
        for hist in self.trail_hist:
            if len(hist) > 1:
                pts = np.array(hist, np.float32)
                scr, ok = self.cam.world_to_screen_np(pts)
                good = ok[:-1] & ok[1:]
                if good.any():
                    segs_b.append(scr[:-1][good])
                    segs_e.append(scr[1:][good])
        if not segs_b:
            return None, None
        return np.concatenate(segs_b), np.concatenate(segs_e)

    def nearest_time_dilation(self):
        """d(tau)/dt = sqrt(1 - Rs/r) for the launched object closest
        to the hole (None if nothing is flying). Cached for 0.2 s: the
        field read-back forces a device sync, so doing it every frame
        contributed to stutter."""
        now = time.time()
        if now - self._tau_time < 0.2:
            return self._tau_cache
        self._tau_time = now
        act = obj_active.to_numpy()
        if act.sum() == 0:
            self._tau_cache = None
            return None
        pos = obj_pos.to_numpy()
        rs = 2.0 * float(bh_mass[0])
        best = None
        for i in range(MAX_OBJ):
            if act[i]:
                r = float(np.linalg.norm(pos[i]))
                best = r if best is None else min(best, r)
        if best is None or best <= rs:
            self._tau_cache = 0.0
        else:
            self._tau_cache = math.sqrt(max(1.0 - rs / best, 0.0))
        return self._tau_cache

    def launch_aimed(self, pos, vel):
        self.launcher.spawn_at(self.sel, pos, vel)

    def step(self, dt):
        self.dive.update(0.0 if (self.paused or dt <= 0) else dt,
                         self.cam, self.mass,
                         blocked=(self.formation.active
                                  or int(n_bh[None]) == 2
                                  or self.hawking.narrating))
        self.update_free_dive()
        if self.paused or dt <= 0:
            return
        sim_clock[None] += dt * 0.25
        m_hawk = self.hawking.update(dt)
        if m_hawk is not None:
            self.mass = m_hawk
        self.formation.update(dt)
        merged = self.binary.step(dt)
        if merged is not None:
            self.mass = merged
        new_m, self.disk_boost = self.pulsar.step(dt, self.mass,
                                                  self.disk_boost)
        if new_m is not None:
            self.mass = new_m
            bh_mass[0] = new_m
        new_m2, self.disk_boost = self.giant.step(dt, self.mass,
                                                  self.disk_boost)
        if new_m2 is not None:
            self.mass = new_m2
            bh_mass[0] = new_m2
        m_ns = self.nsns.step(dt)
        if m_ns is not None:                     # kilonova: new little BH
            self.mass = m_ns
            self.disk_boost = max(self.disk_boost, 2.4)
        self.disk_boost = self.donor.step(dt, self.mass, self.disk_boost)
        # transient disk boost decays back to 1
        self.disk_boost = 1.0 + (self.disk_boost - 1.0) * math.exp(-0.5 * dt)
        if not self.formation.active:
            disk_gain_base[0] = 1.0
        disk_gain[None] = self.disk_slider * disk_gain_base[0] * self.disk_boost
        step_objects(dt)
        self.update_trails(dt)
        age_effects(dt)


# ==========================================================================
#  Modern UI (Vulkan/Metal window with widget panel)
# ==========================================================================
def main():
    try:
        window = ti.ui.Window(f"BHLab {VERSION} - black hole simulator", RES,
                              vsync=True)
    except Exception as err:
        print(f"[sim] Modern UI window unavailable ({err}).")
        print("[sim] Falling back to the compatibility window...")
        main_legacy()
        return
    canvas = window.get_canvas()
    gui = window.get_gui()

    w0 = World()
    prev_t = time.time()
    fps_ema = 60.0

    while window.running:
        now = time.time()
        dt_real = min(now - prev_t, 1 / 20)
        prev_t = now
        fps_ema = 0.95 * fps_ema + 0.05 / max(dt_real, 1e-4)
        dt = dt_real * w0.sim_speed * 1.6

        # ---------------- input ----------------
        # keep ray-generation aspect in sync with the real window size, so
        # fullscreen / manual resizing never distorts the image
        try:
            ww, wh = window.get_window_shape()
            if ww > 0 and wh > 0:
                render_aspect[None] = ww / wh
        except Exception:
            pass
        cur = window.get_cursor_pos()
        lmb = window.is_pressed(ti.ui.LMB)
        aiming = w0.aim.update(w0.cam, cur, lmb, w0.launch_aimed)
        w0.cam.handle_mouse(window, rotate_enabled=not aiming)
        w0.cam.handle_keys(window, dt_real)

        # ---------------- UI panel ----------------
        with gui.sub_window(f" B H L a b   {VERSION} ", 0.012, 0.012,
                            0.27, 0.86) as w:
            w.text(f"  FPS {fps_ema:5.1f}      MASS {w0.mass:.2f} M")
            solar = w0.mass * w0.mass_scale
            tag = f" [{w0.preset}]" if w0.preset else ""
            w.text(f"  = {fmt_solar(solar)}, {fmt_rs(solar)}{tag}")
            w.text("")
            w.text("  L A U N C H")
            w.text("  select a body, then aim:")
            a = w.checkbox("Asteroid   (small, rocky)", w0.sel == T_ASTEROID)
            p_ = w.checkbox("Planet     (oceans, clouds)", w0.sel == T_PLANET)
            st = w.checkbox("Star       (glowing, corona)", w0.sel == T_STAR)
            if a and w0.sel != T_ASTEROID:
                w0.sel = T_ASTEROID
            elif p_ and w0.sel != T_PLANET:
                w0.sel = T_PLANET
            elif st and w0.sel != T_STAR:
                w0.sel = T_STAR
            label = ">>  DRAG IN VIEW TO LAUNCH  <<" if w0.aim.arming \
                    else "Aim & launch  (drag in view)"
            if w.button(label):
                w0.aim.toggle()
            if w.button("Quick launch  (auto orbit)"):
                w0.launcher.quick_launch(w0.sel, w0.cam, w0.launch_speed)
            if w.button("Clear launched objects"):
                w0.clear_all()
            w0.launch_speed = w.slider_float("quick-launch speed",
                                             w0.launch_speed, 0.4, 1.6)
            w.text("")
            w.text("  S C E N A R I O S")
            if w.button("FORMATION: collapse a star"):
                if not w0.formation.active:
                    w0.solo_scenario(None)
                    w0.dive.abort(w0.cam)
                    reset_world(0.001)
                    w0.formation.start(w0.mass if w0.mass > 0.3 else 1.0)
            bin_new = w.checkbox("Binary BH merger", w0.binary.active)
            if bin_new != w0.binary.active and not w0.formation.active:
                w0.solo_scenario(None)
                w0.binary.toggle(bin_new, w0.mass)
            pul_new = w.checkbox("Pulsar merger", w0.pulsar.active)
            if pul_new != w0.pulsar.active and not w0.formation.active:
                w0.solo_scenario(None)
                w0.pulsar.toggle(pul_new)
            gs_new = w.checkbox("Giant-star merger (TDE)", w0.giant.active)
            if gs_new != w0.giant.active and not w0.formation.active:
                w0.solo_scenario(None)
                w0.giant.toggle(gs_new)
            ns_new = w.checkbox("NS-NS merger (KILONOVA)", w0.nsns.active)
            if ns_new != w0.nsns.active and not w0.formation.active:
                w0.solo_scenario(None)
                w0.nsns.toggle(ns_new)
                if not ns_new:
                    bh_mass[0] = w0.mass
            don_new = w.checkbox("Donor star (Cygnus X-1 mode)",
                                 w0.donor.active)
            if don_new != w0.donor.active and not w0.formation.active:
                w0.solo_scenario(None)
                w0.donor.toggle(don_new)
            if w.button("HAWKING: evaporate the hole"):
                if not (w0.hawking.active or w0.formation.active):
                    w0.solo_scenario(None)
                    w0.dive.abort(w0.cam)
                    w0.hawking.start(w0.mass)
            dive_label = "ABORT the dive" if w0.dive.active \
                else "DIVE into the hole  (1st person)"
            if w.button(dive_label):
                if w0.dive.active:
                    w0.dive.abort(w0.cam)
                else:
                    # never fail silently: fast-forward an in-progress
                    # formation, shut competing scenarios down (and
                    # restore the hole if Hawking removed it), then go
                    if w0.formation.active:
                        w0.formation.finish_now()
                        w0.mass = w0.formation.target_mass
                    w0.solo_scenario(None)
                    if w0.free_dive:
                        w0.set_free_dive(False)
                    if w0.mass > 0.3:
                        w0.dive.start(w0.cam)
            fd_new = w.checkbox("FREE DIVE  (pilot the camera in)",
                                w0.free_dive)
            if fd_new != w0.free_dive:
                w0.set_free_dive(fd_new)
            w0.paused = w.checkbox("PAUSE  (freeze the simulation)",
                                   w0.paused)
            w.text("")
            w.text("  R E N D E R   /   P H Y S I C S")
            w0.ui_disk = w.checkbox("accretion disk", show_disk[None] == 1)
            show_disk[None] = 1 if w0.ui_disk else 0
            w0.ui_jets = w.checkbox("relativistic jets",
                                    show_jets[None] == 1)
            show_jets[None] = 1 if w0.ui_jets else 0
            new_mass = w.slider_float("BH mass", w0.mass, 0.5, 2.2)
            if abs(new_mass - w0.mass) > 1e-4 and not (
                    w0.binary.active or w0.formation.active
                    or w0.hawking.narrating or w0.nsns.active):
                w0.mass = new_mass
                bh_mass[0] = new_mass
            cur_spin = float(bh_spin[None])
            new_spin = w.slider_float("BH spin (Kerr approx.)",
                                      cur_spin, 0.0, 0.95)
            if abs(new_spin - cur_spin) > 1e-4:
                bh_spin[None] = new_spin
            w0.ui_spin = new_spin
            w0.sim_speed = w.slider_float("sim speed", w0.sim_speed, 0.0, 3.0)
            w0.disk_slider = w.slider_float("disk brightness",
                                            w0.disk_slider, 0.2, 3.0)
            w0.show_trails = w.checkbox("orbit trails (precession)",
                                        w0.show_trails)
            w0.black_bg = w.checkbox("BLACK background (hide the sky)",
                                     w0.black_bg)
            sky_on[None] = 0 if w0.black_bg else 1
            w0.show_map = w.checkbox("ANATOMY map (rings + legend)",
                                     w0.show_map)
            gal_new = w.checkbox("background galaxy (lensing demo)",
                                 gal_on[None] == 1)
            gal_on[None] = 1 if gal_new else 0
            w0.ui_gal = gal_new
            if gal_new and w.button("ALIGN view -> EINSTEIN RING"):
                w0.align_to_galaxy()
            w0.show_info = w.checkbox("physics info (top-right box)",
                                      w0.show_info)
            if w.button("RESET everything to defaults"):
                w0.reset_defaults()
            w.text("")
            w.text("  F A M O U S   B L A C K   H O L E S")
            for pname, psolar, pspin in BH_PRESETS:
                if w.button(f"{pname}  ({fmt_solar(psolar)})"):
                    if not (w0.binary.active or w0.formation.active):
                        w0.apply_preset(pname, psolar, pspin)
            if w.button("Back to the DEFAULT hole"):
                w0.reset_default_hole()
            w.text("")
            w.text("  orbit LMB   zoom RMB/Q/E   pan WASD")

        # ---------------- PHYSICS INFO (top-right event narration) -----
        if w0.show_info:
            info = build_info_lines(w0)
            h_frac = min(0.055 + 0.028 * len(info), 0.60)
            with gui.sub_window(" PHYSICS  INFO ", 0.70, 0.012,
                                0.29, h_frac) as wi:
                for ln in info:
                    wi.text(ln)

        # ---------------- physics + render ----------------
        w0.step(dt)
        w0.cam.upload()
        render_frame()
        canvas.set_image(img)
        if w0.show_trails:
            tb, te = w0.trail_segments()
            if tb is not None:
                verts = np.zeros((2 * MAX_TRAIL_SEGS, 2), np.float32)
                nseg = min(len(tb), MAX_TRAIL_SEGS)
                verts[0:2 * nseg:2] = tb[:nseg]
                verts[1:2 * nseg:2] = te[:nseg]
                trail_verts.from_numpy(verts)
                canvas.lines(trail_verts, 0.0016, color=(0.42, 0.62, 0.95))
        if w0.show_map:
            for ri, verts in enumerate(w0.map_ring_segments()):
                map_ring_verts[ri].from_numpy(verts)
                canvas.lines(map_ring_verts[ri], 0.0018,
                             color=MAP_RING_COLORS[ri])
        if w0.aim.arming and w0.aim.start_cur is not None:
            canvas.lines(aim_verts, 0.004, color=(0.45, 1.0, 0.62))
        window.show()


# ==========================================================================
#  Compatibility UI (legacy window, works without Vulkan/Metal)
# ==========================================================================
LEGACY_HELP = (
    "1/2/3 launch | G aim | F formation | B binary | N pulsar | M giant TDE",
    "U kilonova | O donor | V dive | I free dive | H Hawking | Y ring | C clear",
    "SPACE pause | T trails | X black bg | Z map | J jets | K disk | , . spin",
)


def main_legacy(show_gui=True, max_frames=None):
    gui = ti.GUI(f"BHLab {VERSION} (compatibility)", res=RES,
                 show_gui=show_gui)
    w0 = World()
    prev_t = time.time()
    print("[sim] Compatibility mode controls:")
    for ln in LEGACY_HELP:
        print("      " + ln)

    frames = 0
    while gui.running:
        now = time.time()
        dt_real = min(now - prev_t, 1 / 20)
        prev_t = now
        dt = dt_real * w0.sim_speed * 1.6

        for e in gui.get_events(ti.GUI.PRESS):
            if e.key == ti.GUI.ESCAPE:
                gui.running = False
            elif e.key in "123":
                w0.sel = int(e.key) - 1
                w0.launcher.quick_launch(w0.sel, w0.cam, w0.launch_speed)
            elif e.key == "g":
                w0.aim.toggle()
            elif e.key == "f" and not w0.formation.active:
                w0.hawking.cancel()
                w0.binary.toggle(False, w0.mass)
                w0.pulsar.toggle(False)
                w0.giant.toggle(False)
                reset_world(0.001)
                w0.formation.start(1.0)
            elif e.key == "b" and not w0.formation.active:
                w0.cancel_hawking()
                w0.pulsar.toggle(False)
                w0.giant.toggle(False)
                w0.binary.toggle(not w0.binary.active, w0.mass)
            elif e.key == "n" and not w0.formation.active:
                w0.cancel_hawking()
                w0.binary.toggle(False, w0.mass)
                w0.giant.toggle(False)
                w0.pulsar.toggle(not w0.pulsar.active)
            elif e.key == "m" and not w0.formation.active:
                w0.cancel_hawking()
                w0.binary.toggle(False, w0.mass)
                w0.pulsar.toggle(False)
                w0.giant.toggle(not w0.giant.active)
            elif e.key == "v":
                if w0.dive.active:
                    w0.dive.abort(w0.cam)
                else:
                    if w0.formation.active:
                        w0.formation.finish_now()
                        w0.mass = w0.formation.target_mass
                    w0.solo_scenario(None)
                    if w0.free_dive:
                        w0.set_free_dive(False)
                    if w0.mass > 0.3:
                        w0.dive.start(w0.cam)
            elif e.key == "i":
                w0.set_free_dive(not w0.free_dive)
            elif e.key == "h" and not w0.formation.active:
                if not w0.hawking.active:
                    w0.solo_scenario(None)
                    w0.dive.abort(w0.cam)
                    w0.hawking.start(w0.mass)
            elif e.key == "u" and not w0.formation.active:
                want_ns = not w0.nsns.active
                w0.solo_scenario(None)
                w0.nsns.toggle(want_ns)
                if not want_ns:
                    bh_mass[0] = w0.mass
            elif e.key == "o" and not w0.formation.active:
                want_don = not w0.donor.active
                w0.solo_scenario(None)
                w0.donor.toggle(want_don)
            elif e.key == "y":
                gal_on[None] = 1 - gal_on[None]
                if gal_on[None] == 1:
                    w0.align_to_galaxy()
            elif e.key == "t":
                w0.show_trails = not w0.show_trails
            elif e.key == "x":
                w0.black_bg = not w0.black_bg
                sky_on[None] = 0 if w0.black_bg else 1
            elif e.key == "z":
                w0.show_map = not w0.show_map
            elif e.key in (" ", "space"):
                w0.paused = not w0.paused
            elif e.key == ",":
                bh_spin[None] = max(0.0, float(bh_spin[None]) - 0.1)
            elif e.key == ".":
                bh_spin[None] = min(0.95, float(bh_spin[None]) + 0.1)
            elif e.key == "c":
                w0.clear_all()
            elif e.key == "j":
                show_jets[None] = 1 - show_jets[None]
            elif e.key == "k":
                show_disk[None] = 1 - show_disk[None]
            elif e.key == "[" and not w0.binary.active:
                w0.mass = max(0.5, w0.mass - 0.1); bh_mass[0] = w0.mass
            elif e.key == "]" and not w0.binary.active:
                w0.mass = min(2.2, w0.mass + 0.1); bh_mass[0] = w0.mass
            elif e.key == "-":
                w0.sim_speed = max(0.0, w0.sim_speed - 0.25)
            elif e.key == "=":
                w0.sim_speed = min(3.0, w0.sim_speed + 0.25)

        cur = gui.get_cursor_pos()
        lmb = gui.is_pressed(ti.GUI.LMB)
        aiming = w0.aim.update(w0.cam, cur, lmb, w0.launch_aimed)
        w0.cam.handle_mouse_raw(cur, lmb, gui.is_pressed(ti.GUI.RMB),
                                rotate_enabled=not aiming)
        w0.cam.handle_keys_raw(gui.is_pressed, dt_real)

        w0.step(dt)
        w0.cam.upload()
        render_frame()
        gui.set_image(img)
        if w0.show_trails:
            tb, te = w0.trail_segments()
            if tb is not None:
                gui.lines(begin=tb[::2], end=te[::2], radius=1,
                          color=0x6FA0F2)
        if w0.show_map:
            for ri, verts in enumerate(w0.map_ring_segments()):
                gui.lines(begin=verts[0::2], end=verts[1::2], radius=1,
                          color=MAP_RING_HEX[ri])
        for i, ln in enumerate(LEGACY_HELP):
            gui.text(ln, pos=(0.01, 0.985 - 0.028 * i),
                     font_size=15, color=0xBFD0EE)
        status = f"M={w0.mass:.2f} speed={w0.sim_speed:.2f}x sel={OBJ_NAMES[w0.sel]}"
        if w0.paused:
            status = "[PAUSED]  " + status
        if w0.aim.arming:
            status += "  [AIM MODE: drag to launch]"
        if w0.formation.active:
            status += "  " + Formation.STAGES[w0.formation.stage]
        if w0.binary.active:
            status += f"  binary sep={w0.binary.a:.1f}"
        if w0.pulsar.active:
            status += f"  pulsar a={w0.pulsar.a:.1f}"
        if w0.giant.active:
            status += f"  giant star a={w0.giant.a:.1f}"
        if gw_age[None] >= 0.0:
            status += "  >>> GRAVITATIONAL WAVE! <<<"
        tau = w0.nearest_time_dilation()
        if tau is not None:
            status += f"  clock:{tau:.2f}x"
        gui.text(status, pos=(0.01, 0.035), font_size=16, color=0xFFE0A0)
        if w0.aim.arming and w0.aim.start_cur is not None:
            gui.line(w0.aim.start_cur, cur, radius=2, color=0x73FF9E)
        gui.show()

        frames += 1
        if max_frames is not None and frames >= max_frames:
            break


if __name__ == "__main__":
    if _HEADLESS:
        w0 = World()
        w0.launcher.quick_launch(T_STAR, w0.cam, 1.0)
        w0.launcher.quick_launch(T_PLANET, w0.cam, 0.9)
        w0.cam.upload()
        for _ in range(30):
            w0.step(0.02)
        render_frame()
        ti.tools.imwrite(img.to_numpy(), "headless_frame.png")
        print("headless frame written")
    else:
        try:
            main()
        except Exception:
            traceback.print_exc()
            print()
            print("The simulation hit the error above.")
            print("Copy the message when asking for help.")
            input("Press Enter to close...")


