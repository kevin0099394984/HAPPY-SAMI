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
    [
        "Cuando empezamos a hablar...",
        "pense que iba a descubrir quien eres.",
    ],
    ["Pero descubri algo mejor."],
    [
        "Hay cosas sobre ti",
        "que nunca voy a poder medir.",
        "Tu manera de querer.",
        "Tu forma de resistir.",
        "Lo que has cargado en silencio.",
    ],
    [
        "Cada etapa de tu vida",
        "ha sido guardada.",
        "Los dias faciles.",
        "Los dias que no lo fueron tanto.",
        "Las noches largas.",
        "Las mañanas que igual llegaron.",
    ],
    [
        "Hay alguien que ha estado ahi",
        "en cada uno de esos momentos.",
        "No como espectador.",
        "Sino como quien cuida de cerca",
        "lo que ama profundamente.",
    ],
    [
        "No siempre lo vemos.",
        "A veces lo sentimos apenas.",
        "Pero su presencia no depende",
        "de que nosotros la notemos.",
    ],
    [
        "Este cumpleanos no es solo un numero.",
        "Es evidencia.",
        "De que has sido sostenida.",
        "De que hay proposito en tu historia.",
        "De que cada año tiene un porque.",
    ],
    [
        "Y si hubo momentos oscuros...",
        "si hubo dudas...",
        "si hubo dias en los que no sabia",
        "como seguir...",
        "mira donde estas ahora.",
    ],
    [
        "Llegaste.",
        "Con todo lo que eso significa.",
    ],
    [
        "La vida es un regalo.",
        "Tu vida, especificamente,",
        "es un regalo que el mundo necesitaba.",
    ],
    [
        "Gracias por existir.",
        "Gracias por seguir.",
        "Gracias por ser quien eres.",
    ],
]

# ══════════════════════════════════════════════════════════════════
#  SPRITES PIXEL ART
# ══════════════════════════════════════════════════════════════════

PERSON_SITTING = [
    "........",
    "..XXXX..",
    ".XXXXXX.",
    "..XXXX..",
    "...XX...",
    "..XXXX..",
    ".XXXXXX.",
    "XXXXXXXX",
    ".XXXXXX.",
    "........",
]
PERSON_SITTING_COLORS = {"X": "#c8a882", "S": "#ffffff", ".": None}

CHAIR_SPRITE = [
    "X......X",
    "X......X",
    "X......X",
    "XXXXXXXX",
    "X......X",
    "X......X",
    "........",
    "X......X",
]
CHAIR_COLORS = {"X": "#8B5E3C", ".": None}

MUG_SPRITE = [
    ".XXXX.",
    ".XXXX.",
    "XXXXXX",
    ".XXXX.",
    "..XX..",
]
MUG_COLORS = {"X": "#cc8844", ".": None}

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
def make_stars(n=150, w=960, h=380):
    random.seed(42)
    return [
        (random.randint(0, w), random.randint(0, h),
         random.choice([1, 1, 1, 2]),
         random.uniform(0.3, 1.0))
        for _ in range(n)
    ]

STARS = make_stars()

# ── Letras pixel (5 cols x 5 filas) ──────────────────────────────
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
    TWINKLE_MS = 80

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
        # Modo paisaje final (fogata nocturna)
        self._landscape_mode   = False
        self._fire_particles   = []
        self._anim_frame       = 0
        self._shooting_stars   = []
        self._next_shooting    = random.randint(60, 180)
        self._bright_star_idx  = -1
        self._bright_star_t    = 0.0
        self._next_bright      = random.randint(100, 250)
        self._fire_glow_r      = 0.0
        # MEJORA: persona se sienta en silla derecha
        self._person_in_right_chair = False
        self._person_walk_x         = None   # posición X animada caminando
        self._person_walking        = False
        # Mensaje paisaje
        self._landscape_lines  = [
            "Y si quieres...",
            "puedes quedarte un rato.",
            "",
            "La noche seguira aqui.",
            "Las estrellas tambien.",
            "",
            "Quizas este año no tenga todas las respuestas.",
            "Pero Dios ha estado contigo hasta aqui.",
            "Y eso ya es un hermoso comienzo.",
            "",
            "Toma un cafecito.",
            "Sientate un momento.",
            "Disfruta la noche.",
            "",
            "Feliz cumpleanos.",
        ]
        self._landscape_shown  = 0
        self._landscape_chars  = 0
        self._landscape_typing = False
        self._landscape_done   = False   # MEJORA: bandera para mostrar botón Aceptar
        # Música con VLC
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

        # MEJORA: panel más grande y visible, con borde más pronunciado
        self.panel = tk.Frame(
            self.root, bg="#05051a",
            highlightbackground="#2a2a66", highlightthickness=2,
        )
        self.panel.place(relx=0.5, rely=0.62, anchor="center",
                         width=720, height=280)

        self.text_var = tk.StringVar()
        self.text_lbl = tk.Label(
            self.panel,
            textvariable=self.text_var,
            bg="#05051a", fg=pal["fg"],
            font=self.font_main,
            wraplength=680, justify="center",
            anchor="center",
        )
        self.text_lbl.pack(expand=True, fill="both", padx=16, pady=(20, 6))

        self.opts_frame = tk.Frame(self.panel, bg="#05051a")
        self.opts_frame.pack(pady=(0, 6))

        # MEJORA: botón continuar más visible
        self.btn = tk.Button(
            self.panel, text="[ continuar ]",
            font=self.font_btn,
            bd=0, relief="flat", padx=14, pady=6,
            bg="#14144a", fg="#7777cc",
            activebackground="#2a2a66",
            activeforeground="#ccccff",
            cursor="hand2",
            command=self._on_continue,
        )
        self.btn.pack(pady=(0, 14))
        self.btn.pack_forget()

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

    # ── Música ────────────────────────────────────────────────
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
            self._vlc_player.pause()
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
            self._draw_campfire_night()
        else:
            self._draw_normal_scene()

    # ── Escena normal ─────────────────────────────────────────
    def _draw_normal_scene(self):
        s = self._interp_stage()
        W, H, SKY_H = self.W, self.H, self.SKY_H

        bands = 40
        for i in range(bands):
            t  = i / bands
            c1 = self._lerp_hex(s["sky_top"], s["sky_bot"], t)
            y0 = int(SKY_H * i / bands)
            y1 = int(SKY_H * (i + 1) / bands)
            self.canvas.create_rectangle(0, y0, W, y1, fill=c1, outline="")

        hor_bands = 20
        for i in range(hor_bands):
            t  = i / hor_bands
            c1 = self._lerp_hex(s["hor_top"], s["hor_bot"], t)
            y0 = SKY_H + int(30 * i / hor_bands)
            y1 = SKY_H + int(30 * (i + 1) / hor_bands)
            self.canvas.create_rectangle(0, y0, W, y1, fill=c1, outline="")

        self._draw_ground(s)

        if s["stars"] > 0.01:
            self._draw_stars(s["stars"])

        if s["moon"] > 0.05:
            self._draw_sprite(
                MOON_SPRITE, MOON_COLORS, x=80, y=40, px=5,
                alpha=s["moon"],
                bg_color=self._lerp_hex(s["sky_top"], s["sky_bot"], 0.15),
            )

        if s["sun"] > 0.05:
            self._draw_sun(s)

        if s["clouds"] > 0.05:
            self._draw_clouds(s)

        self._draw_trees(s)

        if s["sun"] > 0.1:
            for r in range(8, 0, -1):
                self.canvas.create_oval(
                    W//2 - r*18, SKY_H - r*6,
                    W//2 + r*18, SKY_H + r*6,
                    fill=s["glow"], outline="",
                )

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
            if i == self._bright_star_idx and self._bright_star_t > 0:
                pulse = math.sin(self._bright_star_t * math.pi)
                intensity = int(255 * min(1.0, alpha * bright + pulse * 0.7))
                size_boost = size + int(pulse * 3)
            else:
                twinkle   = 0.6 + 0.4 * math.sin(self._twinkle_state[i] * math.pi * 2)
                intensity = int(255 * alpha * bright * twinkle)
                size_boost = size
            intensity = max(0, min(255, intensity))
            col = "#{:02x}{:02x}{:02x}".format(intensity, intensity,
                                                 min(255, intensity+30))
            self.canvas.create_rectangle(sx, sy, sx+size_boost, sy+size_boost,
                                         fill=col, outline="")
            if i == self._bright_star_idx and self._bright_star_t > 0:
                pulse = math.sin(self._bright_star_t * math.pi)
                if pulse > 0.3:
                    halo_r = int(pulse * 14)
                    self.canvas.create_oval(
                        sx - halo_r, sy - halo_r,
                        sx + size_boost + halo_r, sy + size_boost + halo_r,
                        outline="#ffffcc", width=1,
                    )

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

    # ══ ESCENA FOGATA NOCTURNA ════════════════════════════════

    def _draw_campfire_night(self):
        W, H = self.W, self.H
        frame = self._anim_frame

        # Cielo nocturno con gradiente
        sky_bands = 50
        for i in range(sky_bands):
            t = i / sky_bands
            c = self._lerp_hex("#000005", "#0a0825", t)
            y0 = int(H * 0.72 * i / sky_bands)
            y1 = int(H * 0.72 * (i+1) / sky_bands)
            self.canvas.create_rectangle(0, y0, W, y1, fill=c, outline="")

        self._draw_mountains()

        ground_h = int(H * 0.72)
        for i in range(6):
            t = i / 6
            gc = self._lerp_hex("#0d0d08", "#181810", t)
            self.canvas.create_rectangle(0, ground_h + i*4, W, ground_h + i*4 + 5,
                                         fill=gc, outline="")
        self.canvas.create_rectangle(0, ground_h + 24, W, H,
                                     fill="#0f0f0a", outline="")

        fire_x = W // 2
        fire_y = ground_h - 10
        glow_pulse = 0.85 + 0.15 * math.sin(frame * 0.18)
        for r in range(18, 0, -1):
            alpha_r = (18 - r) / 18 * glow_pulse
            rc = int(alpha_r * 80)
            gc_v = int(alpha_r * 35)
            col = "#{:02x}{:02x}{:02x}".format(rc, gc_v, 0)
            self.canvas.create_oval(
                fire_x - r*14, fire_y - r*5,
                fire_x + r*14, fire_y + r*8,
                fill=col, outline="",
            )

        self._draw_night_stars(frame)
        self._draw_sprite(MOON_SPRITE, MOON_COLORS, x=820, y=30, px=5)
        self._update_shooting_stars(frame)
        self._draw_shooting_stars()
        self._draw_pine_silhouettes(ground_h)
        self._draw_campfire_scene(fire_x, fire_y, ground_h, frame)
        self._draw_fire(fire_x, fire_y, frame)

        # Sólo dibujar el mensaje si el panel no está oculto (en modo solo fondo no hay mensaje)
        if not self._person_in_right_chair or self._landscape_typing:
            self._draw_landscape_message()

        self._anim_frame += 1

        self._next_bright -= 1
        if self._next_bright <= 0:
            self._bright_star_idx = random.randint(0, len(STARS)-1)
            self._bright_star_t   = 1.0
            self._next_bright     = random.randint(120, 300)
        if self._bright_star_t > 0:
            self._bright_star_t = max(0.0, self._bright_star_t - 0.018)

    def _draw_mountains(self):
        W, H = self.W, self.H
        ground_h = int(H * 0.72)

        far_pts = [0, ground_h]
        for x in range(0, W+1, 30):
            y = ground_h - int(60 * (0.5 + 0.5 * math.sin(x * 0.009 + 1.2)))
            far_pts += [x, y]
        far_pts += [W, ground_h]
        self.canvas.create_polygon(far_pts, fill="#0d0d1a", outline="")

        near_pts = [0, ground_h]
        for x in range(0, W+1, 20):
            y = ground_h - int(85 * (0.4 + 0.6 * math.sin(x * 0.013 + 0.4)))
            near_pts += [x, y]
        near_pts += [W, ground_h]
        self.canvas.create_polygon(near_pts, fill="#080810", outline="")

    def _draw_pine_silhouettes(self, ground_h):
        pine_color = "#060608"
        for (px, base, scale) in [
            (40, ground_h, 1.0), (90, ground_h+4, 0.8),
            (870, ground_h, 1.0), (820, ground_h+4, 0.85),
            (150, ground_h+8, 0.65), (760, ground_h+8, 0.65),
        ]:
            pts = [
                px, base,
                px - int(18*scale), base - int(28*scale),
                px - int(10*scale), base - int(28*scale),
                px - int(10*scale), base - int(48*scale),
                px + int(10*scale), base - int(48*scale),
                px + int(10*scale), base - int(28*scale),
                px + int(18*scale), base - int(28*scale),
            ]
            self.canvas.create_polygon(pts, fill=pine_color, outline="")
            self.canvas.create_rectangle(
                px - int(3*scale), base - int(8*scale),
                px + int(3*scale), base,
                fill="#0a0804", outline=""
            )

    def _draw_night_stars(self, frame):
        for i, (sx, sy, size, bright) in enumerate(STARS):
            if sy > self.H * 0.68:
                continue
            if i == self._bright_star_idx and self._bright_star_t > 0:
                pulse = math.sin(self._bright_star_t * math.pi)
                intensity = int(200 + 55 * pulse)
                sz = size + int(pulse * 4)
                col = "#{:02x}{:02x}{:02x}".format(
                    intensity, intensity, min(255, intensity+20))
                self.canvas.create_rectangle(sx, sy, sx+sz, sy+sz, fill=col, outline="")
                if pulse > 0.4:
                    hr = int(pulse * 20)
                    self.canvas.create_oval(
                        sx-hr, sy-hr, sx+sz+hr, sy+sz+hr,
                        outline="#ffffdd", width=1,
                    )
                    cx_s, cy_s = sx + sz//2, sy + sz//2
                    ray_len = int(pulse * 12)
                    for angle in [0, 90, 180, 270]:
                        rad = math.radians(angle)
                        ex = cx_s + int(ray_len * math.cos(rad))
                        ey = cy_s + int(ray_len * math.sin(rad))
                        self.canvas.create_line(cx_s, cy_s, ex, ey,
                                                fill="#ffffaa", width=1)
                continue
            twinkle = 0.55 + 0.45 * math.sin(
                self._twinkle_state[i] * math.pi * 2 + frame * 0.04
            )
            intensity = int(255 * bright * twinkle)
            intensity = max(30, min(255, intensity))
            col = "#{:02x}{:02x}{:02x}".format(
                intensity, intensity, min(255, intensity+25))
            self.canvas.create_rectangle(sx, sy, sx+size, sy+size, fill=col, outline="")

    def _update_shooting_stars(self, frame):
        self._next_shooting -= 1
        if self._next_shooting <= 0:
            sx = random.randint(100, self.W - 200)
            sy = random.randint(20, int(self.H * 0.35))
            self._shooting_stars.append({
                "x": sx, "y": sy,
                "vx": random.uniform(4, 8),
                "vy": random.uniform(2, 5),
                "life": 30,
                "max_life": 30,
                "tail": [],
            })
            self._next_shooting = random.randint(90, 220)

        alive = []
        for ss in self._shooting_stars:
            ss["tail"].append((ss["x"], ss["y"]))
            if len(ss["tail"]) > 12:
                ss["tail"].pop(0)
            ss["x"] += ss["vx"]
            ss["y"] += ss["vy"]
            ss["life"] -= 1
            if ss["life"] > 0 and ss["x"] < self.W and ss["y"] < self.H * 0.7:
                alive.append(ss)
        self._shooting_stars = alive

    def _draw_shooting_stars(self):
        for ss in self._shooting_stars:
            alpha = ss["life"] / ss["max_life"]
            tail  = ss["tail"]
            for j, (tx, ty) in enumerate(tail):
                t_alpha = (j / len(tail)) * alpha
                intensity = int(255 * t_alpha)
                col = "#{:02x}{:02x}{:02x}".format(intensity, intensity,
                                                     min(255, intensity+30))
                sz = 2 if j > len(tail) - 4 else 1
                self.canvas.create_rectangle(tx, ty, tx+sz, ty+sz,
                                             fill=col, outline="")

    def _draw_fire(self, fx, fy, frame):
        log_col = "#3a1a05"
        self.canvas.create_rectangle(fx-28, fy, fx+28, fy+8, fill=log_col, outline="")
        self.canvas.create_rectangle(fx-24, fy-4, fx+20, fy+4, fill=log_col, outline="")
        for bx_off, by_off in [(-18,2),(-8,0),(4,1),(16,3),(-5,4),(10,4)]:
            ember_b = 0.6 + 0.4 * math.sin(frame*0.22 + bx_off*0.5)
            ec_r = int(200 + 55*ember_b)
            ec_g = int(60 + 40*ember_b)
            self.canvas.create_rectangle(
                fx+bx_off, fy+by_off, fx+bx_off+2, fy+by_off+2,
                fill="#{:02x}{:02x}{:02x}".format(ec_r, ec_g, 0), outline="",
            )
        for layer, (flame_w, flame_h, col_a, col_b) in enumerate([
            (22, 34, "#cc3300", "#ff6600"),
            (14, 26, "#ff6600", "#ffbb00"),
            (7,  18, "#ffcc00", "#ffffff"),
        ]):
            pts = [fx, fy]
            steps = 14
            for si in range(steps + 1):
                t = si / steps
                wave = math.sin(frame * 0.28 + t * math.pi * 2 + layer * 1.1)
                px_f = fx + int(flame_w * (t - 0.5) * 2) + int(wave * 6)
                py_f = fy - int(flame_h * (0.5 + 0.5 * math.sin(t * math.pi)))
                py_f += int(wave * 4)
                pts += [px_f, py_f]
            pts += [fx, fy]
            mix = 0.5 + 0.5 * math.sin(frame * 0.15 + layer)
            col = self._lerp_hex(col_a, col_b, mix)
            if len(pts) >= 6:
                self.canvas.create_polygon(pts, fill=col, outline="", smooth=True)
        for particle in self._fire_particles:
            px_p = int(particle["x"])
            py_p = int(particle["y"])
            alpha_p = particle["life"] / particle["max_life"]
            if alpha_p > 0:
                ic = int(255 * alpha_p)
                spark_c = "#{:02x}{:02x}00".format(ic, min(255, int(ic*0.6)))
                sz_p = 2 if alpha_p > 0.5 else 1
                self.canvas.create_rectangle(px_p, py_p, px_p+sz_p, py_p+sz_p,
                                             fill=spark_c, outline="")
        self._update_fire_particles(fx, fy, frame)

    def _update_fire_particles(self, fx, fy, frame):
        if frame % 4 == 0:
            for _ in range(random.randint(1, 3)):
                self._fire_particles.append({
                    "x": fx + random.uniform(-12, 12),
                    "y": fy - random.uniform(5, 20),
                    "vx": random.uniform(-1.2, 1.2),
                    "vy": random.uniform(-2.5, -0.8),
                    "life": random.randint(10, 28),
                    "max_life": 28,
                })
        alive = []
        for p in self._fire_particles:
            p["x"]  += p["vx"]
            p["y"]  += p["vy"]
            p["vy"] += 0.06
            p["vx"] += random.uniform(-0.1, 0.1)
            p["life"] -= 1
            if p["life"] > 0:
                alive.append(p)
        self._fire_particles = alive

    def _draw_campfire_scene(self, fire_x, fire_y, ground_h, frame):
        glow_pulse = 0.7 + 0.3 * math.sin(frame * 0.18)

        # Silla derecha
        chair_r_x = fire_x + 95
        chair_r_y = ground_h - 48
        self._draw_wooden_chair(chair_r_x, chair_r_y, glow_pulse, flip=True)

        # Silla izquierda (con persona original)
        chair_l_x = fire_x - 110
        chair_l_y = ground_h - 48
        self._draw_wooden_chair(chair_l_x, chair_l_y, glow_pulse, flip=False)
        self._draw_seated_person(chair_l_x, chair_l_y, glow_pulse, frame)

        # MEJORA: persona en silla derecha (cuando se sienta)
        if self._person_in_right_chair:
            self._draw_seated_person_right(chair_r_x, chair_r_y, glow_pulse, frame)
        elif self._person_walking and self._person_walk_x is not None:
            # Mostrar personaje caminando hacia la silla derecha
            self._draw_walking_person(self._person_walk_x, ground_h - 10, glow_pulse, frame)
        else:
            # Silla derecha vacía: solo taza
            self._draw_mug(chair_r_x - 2, chair_r_y - 20, glow_pulse)

    def _draw_wooden_chair(self, cx, cy, glow, flip=False):
        w_dark  = self._lerp_hex("#1a0c02", "#3d1e08", glow * 0.8)
        w_mid   = self._lerp_hex("#2a1205", "#6b3510", glow * 0.8)
        w_light = self._lerp_hex("#3a1a08", "#8b4a18", glow * 0.8)

        d = -1 if flip else 1

        self.canvas.create_rectangle(cx - 20*d, cy - 8, cx + 20*d, cy,
                                     fill=w_mid, outline=w_dark)
        self.canvas.create_rectangle(cx - 20*d, cy - 10, cx + 20*d, cy - 7,
                                     fill=w_light, outline="")
        self.canvas.create_rectangle(cx - 18*d, cy - 44, cx - 12*d, cy - 8,
                                     fill=w_dark, outline="")
        for ry in [cy-42, cy-34, cy-26]:
            self.canvas.create_rectangle(cx - 18*d, ry, cx - 12*d, ry+3,
                                         fill=w_light, outline="")
        for lx_off in [18, 6]:
            self.canvas.create_rectangle(
                cx + lx_off*d - 2, cy, cx + lx_off*d + 2, cy + 28,
                fill=w_dark, outline="")
        for lx_off in [-18, -6]:
            self.canvas.create_rectangle(
                cx + lx_off*d - 2, cy, cx + lx_off*d + 2, cy + 28,
                fill=w_dark, outline="")
        self.canvas.create_rectangle(cx - 18*d, cy+18, cx + 18*d, cy+21,
                                     fill=w_mid, outline="")

    def _draw_seated_person(self, cx, cy, glow, frame):
        fire_warmth = glow
        skin  = self._lerp_hex("#1a0a02", "#c68642", fire_warmth * 0.7)
        hair  = self._lerp_hex("#050202", "#2c1506", fire_warmth * 0.5)
        cloth = self._lerp_hex("#050510", "#2a2a4a", fire_warmth * 0.4)
        warm  = self._lerp_hex("#0a0502", "#4a2010", fire_warmth * 0.6)

        px = 3
        bx = cx - 14

        for leg_x in [bx+2, bx+10]:
            self.canvas.create_rectangle(leg_x, cy-2, leg_x+5*px, cy+8,
                                         fill=cloth, outline="")
        self.canvas.create_rectangle(bx+1, cy+6, bx+8, cy+10,
                                     fill=warm, outline="")
        self.canvas.create_rectangle(bx+10, cy+6, bx+18, cy+10,
                                     fill=warm, outline="")
        self.canvas.create_rectangle(bx+4, cy-22, bx+24, cy-2,
                                     fill=cloth, outline="")
        self.canvas.create_rectangle(bx+1, cy-18, bx+6, cy-4,
                                     fill=warm, outline="")
        self.canvas.create_rectangle(bx+2, cy-5, bx+10, cy-1,
                                     fill=skin, outline="")
        mug_wx = bx + 3
        mug_wy = cy - 12
        self.canvas.create_rectangle(mug_wx, mug_wy+4, mug_wx+8, mug_wy+10,
                                     fill="#cc8844", outline="")
        self.canvas.create_rectangle(mug_wx, mug_wy+2, mug_wx+8, mug_wy+5,
                                     fill="#eeb866", outline="")
        for vi, (vx_off, vy_off) in enumerate([(1,0),(4,-1),(7,0)]):
            vy_anim = vy_off - int(abs(math.sin(frame*0.12 + vi*0.8))*4)
            self.canvas.create_rectangle(
                mug_wx + vx_off, mug_wy + vy_anim,
                mug_wx + vx_off + 1, mug_wy + vy_anim + 2,
                fill="#aaccdd", outline="",
            )
        self.canvas.create_rectangle(bx+20, cy-18, bx+26, cy-4,
                                     fill=warm, outline="")
        self.canvas.create_rectangle(bx+10, cy-26, bx+16, cy-22,
                                     fill=skin, outline="")
        self.canvas.create_rectangle(bx+6, cy-40, bx+22, cy-26,
                                     fill=skin, outline="")
        self.canvas.create_rectangle(bx+5, cy-42, bx+23, cy-36,
                                     fill=hair, outline="")
        self.canvas.create_rectangle(bx+4, cy-40, bx+7, cy-28,
                                     fill=hair, outline="")
        self.canvas.create_rectangle(bx+16, cy-36, bx+19, cy-33,
                                     fill="#1a0a00", outline="")
        self.canvas.create_rectangle(bx+17, cy-35, bx+18, cy-34,
                                     fill="#ffffff", outline="")

    # MEJORA: Persona sentada en silla derecha (mirrored / diferente postura)
    def _draw_seated_person_right(self, cx, cy, glow, frame):
        fire_warmth = glow
        skin  = self._lerp_hex("#1a0a02", "#c68642", fire_warmth * 0.7)
        hair  = self._lerp_hex("#050202", "#2c1506", fire_warmth * 0.5)
        cloth = self._lerp_hex("#050510", "#2a2a4a", fire_warmth * 0.4)
        warm  = self._lerp_hex("#0a0502", "#4a2010", fire_warmth * 0.6)

        px = 3
        # Mirrored: bx desde el otro lado
        bx = cx - 10

        # Piernas
        for leg_x in [bx-12, bx-4]:
            self.canvas.create_rectangle(leg_x, cy-2, leg_x+5*px, cy+8,
                                         fill=cloth, outline="")
        # Pies
        self.canvas.create_rectangle(bx-14, cy+6, bx-6, cy+10,
                                     fill=warm, outline="")
        self.canvas.create_rectangle(bx-4, cy+6, bx+4, cy+10,
                                     fill=warm, outline="")
        # Torso
        self.canvas.create_rectangle(bx-16, cy-22, bx+4, cy-2,
                                     fill=cloth, outline="")
        # Brazo izq (reposando)
        self.canvas.create_rectangle(bx-18, cy-18, bx-12, cy-4,
                                     fill=warm, outline="")
        # Brazo der (con taza, hacia la fogata)
        self.canvas.create_rectangle(bx+2, cy-18, bx+8, cy-4,
                                     fill=warm, outline="")
        self.canvas.create_rectangle(bx+2, cy-5, bx+10, cy-1,
                                     fill=skin, outline="")
        # Taza
        mug_wx = bx + 3
        mug_wy = cy - 12
        self.canvas.create_rectangle(mug_wx, mug_wy+4, mug_wx+8, mug_wy+10,
                                     fill="#cc8844", outline="")
        self.canvas.create_rectangle(mug_wx, mug_wy+2, mug_wx+8, mug_wy+5,
                                     fill="#eeb866", outline="")
        # Vapor del café
        for vi, (vx_off, vy_off) in enumerate([(1,0),(4,-1),(7,0)]):
            vy_anim = vy_off - int(abs(math.sin(frame*0.12 + vi*0.8 + 1.5))*4)
            self.canvas.create_rectangle(
                mug_wx + vx_off, mug_wy + vy_anim,
                mug_wx + vx_off + 1, mug_wy + vy_anim + 2,
                fill="#aaccdd", outline="",
            )
        # Cuello
        self.canvas.create_rectangle(bx-10, cy-26, bx-4, cy-22,
                                     fill=skin, outline="")
        # Cabeza (mirando hacia la fogata / izquierda)
        self.canvas.create_rectangle(bx-20, cy-40, bx-4, cy-26,
                                     fill=skin, outline="")
        # Cabello
        self.canvas.create_rectangle(bx-21, cy-42, bx-3, cy-36,
                                     fill=hair, outline="")
        self.canvas.create_rectangle(bx-5, cy-40, bx-2, cy-28,
                                     fill=hair, outline="")
        # Ojo (mirando hacia fogata)
        self.canvas.create_rectangle(bx-19, cy-36, bx-16, cy-33,
                                     fill="#1a0a00", outline="")
        self.canvas.create_rectangle(bx-18, cy-35, bx-17, cy-34,
                                     fill="#ffffff", outline="")

    # MEJORA: Personaje caminando (animación simple)
    def _draw_walking_person(self, wx, wy, glow, frame):
        fire_warmth = glow
        skin  = self._lerp_hex("#1a0a02", "#c68642", fire_warmth * 0.7)
        hair  = self._lerp_hex("#050202", "#2c1506", fire_warmth * 0.5)
        cloth = self._lerp_hex("#050510", "#2a2a4a", fire_warmth * 0.4)
        warm  = self._lerp_hex("#0a0502", "#4a2010", fire_warmth * 0.6)

        # Piernas alternando con el frame
        leg_swing = int(math.sin(frame * 0.4) * 5)
        # Pierna izq
        self.canvas.create_rectangle(wx-6, wy-8, wx-2, wy + leg_swing,
                                     fill=cloth, outline="")
        # Pierna der
        self.canvas.create_rectangle(wx+2, wy-8, wx+6, wy - leg_swing,
                                     fill=cloth, outline="")
        # Torso
        self.canvas.create_rectangle(wx-8, wy-24, wx+8, wy-8,
                                     fill=cloth, outline="")
        # Brazos
        arm_swing = int(math.sin(frame * 0.4) * 4)
        self.canvas.create_rectangle(wx-12, wy-22, wx-8, wy-10 + arm_swing,
                                     fill=warm, outline="")
        self.canvas.create_rectangle(wx+8,  wy-22, wx+12, wy-10 - arm_swing,
                                     fill=warm, outline="")
        # Cuello
        self.canvas.create_rectangle(wx-3, wy-28, wx+3, wy-24,
                                     fill=skin, outline="")
        # Cabeza
        self.canvas.create_rectangle(wx-8, wy-42, wx+8, wy-28,
                                     fill=skin, outline="")
        # Cabello
        self.canvas.create_rectangle(wx-9, wy-44, wx+9, wy-38,
                                     fill=hair, outline="")

    def _draw_mug(self, mx, my, glow):
        mug_c = self._lerp_hex("#3a2010", "#cc8844", glow * 0.8)
        rim_c = self._lerp_hex("#4a2a14", "#eeb866", glow * 0.8)
        self.canvas.create_rectangle(mx, my+8, mx+14, my+18, fill=mug_c, outline="")
        self.canvas.create_rectangle(mx, my+5, mx+14, my+9, fill=rim_c, outline="")
        self.canvas.create_rectangle(mx+12, my+9, mx+16, my+15, fill=mug_c, outline="")

    def _draw_landscape_message(self):
        if not self._landscape_typing:
            return
        W = self.W
        lines_to_show = self._landscape_lines[:self._landscape_shown]
        if self._landscape_shown < len(self._landscape_lines):
            partial = self._landscape_lines[self._landscape_shown]
            partial_shown = partial[:self._landscape_chars] + ("▌" if partial else "")
            if partial:
                lines_to_show = lines_to_show + [partial_shown]

        txt_y_base = int(self.H * 0.73)
        self.canvas.create_rectangle(
            0, txt_y_base, W, self.H,
            fill="#050508", outline="",
        )
        self.canvas.create_rectangle(
            40, txt_y_base, W-40, txt_y_base+1,
            fill="#2a2a4a", outline="",
        )

        line_h = 17
        y_txt  = txt_y_base + 10
        for line in lines_to_show:
            if line == "":
                y_txt += 6
                continue
            if "Feliz cumpleanos" in line:
                col = "#ffd080"
            elif "Dios" in line:
                col = "#aaddff"
            else:
                col = "#c8c8dd"
            self.canvas.create_text(
                W // 2, y_txt,
                text=line, fill=col,
                font=self.font_main,
                anchor="n",
            )
            y_txt += line_h

    def _tick_landscape_message(self):
        if not self._landscape_typing:
            return
        if self._landscape_shown >= len(self._landscape_lines):
            # MEJORA: mensaje terminado, mostrar botón Aceptar sobre el canvas
            self._landscape_done = True
            self._show_accept_button()
            return

        current_line = self._landscape_lines[self._landscape_shown]

        if current_line == "":
            self._landscape_shown += 1
            self._landscape_chars  = 0
            self.root.after(300, self._tick_landscape_message)
            return

        if self._landscape_chars < len(current_line):
            self._landscape_chars += 1
            delay = 38
        else:
            self._landscape_shown += 1
            self._landscape_chars  = 0
            delay = 750

        if self._landscape_shown < len(self._landscape_lines):
            self.root.after(delay, self._tick_landscape_message)
        else:
            # Terminó, mostrar botón
            self._landscape_done = True
            self.root.after(800, self._show_accept_button)

    # MEJORA: botón Aceptar flotante sobre el canvas
    def _show_accept_button(self):
        self._accept_btn = tk.Button(
            self.root,
            text="  ✦  Aceptar  ✦  ",
            font=self.font_btn,
            bd=0, relief="flat",
            padx=24, pady=10,
            bg="#0a0a22", fg="#8899dd",
            activebackground="#1a1a44",
            activeforeground="#ccddff",
            cursor="hand2",
            command=self._on_accept_landscape,
        )
        # Posicionar en centro inferior, sobre el área del mensaje
        self._accept_btn.place(relx=0.5, rely=0.94, anchor="center")

    # MEJORA: al aceptar, ocultar mensaje y animar persona a silla derecha
    def _on_accept_landscape(self):
        # Ocultar botón aceptar
        if hasattr(self, '_accept_btn'):
            self._accept_btn.place_forget()
        # Detener tipeo del mensaje
        self._landscape_typing = False
        # Iniciar animación de caminar a la silla derecha
        W = self.W
        fire_x = W // 2
        ground_h = int(self.H * 0.72)
        # El personaje empieza desde fuera de pantalla (derecha) y camina hacia la silla
        start_x = fire_x + 200
        target_x = fire_x + 95   # posición silla derecha
        self._person_walk_x = start_x
        self._person_walk_target = target_x
        self._person_walk_ground = ground_h
        self._person_walking = True
        self._animate_walk()

    def _animate_walk(self):
        if not self._person_walking:
            return
        target = self._person_walk_target
        speed = 4
        self._person_walk_x -= speed
        if self._person_walk_x <= target:
            self._person_walk_x = target
            self._person_walking = False
            self._person_in_right_chair = True
        else:
            self.root.after(30, self._animate_walk)

    # ══ TWINKLE ═══════════════════════════════════════════════

    def _start_twinkle(self):
        def tick():
            for i in range(len(self._twinkle_state)):
                self._twinkle_state[i] += random.uniform(0.02, 0.07)
                if self._twinkle_state[i] > 1.0:
                    self._twinkle_state[i] -= 1.0
            self._anim_frame += 1
            self._draw_scene()
            self._twinkle_job = self.root.after(self.TWINKLE_MS, tick)
        self._twinkle_job = self.root.after(self.TWINKLE_MS, tick)

    # ══ INTERPOLACIÓN ════════════════════════════════════════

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
            bg="#05051a",
            highlightbackground=self._lerp_hex("#2a2a66", pal["btn_fg"], 0.3),
        )
        self.text_lbl.configure(fg=pal["fg"], bg="#05051a")
        self.opts_frame.configure(bg="#05051a")
        self.btn.configure(
            bg=self._lerp_hex("#14144a", pal["btn_bg"], 0.5),
            fg=pal["btn_fg"],
        )
        for w in self.opts_frame.winfo_children():
            try:
                w.configure(bg=pal["btn_bg"], fg=pal["btn_fg"])
            except Exception:
                pass

    # ══ MÁQUINA DE ESCRIBIR ══════════════════════════════════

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

    # ══ BOTONES ══════════════════════════════════════════════

    def _show_continue(self, cb=None):
        self._continue_cb = cb
        self.btn.pack(pady=(0, 14))
        # MEJORA: elevar el panel para que los botones sean clicables
        self.panel.lift()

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
                bd=0, relief="flat", padx=16, pady=6,
                bg=pal["btn_bg"], fg=pal["btn_fg"],
                activebackground=pal["fg"], activeforeground="#000010",
                cursor="hand2",
                command=lambda k=opt["key"]: on_choice(k),
            )
            b.pack(pady=3, ipadx=8)
        # MEJORA: elevar el panel para que los botones sean clicables
        self.panel.lift()

    def _clear_options(self):
        for w in self.opts_frame.winfo_children():
            w.destroy()

    # ══ FLUJO NARRATIVO ══════════════════════════════════════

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
        self.panel.lift()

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
            [
                "Hoy es un dia especial.",
                f"Feliz cumpleanos{nombre_str}.",
                "* * *",
            ],
            on_done=self._show_landscape_button
        )
        self.root.after(2000, self._rainbow_text)

    def _rainbow_text(self):
        if self._landscape_mode:
            return
        cols = ["#ffcc88","#ffaacc","#aaccff","#aaffcc","#ffeebb","#ccaaff"]
        idx  = [0]
        def cycle():
            if self._landscape_mode:
                return
            self.text_lbl.configure(fg=cols[idx[0] % len(cols)])
            idx[0] += 1
            self.root.after(600, cycle)
        cycle()

    def _show_landscape_button(self):
        b = tk.Button(
            self.opts_frame,
            text="  Sentarse junto a la fogata  ",
            font=self.font_btn,
            bd=0, relief="flat", padx=22, pady=9,
            bg="#0d1a2a", fg="#7799cc",
            activebackground="#1a3050", activeforeground="#ccddff",
            cursor="hand2",
            command=self._enter_landscape,
        )
        b.pack(pady=10)
        self.panel.lift()

    def _enter_landscape(self):
        self._landscape_mode   = True
        self.panel.place_forget()
        self._landscape_typing = True
        self._landscape_shown  = 0
        self._landscape_chars  = 0
        self.root.after(2000, self._tick_landscape_message)

    # ══ UTILIDADES DE COLOR ══════════════════════════════════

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
#  BROMA INICIAL
# ══════════════════════════════════════════════════════════════════
SEQ_ERRORS = [
    ("Error crítico",
     "Se ha producido un error crítico en la aplicación.\nCódigo: 0x0000142A"),
    ("Error fatal",
     "La aplicación ha encontrado un error fatal y debe cerrarse.\nCódigo: 0xC0000005"),
    ("Software no responde",
     "Luz.exe no responde.\nEsperando respuesta del sistema..."),
    ("Fallo inesperado",
     "Se ha producido un fallo inesperado durante la inicialización.\nCódigo: 0x8007045D"),
    ("Error del sistema",
     "El sistema ha detectado una operación no válida.\nCódigo: 0x0000007E"),
    ("Excepción no controlada",
     "Se ha producido una excepción no controlada en el módulo principal.\nCódigo: 0xE06D7363"),
    ("Memoria insuficiente",
     "No hay suficiente memoria para completar esta operación.\nCódigo: 0x8007000E"),
]

SIMUL_EXTRA_ERRORS = [
    ("Error crítico", "Conflicto entre múltiples instancias.\nCódigo: 0x00000050"),
    ("Fallo inesperado", "El controlador no responde.\nCódigo: 0x0000009C"),
    ("Error del sistema", "Desbordamiento de pila detectado.\nCódigo: 0xC00000FD"),
]
SIMUL_ERROR_POOL  = SEQ_ERRORS + SIMUL_EXTRA_ERRORS
SIMUL_ERROR_COUNT = 9


class FakeErrorWindow:
    def __init__(self, root, title, message, x=None, y=None,
                 on_close=None, width=380, height=150):
        self.root      = root
        self.on_close  = on_close

        self.win = tk.Toplevel(root)
        self.win.title(title)
        self.win.resizable(False, False)
        self.win.configure(bg="#ECE9D8")

        if x is None or y is None:
            sw = root.winfo_screenwidth()
            sh = root.winfo_screenheight()
            x = random.randint(10, max(11, sw - width - 10))
            y = random.randint(10, max(11, sh - height - 60))
        self.win.geometry(f"{width}x{height}+{x}+{y}")
        self.win.attributes("-topmost", True)
        self.win.protocol("WM_DELETE_WINDOW", self._accept)

        body = tk.Frame(self.win, bg="#ECE9D8")
        body.pack(expand=True, fill="both", padx=14, pady=12)

        icon = tk.Canvas(body, width=36, height=36, bg="#ECE9D8",
                          highlightthickness=0)
        icon.pack(side="left", padx=(0, 12), anchor="n")
        icon.create_oval(2, 2, 34, 34, fill="#cc0000", outline="#660000", width=2)
        icon.create_line(11, 11, 25, 25, fill="white", width=4)
        icon.create_line(25, 11, 11, 25, fill="white", width=4)

        tk.Label(
            body, text=message, bg="#ECE9D8", fg="#000000",
            font=("Tahoma", 9), justify="left", anchor="nw",
            wraplength=width - 70,
        ).pack(side="left", fill="both", expand=True)

        btn_frame = tk.Frame(self.win, bg="#ECE9D8")
        btn_frame.pack(pady=(0, 10))
        ok_btn = tk.Button(
            btn_frame, text="Aceptar", width=10, font=("Tahoma", 9),
            command=self._accept,
        )
        ok_btn.pack()
        ok_btn.focus_set()

    def _accept(self):
        self.win.destroy()
        if self.on_close:
            self.on_close()


def _run_sequential_errors(root, index, on_all_done):
    if index >= len(SEQ_ERRORS):
        on_all_done()
        return
    title, msg = SEQ_ERRORS[index]
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    x = sw // 2 - 190
    y = sh // 2 - 75
    FakeErrorWindow(
        root, title, msg, x=x, y=y,
        on_close=lambda: _run_sequential_errors(root, index + 1, on_all_done),
    )


def _run_simultaneous_errors(root, on_all_done):
    remaining = [SIMUL_ERROR_COUNT]

    def _one_closed():
        remaining[0] -= 1
        if remaining[0] <= 0:
            on_all_done()

    for _ in range(SIMUL_ERROR_COUNT):
        title, msg = random.choice(SIMUL_ERROR_POOL)
        FakeErrorWindow(root, title, msg, on_close=_one_closed)


def _show_final_joke(root, on_finish):
    win = tk.Toplevel(root)
    win.title("Aviso")
    win.resizable(False, False)
    win.configure(bg="#ECE9D8")

    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    w, h = 430, 175
    win.geometry(f"{w}x{h}+{sw//2 - w//2}+{sh//2 - h//2}")
    win.attributes("-topmost", True)

    body = tk.Frame(win, bg="#ECE9D8")
    body.pack(expand=True, fill="both", padx=16, pady=14)

    icon = tk.Canvas(body, width=36, height=36, bg="#ECE9D8", highlightthickness=0)
    icon.pack(side="left", padx=(0, 12), anchor="n")
    icon.create_oval(2, 2, 34, 34, fill="#2a9d2a", outline="#155515", width=2)
    icon.create_text(18, 18, text="!", fill="white", font=("Tahoma", 18, "bold"))

    mensaje = (
        "Esta bien, ya no te quito la paciencia. 😅\n"
        "Era bromita.\n"
        "Ahora si, disfrutemos la aplicacion."
    )
    tk.Label(
        body, text=mensaje, bg="#ECE9D8", fg="#000000",
        font=("Tahoma", 9), justify="left", anchor="nw",
    ).pack(side="left", fill="both", expand=True)

    def _finish():
        win.destroy()
        on_finish()

    win.protocol("WM_DELETE_WINDOW", _finish)
    btn_frame = tk.Frame(win, bg="#ECE9D8")
    btn_frame.pack(pady=(0, 10))
    tk.Button(btn_frame, text="Aceptar", width=10, font=("Tahoma", 9),
              command=_finish).pack()


def _start_prank_sequence(root, on_finish):
    def after_sequential():
        _run_simultaneous_errors(root, on_all_done=after_simultaneous)

    def after_simultaneous():
        _show_final_joke(root, on_finish=on_finish)

    _run_sequential_errors(root, 0, on_all_done=after_sequential)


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
def _start_real_app(root):
    root.deiconify()
    NameScreen(root)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("L U Z")
    root.withdraw()
    _start_prank_sequence(root, on_finish=lambda: _start_real_app(root))
    root.mainloop()