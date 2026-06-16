"""
╔══════════════════════════════════════════════════════════════════╗
║   L U Z  –  De la noche al amanecer                             ║
║   Pixel art · Musica · Paisaje final                             ║
╚══════════════════════════════════════════════════════════════════╝

Requisitos:
    pip install python-vlc     (para la musica)
    Tener VLC instalado en el sistema: https://www.videolan.org/vlc/
    Python 3.8+  (tkinter incluido)

Coloca en la MISMA carpeta que este archivo:
    musica_luz (1).mpeg

Uso: python luz.py
"""

import tkinter as tk
from tkinter import font as tkfont
import math
import random
import os
import turtle as t



# ── Audio con VLC ─────────────────────────────────────────────────
try:
    import vlc
    AUDIO_OK = True
except Exception:
    AUDIO_OK = False

MUSIC_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "musica_luz (1).mpeg")


# ══════════════════════════════════════════════════════════════════
#  PALETA DE CIELOS  (noche → amanecer → aurora)
# ══════════════════════════════════════════════════════════════════
SKY_STAGES = [
    # 0 – noche profunda
    {
        "sky_top":  "#000008", "sky_bot":  "#050520",
        "hor_top":  "#050520", "hor_bot":  "#080830",
        "ground":   "#0a0a14", "ground2":  "#06060e",
        "stars":    1.0,       "moon":     1.0,
        "sun":      0.0,       "clouds":   0.0,
        "glow":     "#000000",
        "fg":       "#4444aa", "btn_bg":   "#0d0d2a", "btn_fg": "#5555cc",
    },
    # 1 – noche con color
    {
        "sky_top":  "#000015", "sky_bot":  "#0a0a40",
        "hor_top":  "#0a0a40", "hor_bot":  "#10105a",
        "ground":   "#0d0d20", "ground2":  "#080818",
        "stars":    0.9,       "moon":     0.95,
        "sun":      0.0,       "clouds":   0.0,
        "glow":     "#000010",
        "fg":       "#7777cc", "btn_bg":   "#10102a", "btn_fg": "#9999ee",
    },
    # 2 – medianoche azul
    {
        "sky_top":  "#050530", "sky_bot":  "#151560",
        "hor_top":  "#151560", "hor_bot":  "#1a1a80",
        "ground":   "#0f0f28", "ground2":  "#0a0a1a",
        "stars":    0.8,       "moon":     0.85,
        "sun":      0.0,       "clouds":   0.0,
        "glow":     "#050520",
        "fg":       "#9999ff", "btn_bg":   "#14145a", "btn_fg": "#bbbbff",
    },
    # 3 – madrugada violeta
    {
        "sky_top":  "#100a40", "sky_bot":  "#2a1060",
        "hor_top":  "#2a1060", "hor_bot":  "#3a1580",
        "ground":   "#150f30", "ground2":  "#0d0a20",
        "stars":    0.5,       "moon":     0.6,
        "sun":      0.0,       "clouds":   0.1,
        "glow":     "#150a30",
        "fg":       "#cc99ff", "btn_bg":   "#2a1050", "btn_fg": "#ddaaff",
    },
    # 4 – pre-amanecer rosa
    {
        "sky_top":  "#200a30", "sky_bot":  "#60203a",
        "hor_top":  "#602030", "hor_bot":  "#c04030",
        "ground":   "#200f18", "ground2":  "#180a10",
        "stars":    0.2,       "moon":     0.2,
        "sun":      0.15,      "clouds":   0.3,
        "glow":     "#c03020",
        "fg":       "#ffaa88", "btn_bg":   "#401520", "btn_fg": "#ffcc99",
    },
    # 5 – amanecer naranja
    {
        "sky_top":  "#2a0f10", "sky_bot":  "#d05020",
        "hor_top":  "#e06020", "hor_bot":  "#f0a030",
        "ground":   "#301510", "ground2":  "#200f08",
        "stars":    0.0,       "moon":     0.0,
        "sun":      0.7,       "clouds":   0.5,
        "glow":     "#f08020",
        "fg":       "#ffd080", "btn_bg":   "#502010", "btn_fg": "#ffe0a0",
    },
    # 6 – aurora / dia brillante
    {
        "sky_top":  "#1a3060", "sky_bot":  "#5080d0",
        "hor_top":  "#80c0f0", "hor_bot":  "#c0e8ff",
        "ground":   "#304820", "ground2":  "#203010",
        "stars":    0.0,       "moon":     0.0,
        "sun":      1.0,       "clouds":   0.7,
        "glow":     "#ffe080",
        "fg":       "#ffffee", "btn_bg":   "#203060", "btn_fg": "#aaddff",
    },
]

# ══════════════════════════════════════════════════════════════════
#  GUION
# ══════════════════════════════════════════════════════════════════
INTRO_BLOCKS = [
    "Hola.",
    "Gracias por abrir esto.",
    "No te preocupes.",
    "No voy a pedirte contrasenas.",
    "Aunque si tengo curiosidad.",
    "Puedo conocerte un poco?",
]

QUESTIONS = [
    {
        "id": "hora_libre",
        "text": [
            "Si tuvieras una hora completamente libre...",
            "sin responsabilidades...",
            "sin pendientes...",
            "sin prisas...",
            "Que harias?",
        ],
        "options": [
            {"label": "* Salir a caminar",      "key": "caminar"},
            {"label": "* Buscar una cafeteria", "key": "cafeteria"},
            {"label": "* Quedarme descansando", "key": "descansar"},
        ],
        "responses": {
            "caminar":   ["Mmm...", "Creo que eres de las personas", "que encuentran algo especial", "en los caminos tranquilos."],
            "cafeteria": ["Mmm...", "Hay personas que buscan lugares.", "Y otras que buscan momentos."],
            "descansar": ["Mmm...", "No todos saben detenerse", "cuando lo necesitan."],
        },
    },
    {
        "id": "belleza",
        "text": [
            "Cuando ves algo bonito...",
            "un paisaje...",
            "una cancion...",
            "una frase...",
            "que haces normalmente?",
        ],
        "options": [
            {"label": "* Lo guardo para mi",    "key": "guardar"},
            {"label": "* Le tomo una foto",      "key": "foto"},
            {"label": "* Me acuerdo de alguien", "key": "alguien"},
        ],
        "responses": {
            "guardar":  ["Hay personas que coleccionan momentos", "sin que nadie mas los vea.", "Como si fueran solo suyos."],
            "foto":     ["Que interesante.", "Necesitas que eso que encontraste", "sobreviva mas alla del instante."],
            "alguien":  ["Eso dice mucho de ti.", "Ver algo hermoso y pensar en otra persona...", "no es algo que todo el mundo hace."],
        },
    },
    {
        "id": "silencio",
        "text": [
            "Una ultima cosa...",
            "Como te sientes con el silencio?",
        ],
        "options": [
            {"label": "* Me reconforta",       "key": "reconforta"},
            {"label": "* Lo lleno con algo",   "key": "llenar"},
            {"label": "* Me resulta incomodo", "key": "incomodo"},
        ],
        "responses": {
            "reconforta": ["El silencio tiene algo.", "No esta vacio.", "Solo esta esperando", "que alguien lo escuche."],
            "llenar":     ["Tiene sentido.", "El ruido puede ser una forma de cuidado.", "De mantenernos acompanados."],
            "incomodo":   ["El silencio puede dar miedo.", "Porque en el a veces escuchamos", "lo que preferiamos no oir."],
        },
    },
]

NARRATIVE_BETWEEN = [
    [
        "Creo que estoy entendiendo algo.",
        "No pareces valorar solo los grandes momentos.",
        "Encuentras significado en detalles", "que otros pasan por alto.",
    ],
    [
        "Hay algo curioso.",
        "Muchas personas pasan la vida corriendo.",
        "Pero algunas saben detenerse.",
        "Y cuando alguien aprende a detenerse...",
        "empieza a escuchar cosas que antes no escuchaba.",
    ],
]

CLOSING_BLOCKS = [
    ["Debo admitir algo."],
    ["Cuando empezamos a hablar...", "pense que iba a descubrir quien eres."],
    ["Pero descubri algo mejor."],
    ["Hay cosas sobre ti", "que nunca voy a poder medir."],
    ["Tu capacidad de amar.", "Tu fe.", "Tu valor."],
    ["Y eso me recordo algo."],
    ["Hay alguien que si conoce", "cada parte de tu historia.", "Incluso las que nadie mas ve."],
    ["Quizas por eso existen personas", "que buscan momentos de silencio.", "No porque esten vacias.", "Sino porque saben con quien hablar."],
    ["Al principio pense que estaba conociendo a una persona."],
    ["Ahora creo que estaba observando", "una obra del Creador."],
    ["Gracias por existir."],
]

# ══════════════════════════════════════════════════════════════════
#  SPRITES PIXEL ART
# ══════════════════════════════════════════════════════════════════
CHAR_SPRITE = [
    "................",
    "....XXXXXXXX....",
    "...X.XXXXXX.X...",
    "...XXXXXXXXXX...",
    "...XXSXXXXSXX...",
    "...XXXXXXXXXX...",
    "...XX.XXXX.XX...",
    "....XXXXXXXX....",
    "..XXXXXXXXXXXX..",
    ".XXXXXXXXXXXXXX.",
    ".XXXXXXXXXXXXXX.",
    "..XXXXXXXXXXXX..",
    "...XXXX..XXXX...",
    "..XXXXX..XXXXX..",
    ".XXXXXX..XXXXXX.",
    "................",
]
CHAR_COLORS = {"X": "#da12a8", "S": "#ffffff", ".": None}

CHAR_SPRITE_DAWN = [
    "................",
    "....XXXXXXXX....",
    "...X.XXXXXX.X...",
    "...XXXXXXXXXX...",
    "...XXSXXXXSXX...",
    "...XXXXXXXXXX...",
    "...XX..XX..XX...",
    "....XXXXXXXX....",
    "..XXOOOOOOOOXX..",
    ".XOOOOOOOOOOOOX.",
    ".XXXXXXXXXXXX...",
    "..XXXXXXXXXXXX..",
    "...XXXX..XXXX...",
    "..XXXXX..XXXXX..",
    ".XXXXXX..XXXXXX.",
    "................",
]
CHAR_COLORS_DAWN = {"X": "#e604ee", "S": "#ffffff", "O": "#ff9933", ".": None}

TREE_SPRITE = [
    "...XX...",
    "..XXXX..",
    ".XXXXXX.",
    "XXXXXXXX",
    ".XXXXXX.",
    "..XXXX..",
    "...XX...",
    "..XXXX..",
    "XXXXXXXX",
    ".XXXXXX.",
    "...TT...",
    "...TT...",
    "...TT...",
    "...TT...",
]
TREE_COLORS_NIGHT = {"X": "#112211", "T": "#221100", ".": None}
TREE_COLORS_DAY   = {"X": "#33aa33", "T": "#663300", ".": None}

MOON_SPRITE = [
    "..XXXX..",
    ".XXXXXX.",
    "XXXXXXXX",
    "XXXXXXXX",
    ".oXXXXX.",
    "..oXXXX.",
    "..XXXXXX",
    "...XXXXX",
]
MOON_COLORS = {"X": "#eeeebb", "o": "#aaaaaa", ".": None}

SUN_SPRITE = [
    "....XX....",
    ".R..XX..R.",
    "R.XXXXXX.R",
    ".XXXXXXXX.",
    "XXXXXXXXXX",
    "XXXXXXXXXX",
    ".XXXXXXXX.",
    "R.XXXXXX.R",
    ".R..XX..R.",
    "....XX....",
]
SUN_COLORS = {"X": "#ffee44", "R": "#ff9900", ".": None}

# ── Estrellas ─────────────────────────────────────────────────────
def make_stars(n=120, w=960, h=400):
    random.seed(42)
    return [
        (random.randint(0, w), random.randint(0, h),
         random.choice([1, 1, 1, 2]),
         random.uniform(0.3, 1.0))
        for _ in range(n)
    ]

STARS = make_stars()

# ── Letras pixel (5 cols x 5 filas) para texto en el cielo ───────
# Cada letra es una lista de 5 strings de 5 chars ('X' = pixel on)
PIXEL_LETTERS = {
    'F': ["XXXXX","X....","XXXX.","X....","X...."],
    'e': [".XXX.","X...X","XXXXX","X.....",".XXX."],
    'l': ["XX...","X....","X....","X....","XXXXX"],
    'i': ["XXX..","X....","X....","X....","XXX.."],
    'z': ["XXXXX","...X.","..X..","X....","XXXXX"],
    ' ': [".....",".....",".....",".....",".....",],
    'c': [".XXXX","X....","X....","X....","XXXXX"],
    'u': ["X...X","X...X","X...X","X...X",".XXX."],
    'm': ["X.X.X","XXXXX","X.X.X","X...X","X...X"],
    'p': ["XXXX.","X...X","XXXX.","X....","X...."],
    'S': [".XXXX","X....","XXXXX","....X","XXXX."],
    'a': [".XXX.","X...X","XXXXX","X...X","X...X"],
    'r': ["XXXX.","X...X","XXXX.","X.X..","X..XX"],
    't': ["XXXXX","..X..","..X..","..X..","..XXX"],
}

def draw_pixel_text(canvas, text, x, y, px, color, shadow_color=None):
    """Dibuja texto con fuente pixel art sobre el canvas."""
    cx = x
    for ch in text:
        rows = PIXEL_LETTERS.get(ch, PIXEL_LETTERS[' '])
        for ri, row in enumerate(rows):
            for ci, bit in enumerate(row):
                if bit == 'X':
                    rx = cx + ci * px
                    ry = y  + ri * px
                    if shadow_color:
                        canvas.create_rectangle(rx+2, ry+2, rx+px+2, ry+px+2,
                                                fill=shadow_color, outline="")
                    canvas.create_rectangle(rx, ry, rx+px, ry+px,
                                            fill=color, outline="")
        cx += (len(rows[0]) + 1) * px
    return cx


# ══════════════════════════════════════════════════════════════════
#  CLASE PRINCIPAL
# ══════════════════════════════════════════════════════════════════
class LuzApp:
    W, H       = 960, 580
    PX         = 4
    SKY_H      = 340
    TYPING_SPD = 32
    LINE_PAUSE = 650
    FADE_STEPS = 60
    FADE_MS    = 16
    TWINKLE_MS = 120

    def __init__(self, root: tk.Tk, nombre: str = ""):
        self.root    = root
        self.nombre  = nombre
        self.stage   = 0
        self.memory  = {}
        self._stage_frac    = 0.0
        self._type_job      = None
        self._twinkle_job   = None
        self._twinkle_state = [random.random() for _ in STARS]
        self._aurora_phase  = 0.0
        self._continue_cb   = None
        # Modo paisaje final
        self._landscape_mode = False
        self._dawn_t         = 0.0    # 0.0→1.0 amanecer continuo
        self._anim_frame     = 0
        # Musica con VLC
        if AUDIO_OK:
            self._vlc_instance = vlc.Instance()
            self._vlc_player   = self._vlc_instance.media_player_new()
            media = self._vlc_instance.media_new(MUSIC_FILE)
            media.add_option("input-repeat=999")
            self._vlc_player.set_media(media)
        else:
            self._vlc_instance = None
            self._vlc_player   = None

        self._setup_window()
        self._setup_fonts()
        self._setup_canvas()
        self._setup_ui()
        self._draw_scene()
        self._start_twinkle()
        self.root.after(700, self._start_intro)

    # ── Ventana ───────────────────────────────────────────────
    def _setup_window(self):
        self.root.title("L U Z")
        self.root.geometry(f"{self.W}x{self.H}")
        self.root.resizable(False, False)
        self.root.configure(bg="#000008")

    def _setup_fonts(self):
        fams = tkfont.families()
        mono_candidates = [
            "Pixel Operator", "Press Start 2P", "VT323",
            "Lucida Console", "Courier New", "Courier",
        ]
        chosen = next((f for f in mono_candidates if f in fams), "Courier New")
        self.font_main  = tkfont.Font(family=chosen, size=11)
        self.font_small = tkfont.Font(family=chosen, size=9)
        self.font_btn   = tkfont.Font(family=chosen, size=10)

    def _setup_canvas(self):
        self.canvas = tk.Canvas(
            self.root, width=self.W, height=self.H,
            bd=0, highlightthickness=0, bg="#000008",
        )
        self.canvas.place(x=0, y=0)

    # ── UI ────────────────────────────────────────────────────
    def _setup_ui(self):
        pal = SKY_STAGES[0]

        self.panel = tk.Frame(
            self.root, bg="#000010",
            highlightbackground="#1a1a44", highlightthickness=1,
        )
        self.panel.place(relx=0.5, rely=0.62, anchor="center",
                         width=700, height=260)

        self.text_var = tk.StringVar()
        self.text_lbl = tk.Label(
            self.panel,
            textvariable=self.text_var,
            bg="#000010", fg=pal["fg"],
            font=self.font_main,
            wraplength=660, justify="center",
            anchor="center",
        )
        self.text_lbl.pack(expand=True, fill="both", padx=16, pady=(20, 6))

        self.opts_frame = tk.Frame(self.panel, bg="#000010")
        self.opts_frame.pack(pady=(0, 6))

        self.btn = tk.Button(
            self.panel, text="[ continuar ]",
            font=self.font_btn,
            bd=0, relief="flat", padx=14, pady=5,
            bg="#0a0a2a", fg="#5555aa",
            activebackground="#1a1a44",
            activeforeground="#aaaaff",
            cursor="hand2",
            command=self._on_continue,
        )
        self.btn.pack(pady=(0, 12))
        self.btn.pack_forget()

        # Controles de musica (siempre visibles)
        self._setup_music_controls()

    def _setup_music_controls(self):
        self.music_frame = tk.Frame(self.root, bg="#000008")
        self.music_frame.place(x=self.W - 262, y=self.H - 32)

        kw = dict(
            font=self.font_small, bd=0, relief="flat",
            padx=9, pady=3,
            bg="#080818", fg="#334488",
            activebackground="#1a1a44",
            activeforeground="#8899ff",
            cursor="hand2",
        )
        tk.Button(self.music_frame, text="▶ play",
                  command=self._music_play, **kw).pack(side="left", padx=2)
        tk.Button(self.music_frame, text="⏸ pausa",
                  command=self._music_pause, **kw).pack(side="left", padx=2)
        tk.Button(self.music_frame, text="■ stop",
                  command=self._music_stop, **kw).pack(side="left", padx=2)

    # ── Musica (VLC) ──────────────────────────────────────────
    def _music_play(self):
        if not AUDIO_OK or self._vlc_player is None:
            return
        try:
            self._vlc_player.play()
        except Exception as e:
            print(f"[audio] {e}")

    def _music_pause(self):
        if not AUDIO_OK or self._vlc_player is None:
            return
        try:
            self._vlc_player.pause()   # toggle play/pause
        except Exception as e:
            print(f"[audio] {e}")

    def _music_stop(self):
        if not AUDIO_OK or self._vlc_player is None:
            return
        try:
            self._vlc_player.stop()
        except Exception as e:
            print(f"[audio] {e}")

    # ══ DIBUJO PRINCIPAL ══════════════════════════════════════

    def _draw_scene(self):
        self.canvas.delete("all")
        if self._landscape_mode:
            self._draw_landscape()
        else:
            self._draw_normal_scene()

    # ── Escena normal (durante la conversacion) ───────────────
    def _draw_normal_scene(self):
        s = self._interp_stage()
        W, H, SKY_H = self.W, self.H, self.SKY_H

        # Cielo
        bands = 40
        for i in range(bands):
            t  = i / bands
            c1 = self._lerp_hex(s["sky_top"], s["sky_bot"], t)
            y0 = int(SKY_H * i / bands)
            y1 = int(SKY_H * (i + 1) / bands)
            self.canvas.create_rectangle(0, y0, W, y1, fill=c1, outline="")

        # Horizonte
        hor_bands = 20
        for i in range(hor_bands):
            t  = i / hor_bands
            c1 = self._lerp_hex(s["hor_top"], s["hor_bot"], t)
            y0 = SKY_H + int(30 * i / hor_bands)
            y1 = SKY_H + int(30 * (i + 1) / hor_bands)
            self.canvas.create_rectangle(0, y0, W, y1, fill=c1, outline="")

        # Suelo
        self._draw_ground(s)

        # Estrellas
        if s["stars"] > 0.01:
            self._draw_stars(s["stars"])

        # Luna
        if s["moon"] > 0.05:
            self._draw_sprite(
                MOON_SPRITE, MOON_COLORS, x=80, y=40, px=5,
                alpha=s["moon"],
                bg_color=self._lerp_hex(s["sky_top"], s["sky_bot"], 0.15),
            )

        # Sol
        if s["sun"] > 0.05:
            self._draw_sun(s)

        # Nubes
        if s["clouds"] > 0.05:
            self._draw_clouds(s)

        # Arboles
        self._draw_trees(s)

        # Personaje
        self._draw_character(s)

        # Resplandor horizonte
        if s["sun"] > 0.1:
            for r in range(8, 0, -1):
                self.canvas.create_oval(
                    W//2 - r*18, SKY_H - r*6,
                    W//2 + r*18, SKY_H + r*6,
                    fill=s["glow"], outline="",
                )

        # Aurora etapa final
        if self.stage >= 6:
            self._draw_aurora()

    def _draw_ground(self, s):
        W, H, SKY_H = self.W, self.H, self.SKY_H
        self.canvas.create_rectangle(0, SKY_H+28, W, H,
                                     fill=s["ground"], outline="")
        self.canvas.create_rectangle(0, SKY_H+50, W, H,
                                     fill=s["ground2"], outline="")
        grass_c = self._lerp_hex(s["ground"], s["hor_bot"], 0.3)
        px = 6
        rng = random.Random(7)
        for gx in range(0, W, px * 2):
            h_grass = rng.randint(3, 8)
            self.canvas.create_rectangle(
                gx, SKY_H+28-h_grass, gx+px, SKY_H+28,
                fill=grass_c, outline="",
            )

    def _draw_stars(self, alpha):
        for i, (sx, sy, size, bright) in enumerate(STARS):
            if sy > self.SKY_H:
                continue
            twinkle   = 0.6 + 0.4 * math.sin(self._twinkle_state[i] * math.pi * 2)
            intensity = int(255 * alpha * bright * twinkle)
            intensity = max(0, min(255, intensity))
            col = "#{:02x}{:02x}{:02x}".format(intensity, intensity,
                                                 min(255, intensity+30))
            self.canvas.create_rectangle(sx, sy, sx+size, sy+size,
                                         fill=col, outline="")

    def _draw_sun(self, s):
        sun_y = int(self.SKY_H * (1.0 - s["sun"]) * 0.85)
        self._draw_sprite(
            SUN_SPRITE, SUN_COLORS,
            x=self.W//2 - 20, y=sun_y, px=4,
            alpha=min(1.0, s["sun"] * 1.5),
            bg_color=self._lerp_hex(s["sky_top"], s["sky_bot"],
                                     sun_y / self.SKY_H),
        )

    def _draw_clouds(self, s):
        cloud_col = self._lerp_hex("#ffffff", s["hor_bot"], 0.3)
        for cx, cy in [(120,60),(400,90),(650,50),(820,110)]:
            if s["clouds"] < 0.3 and cx > 400:
                continue
            for dx, dy, cw, ch in [(0,8,40,16),(10,0,60,20),(30,6,50,18)]:
                self.canvas.create_rectangle(
                    cx+dx, cy+dy, cx+dx+cw, cy+dy+ch,
                    fill=cloud_col, outline="",
                )

    def _draw_trees(self, s):
        stage_t = min(1.0, self.stage / 6.0)
        t_col = {
            "X": self._lerp_hex(TREE_COLORS_NIGHT["X"], TREE_COLORS_DAY["X"], stage_t),
            "T": self._lerp_hex(TREE_COLORS_NIGHT["T"], TREE_COLORS_DAY["T"], stage_t),
            ".": None,
        }
        for (tx, ty), sc in zip(
            [(30, self.SKY_H-55),(860, self.SKY_H-55),
             (150, self.SKY_H-48),(780, self.SKY_H-48)],
            [6, 6, 5, 5]
        ):
            self._draw_sprite(TREE_SPRITE, t_col, x=tx, y=ty, px=sc)

    def _draw_character(self, s):
        char_x = self.W//2 + 60
        char_y = self.SKY_H - 62
        sprite = CHAR_SPRITE_DAWN if self.stage >= 4 else CHAR_SPRITE
        colors = CHAR_COLORS_DAWN if self.stage >= 4 else CHAR_COLORS
        self._draw_sprite(sprite, colors, x=char_x, y=char_y, px=self.PX)
        if self.stage >= 2:
            bx, by = char_x - 20, char_y - 24
            self.canvas.create_oval(bx, by, bx+6, by+6,
                                    fill="#ccccff", outline="")
            self.canvas.create_oval(bx-8, by-6, bx-2, by,
                                    fill="#aaaadd", outline="")
            self.canvas.create_oval(bx-14, by-14, bx-6, by-6,
                                    fill="#8888cc", outline="")

    def _draw_sprite(self, sprite, colors, x, y, px, alpha=1.0, bg_color=None):
        for row_i, row in enumerate(sprite):
            for col_i, ch in enumerate(row):
                col = colors.get(ch)
                if col is None:
                    continue
                if alpha < 1.0 and bg_color:
                    col = self._lerp_hex(bg_color, col, alpha)
                rx = x + col_i * px
                ry = y + row_i * px
                self.canvas.create_rectangle(rx, ry, rx+px, ry+px,
                                             fill=col, outline="")

    def _draw_aurora(self):
        self._aurora_phase += 0.03
        aurora_colors = ["#ff6ec7","#a78bfa","#34d399","#60a5fa","#fbbf24"]
        for i, col in enumerate(aurora_colors):
            phase  = self._aurora_phase + i * 0.4
            amp    = 25 + 10 * math.sin(phase * 0.7)
            y_base = 40 + i * 22
            pts    = []
            for ss in range(41):
                fx = ss * (self.W / 40)
                fy = y_base + amp * math.sin(phase + ss * 0.35)
                pts += [fx, fy]
            if len(pts) >= 4:
                self.canvas.create_line(pts, fill=col, width=3, smooth=True)
                

    # ── Paisaje final (pantalla completa) ────────────────────
    def _draw_landscape(self):
        """Paisaje de amanecer continuo con 'Feliz cumple Samirita' en el cielo."""
        t = self._dawn_t   # 0.0 = amanecer naranja, 1.0 = dia azul brillante
        W, H, SKY_H = self.W, self.H, self.SKY_H

        # Interpolamos entre etapa 5 (amanecer) y 6 (dia)
        s5, s6 = SKY_STAGES[5], SKY_STAGES[6]
        def lk(k):
            va, vb = s5[k], s6[k]
            if isinstance(va, float):
                return va + (vb - va) * t
            if isinstance(va, str) and va.startswith("#"):
                return self._lerp_hex(va, vb, t)
            return vb
        s = {k: lk(k) for k in s5}

        # Cielo
        for i in range(50):
            tt = i / 50
            c  = self._lerp_hex(s["sky_top"], s["sky_bot"], tt)
            y0 = int(SKY_H * i / 50); y1 = int(SKY_H * (i+1) / 50)
            self.canvas.create_rectangle(0, y0, W, y1, fill=c, outline="")

        # Horizonte
        for i in range(20):
            tt = i / 20
            c  = self._lerp_hex(s["hor_top"], s["hor_bot"], tt)
            y0 = SKY_H + int(32*i/20); y1 = SKY_H + int(32*(i+1)/20)
            self.canvas.create_rectangle(0, y0, W, y1, fill=c, outline="")

        # Suelo (se va poniendo verde)
        ground_c  = self._lerp_hex(s5["ground"],  "#304820", t)
        ground2_c = self._lerp_hex(s5["ground2"], "#203010", t)
        self.canvas.create_rectangle(0, SKY_H+30, W, H, fill=ground_c,  outline="")
        self.canvas.create_rectangle(0, SKY_H+52, W, H, fill=ground2_c, outline="")
        grass_c = self._lerp_hex(ground_c, "#44cc44", t * 0.6)
        rng = random.Random(7)
        for gx in range(0, W, 12):
            hg = rng.randint(4, 10)
            self.canvas.create_rectangle(gx, SKY_H+28, gx+9, SKY_H+28+hg,
                                         fill=grass_c, outline="")

        # Sol sube y se achica (amanecer → mediodia)
        sun_y = int((SKY_H * 0.72) * (1.0 - t * 0.55))
        sun_px = 5
        bg_sun = self._lerp_hex(s["sky_top"], s["sky_bot"], sun_y / max(1, SKY_H))
        self._draw_sprite(SUN_SPRITE, SUN_COLORS,
                          x=W//2 - sun_px*5, y=sun_y, px=sun_px,
                          alpha=1.0, bg_color=bg_sun)
        # Resplandor sol
        glow_c = self._lerp_hex("#f08020", "#ffe080", t)
        for r in range(10, 0, -1):
            self.canvas.create_oval(
                W//2 - r*22, sun_y + sun_px*5 - r*6,
                W//2 + r*22, sun_y + sun_px*5 + r*6,
                fill=glow_c, outline="",
            )

        # Nubes (mas blancas conforme avanza el dia)
        cloud_c = self._lerp_hex("#ffccaa", "#eef8ff", t)
        for cx, cy in [(80,70),(300,50),(560,80),(760,45),(900,90)]:
            for dx, dy, cw, ch in [(0,10,55,22),(18,0,75,26),(45,8,55,20)]:
                self.canvas.create_rectangle(cx+dx, cy+dy, cx+dx+cw, cy+dy+ch,
                                             fill=cloud_c, outline="")

        # Aurora (se desvanece con el amanecer)
        if t < 0.65:
            aurora_alpha = 1.0 - t / 0.65
            self._aurora_phase += 0.018
            aurora_colors = ["#ff6ec7","#a78bfa","#34d399","#60a5fa","#fbbf24"]
            for i, col in enumerate(aurora_colors):
                phase  = self._aurora_phase + i * 0.4
                amp    = 20 + 8 * math.sin(phase * 0.7)
                y_base = 30 + i * 22
                pts    = []
                for ss in range(41):
                    fx = ss * (W / 40)
                    fy = y_base + amp * math.sin(phase + ss * 0.35)
                    pts += [fx, fy]
                if len(pts) >= 4:
                    # Mezclar con cielo para simular transparencia
                    sky_at = self._lerp_hex(s["sky_top"], s["sky_bot"],
                                            y_base / SKY_H)
                    col_b  = self._lerp_hex(sky_at, col, aurora_alpha * 0.9)
                    self.canvas.create_line(pts, fill=col_b, width=4, smooth=True)

        # Arboles (se iluminan)
        tc = {
            "X": self._lerp_hex(TREE_COLORS_DAY["X"], "#55cc55", t * 0.5),
            "T": self._lerp_hex(TREE_COLORS_DAY["T"], "#885500", t * 0.5),
            ".": None,
        }
        for (tx, ty), sc in zip(
            [(25, SKY_H-62),(862, SKY_H-62),(140, SKY_H-52),(778, SKY_H-52)],
            [6, 6, 5, 5]
        ):
            self._draw_sprite(TREE_SPRITE, tc, x=tx, y=ty, px=sc)

        # Personaje (dia, sin bufanda)
        self._draw_sprite(CHAR_SPRITE, CHAR_COLORS,
                          x=W//2+60, y=SKY_H-62, px=self.PX)

        # ── TEXTO EN EL CIELO: "Feliz cumple Samirita" ──────
        # Color: dorado amanecer → blanco luminoso
        txt_color  = self._lerp_hex("#ffdd44", "#ffffff", t)
        shad_color = self._lerp_hex("#993300", "#3366aa", t)
        label      = "Feliz cumple Samirita"
        px_letter  = 5   # tamano de cada pixel-bloque
        char_w     = (5 + 1) * px_letter   # 5 cols + 1 espacio
        total_w    = len(label) * char_w
        start_x    = (W - total_w) // 2
        txt_y      = 110  # posicion vertical en el cielo

        # Fondo semi-oscuro para legibilidad (rectángulo suave)
        pad = 10
        bg_txt = self._lerp_hex("#000033", "#003366", t)
        self.canvas.create_rectangle(
            start_x - pad, txt_y - pad,
            start_x + total_w + pad, txt_y + 5 * px_letter + pad,
            fill=bg_txt, outline="", stipple="gray50",
        )
        # Texto con sombra
        draw_pixel_text(self.canvas, label, start_x, txt_y,
                        px_letter, txt_color, shadow_color=shad_color)

        # Destellos animados alrededor del texto
        frame = self._anim_frame
        spark_c = self._lerp_hex("#ffee88", "#aaddff", t)
        for si, (sx, sy_sp) in enumerate([
            (start_x - 20, txt_y + 10),
            (start_x + total_w + 10, txt_y + 8),
            (start_x + total_w//2, txt_y - 16),
            (start_x + 30,  txt_y + 38),
            (start_x + total_w - 40, txt_y + 38),
        ]):
            ph  = frame * 0.14 + si * 1.1
            sz  = int(3 + 4 * abs(math.sin(ph)))
            self.canvas.create_rectangle(sx, sy_sp, sx+sz, sy_sp+sz,
                                         fill=spark_c, outline="")

        # Avanzar el amanecer
        if self._dawn_t < 1.0:
            self._dawn_t = min(1.0, self._dawn_t + 0.002)
            

    # ══ TWINKLE ═══════════════════════════════════════════════

    def _start_twinkle(self):
        def tick():
            for i in range(len(self._twinkle_state)):
                self._twinkle_state[i] += random.uniform(0.03, 0.09)
                if self._twinkle_state[i] > 1.0:
                    self._twinkle_state[i] -= 1.0
            self._anim_frame += 1
            self._draw_scene()
            self._twinkle_job = self.root.after(self.TWINKLE_MS, tick)
        self._twinkle_job = self.root.after(self.TWINKLE_MS, tick)

    # ══ INTERPOLACION DE ETAPAS ═══════════════════════════════

    def _interp_stage(self):
        idx  = min(self.stage, len(SKY_STAGES) - 1)
        idx2 = min(idx + 1, len(SKY_STAGES) - 1)
        t    = self._stage_frac
        a, b = SKY_STAGES[idx], SKY_STAGES[idx2]
        def lerp(key):
            va, vb = a[key], b[key]
            if isinstance(va, float):
                return va + (vb - va) * t
            if isinstance(va, str) and va.startswith("#"):
                return self._lerp_hex(va, vb, t)
            return va
        return {k: lerp(k) for k in a}

    def _advance_stage(self):
        self.stage = min(self.stage + 1, len(SKY_STAGES) - 1)
        self._stage_frac = 0.0
        pal   = SKY_STAGES[self.stage]
        steps = self.FADE_STEPS
        def tick(i):
            self._stage_frac = i / steps
            self._update_ui_colors(pal)
            if i < steps:
                self.root.after(self.FADE_MS, lambda: tick(i + 1))
            else:
                self._stage_frac = 0.0
        tick(0)

    def _update_ui_colors(self, pal):
        self.panel.configure(
            bg="#000010",
            highlightbackground=self._lerp_hex("#1a1a44", pal["btn_fg"], 0.3),
        )
        self.text_lbl.configure(fg=pal["fg"], bg="#000010")
        self.opts_frame.configure(bg="#000010")
        self.btn.configure(
            bg=self._lerp_hex("#0a0a2a", pal["btn_bg"], 0.5),
            fg=pal["btn_fg"],
        )
        for w in self.opts_frame.winfo_children():
            try:
                w.configure(bg=pal["btn_bg"], fg=pal["btn_fg"])
            except Exception:
                pass

    # ══ MAQUINA DE ESCRIBIR ═══════════════════════════════════

    def _typewrite(self, lines, on_done=None):
        self.text_var.set("")
        self._hide_continue()
        self._clear_options()
        completed = []

        def write(li=0, ci=0, current=""):
            if li >= len(lines):
                self.text_var.set(current.rstrip("▌"))
                if on_done:
                    self.root.after(300, on_done)
                return
            line = lines[li]
            if ci < len(line):
                displayed = current.rstrip("▌") + line[ci] + "▌"
                self.text_var.set(displayed)
                self._type_job = self.root.after(
                    self.TYPING_SPD,
                    lambda: write(li, ci+1, displayed.rstrip("▌"))
                )
            else:
                completed.append(line)
                base = "\n".join(completed)
                self.text_var.set(base + "▌")
                self._type_job = self.root.after(
                    self.LINE_PAUSE,
                    lambda: write(li+1, 0, base+"\n")
                )

        write()

    # ══ BOTONES ═══════════════════════════════════════════════

    def _show_continue(self, cb=None):
        self._continue_cb = cb
        self.btn.pack(pady=(0, 12))

    def _hide_continue(self):
        self.btn.pack_forget()

    def _on_continue(self):
        if self._continue_cb:
            cb = self._continue_cb
            self._continue_cb = None
            self._hide_continue()
            cb()

    def _show_options(self, options, on_choice):
        self._clear_options()
        pal = SKY_STAGES[min(self.stage, len(SKY_STAGES)-1)]
        for opt in options:
            b = tk.Button(
                self.opts_frame,
                text=opt["label"],
                font=self.font_btn,
                bd=0, relief="flat", padx=16, pady=5,
                bg=pal["btn_bg"], fg=pal["btn_fg"],
                activebackground=pal["fg"], activeforeground="#000010",
                cursor="hand2",
                command=lambda k=opt["key"]: on_choice(k),
            )
            b.pack(pady=3, ipadx=8)

    def _clear_options(self):
        for w in self.opts_frame.winfo_children():
            w.destroy()

    # ══ FLUJO NARRATIVO ═══════════════════════════════════════

    def _start_intro(self):
        self._intro_step(0)

    def _intro_step(self, i):
        if i >= len(INTRO_BLOCKS) - 1:
            self._typewrite([INTRO_BLOCKS[i]], on_done=self._show_yes)
        else:
            self._typewrite(
                [INTRO_BLOCKS[i]],
                on_done=lambda: self._show_continue(
                    cb=lambda: self._intro_step(i+1)
                )
            )

    def _show_yes(self):
        pal = SKY_STAGES[0]
        b = tk.Button(
            self.opts_frame,
            text="  [ Si ]  ",
            font=self.font_btn,
            bd=0, relief="flat", padx=20, pady=8,
            bg=pal["btn_bg"], fg=pal["btn_fg"],
            activebackground=pal["fg"], activeforeground="#000010",
            cursor="hand2",
            command=self._begin_questions,
        )
        b.pack(pady=8)

    def _begin_questions(self):
        self._clear_options()
        self._advance_stage()
        self.root.after(600, lambda: self._ask(0))

    def _ask(self, qi):
        q = QUESTIONS[qi]
        self._typewrite(q["text"], on_done=lambda: self._show_options(
            q["options"],
            on_choice=lambda k: self._handle(qi, k)
        ))

    def _handle(self, qi, key):
        self._clear_options()
        q = QUESTIONS[qi]
        self.memory[q["id"]] = key
        self._advance_stage()
        self._typewrite(
            q["responses"][key],
            on_done=lambda: self._after_response(qi)
        )

    def _after_response(self, qi):
        if qi < len(NARRATIVE_BETWEEN):
            self._show_continue(cb=lambda: self._narrative(qi, qi+1))
        elif qi + 1 < len(QUESTIONS):
            self._show_continue(cb=lambda: self._ask(qi+1))
        else:
            self._show_continue(cb=self._closing)

    def _narrative(self, ni, next_qi):
        self._advance_stage()
        self._typewrite(
            NARRATIVE_BETWEEN[ni],
            on_done=lambda: self._after_narrative(next_qi)
        )

    def _after_narrative(self, next_qi):
        if next_qi < len(QUESTIONS):
            self._show_continue(cb=lambda: self._ask(next_qi))
        else:
            self._show_continue(cb=self._closing)

    def _closing(self):
        self.stage = len(SKY_STAGES) - 1
        self._stage_frac = 0.0
        self._update_ui_colors(SKY_STAGES[-1])
        self._closing_step(0)

    def _closing_step(self, i):
        if i >= len(CLOSING_BLOCKS):
            self._final()
            return
        self._typewrite(
            CLOSING_BLOCKS[i],
            on_done=lambda: self._show_continue(
                cb=lambda: self._closing_step(i+1)
            )
        )

    def _final(self):
        nombre_str = f", {self.nombre}" if self.nombre else ""
        self._typewrite(
            ["Gracias por existir.",
             f"Feliz cumpleanos{nombre_str}.  * * *"],
            on_done=self._show_landscape_button
        )
        self.root.after(3000, self._rainbow_text)

    def _rainbow_text(self):
        if self._landscape_mode:
            return
        cols = ["#ff6ec7","#a78bfa","#fbbf24","#34d399","#60a5fa","#ffddaa"]
        idx  = [0]
        def cycle():
            if self._landscape_mode:
                return
            self.text_lbl.configure(fg=cols[idx[0] % len(cols)])
            idx[0] += 1
            self.root.after(500, cycle)
        cycle()

    def _show_landscape_button(self):
        pal = SKY_STAGES[-1]
        b = tk.Button(
            self.opts_frame,
            text="  Ver fondo  ",
            font=self.font_btn,
            bd=0, relief="flat", padx=22, pady=9,
            bg=pal["btn_bg"], fg=pal["btn_fg"],
            activebackground="#aaddff", activeforeground="#001030",
            cursor="hand2",
            command=self._enter_landscape,
        )
        b.pack(pady=10)

    def _enter_landscape(self):
        """Activa el modo paisaje completo y oculta el panel."""
        self._landscape_mode = True
        self._dawn_t         = 0.0
        self.panel.place_forget()

    # ══ UTILIDADES DE COLOR ═══════════════════════════════════

    @staticmethod
    def _hex_to_rgb(h):
        h = h.lstrip("#")
        if len(h) == 3:
            h = "".join(c*2 for c in h)
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

    @staticmethod
    def _rgb_to_hex(rgb):
        return "#{:02x}{:02x}{:02x}".format(
            *[max(0, min(255, int(v))) for v in rgb]
        )

    def _lerp_hex(self, a, b, t):
        ra = self._hex_to_rgb(a)
        rb = self._hex_to_rgb(b)
        rc = tuple(ra[i] + (rb[i]-ra[i])*t for i in range(3))
        return self._rgb_to_hex(rc)


# ══════════════════════════════════════════════════════════════════
#  PANTALLA DE NOMBRE
# ══════════════════════════════════════════════════════════════════
class NameScreen:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("L U Z")
        self.root.geometry("500x310")
        self.root.resizable(False, False)
        self.root.configure(bg="#000008")

        fams = tkfont.families()
        mono = next(
            (f for f in ["Lucida Console","Courier New","Courier"] if f in fams),
            "Courier New"
        )
        f_big   = tkfont.Font(family=mono, size=28, weight="bold")
        f_label = tkfont.Font(family=mono, size=11)
        f_entry = tkfont.Font(family=mono, size=13)
        f_btn   = tkfont.Font(family=mono, size=11)
        f_small = tkfont.Font(family=mono, size=8)

        tk.Label(root, text="L  U  Z", font=f_big,
                 bg="#000008", fg="#222244").pack(pady=(38, 2))
        tk.Label(root, text="* . * . * . * . * . *",
                 font=f_label, bg="#000008", fg="#111133").pack()
        tk.Label(root, text="Como te llamas?",
                 font=f_label, bg="#000008", fg="#333366").pack(pady=(14, 4))

        self.entry = tk.Entry(
            root, font=f_entry,
            bg="#0a0a1a", fg="#8888cc",
            insertbackground="#8888cc",
            relief="flat", bd=0,
            justify="center", width=20,
        )
        self.entry.pack(ipady=7, pady=(0, 16))
        self.entry.focus_set()
        self.entry.bind("<Return>", lambda e: self._go())

        tk.Button(
            root, text="[ Comenzar ]",
            font=f_btn, bd=0, relief="flat",
            padx=18, pady=7,
            bg="#0d0d2a", fg="#4444aa",
            activebackground="#1a1a44",
            activeforeground="#9999ff",
            cursor="hand2",
            command=self._go,
        ).pack()

        estado = "VLC listo  ▶" if AUDIO_OK else "tip: pip install python-vlc (para musica)"
        tk.Label(root, text=estado, font=f_small,
                 bg="#000008", fg="#223344").pack(pady=(10, 0))

    def _go(self):
        nombre = self.entry.get().strip()
        for w in self.root.winfo_children():
            w.destroy()
        self.root.geometry("960x580")
        LuzApp(self.root, nombre=nombre)



# ══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    root = tk.Tk()
    NameScreen(root)
    root.mainloop()