import tkinter as tk
from tkinter import ttk, messagebox
import random

BG = "#080b10"
PANEL = "#0e131b"
PANEL2 = "#111a25"
BORDER = "#1d3148"
BLUE = "#168cff"
BLUE2 = "#42b5ff"
TEXT = "#e9f2ff"
MUTED = "#8192a8"
GREEN = "#21d68a"

class BocianClub(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("bocian.club")
        self.geometry("1180x760")
        self.minsize(980, 650)
        self.configure(bg=BG)
        self.vars = {}
        self.current_page = "Visuals"
        self._style()
        self._build_shell()
        self.show_page("Visuals")

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground="#172231", background="#172231",
                        foreground=TEXT, arrowcolor=BLUE2, bordercolor=BORDER)
        style.map("TCombobox", fieldbackground=[("readonly", "#172231")],
                  foreground=[("readonly", TEXT)])
        style.configure("Horizontal.TScale", background=PANEL, troughcolor="#1b2b3d")

    def _build_shell(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.sidebar = tk.Frame(self, bg="#090d13", width=220, highlightthickness=1,
                                highlightbackground="#142235")
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.sidebar.grid_propagate(False)

        brand = tk.Frame(self.sidebar, bg="#090d13")
        brand.pack(fill="x", padx=18, pady=(20, 26))
        self.logo = tk.Canvas(brand, width=48, height=48, bg="#090d13", highlightthickness=0)
        self.logo.pack(side="left")
        self._draw_stork_logo(self.logo, 24, 24, 0.78)
        word = tk.Frame(brand, bg="#090d13")
        word.pack(side="left", padx=8)
        tk.Label(word, text="BOCIAN", bg="#090d13", fg=TEXT,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w")
        tk.Label(word, text=".CLUB", bg="#090d13", fg=BLUE2,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")

        tk.Label(self.sidebar, text="C A T E G O R I E S", bg="#090d13",
                 fg="#64748b", font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=20, pady=(0, 10))
        self.nav = {}
        for name, glyph in [("Aimbot", "◎"), ("Visuals", "◉"), ("Exploits", "✣"),
                            ("World", "⊕"), ("Resources", "▤"), ("Settings", "⚙")]:
            b = tk.Button(self.sidebar, text=f"  {glyph}    {name}", anchor="w",
                          command=lambda n=name: self.show_page(n), relief="flat",
                          bd=0, padx=14, pady=10, bg="#090d13", fg="#c8d4e4",
                          activebackground="#122338", activeforeground=BLUE2,
                          font=("Segoe UI", 10, "bold"), cursor="hand2")
            b.pack(fill="x", padx=9, pady=2)
            self.nav[name] = b

        self.license = tk.Frame(self.sidebar, bg="#0c1420", highlightthickness=1,
                                highlightbackground="#1b4c7b")
        self.license.pack(side="bottom", fill="x", padx=14, pady=16)
        tk.Label(self.license, text="◉  bocian.club", bg="#0c1420", fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=12, pady=(12, 4))
        tk.Label(self.license, text="PRO  •  UI DEMO", bg="#0c1420", fg=BLUE2,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=12)
        tk.Label(self.license, text="SIMULATION BUILD", bg="#0c1420", fg=MUTED,
                 font=("Segoe UI", 8)).pack(anchor="w", padx=12, pady=(9, 12))

        self.main = tk.Frame(self, bg=BG)
        self.main.grid(row=0, column=1, sticky="nsew", padx=18, pady=16)
        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(1, weight=1)

        top = tk.Frame(self.main, bg=BG)
        top.grid(row=0, column=0, sticky="ew", pady=(0, 14))
        self.page_title = tk.Label(top, text="VISUALS", bg=BG, fg=TEXT,
                                   font=("Segoe UI", 17, "bold"))
        self.page_title.pack(side="left")
        tk.Label(top, text="●  LOCAL UI SIMULATION", bg=BG, fg=BLUE2,
                 font=("Segoe UI", 9, "bold")).pack(side="right", pady=6)
        self.content = tk.Frame(self.main, bg=BG)
        self.content.grid(row=1, column=0, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_columnconfigure(1, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

    def _draw_stork_logo(self, canvas, x, y, s=1):
        # Original, simple vector-style stork mascot mark.
        canvas.create_oval(x-21*s, y-21*s, x+21*s, y+21*s, fill="#111f32", outline=BLUE, width=2)
        canvas.create_oval(x-12*s, y-14*s, x+11*s, y+13*s, fill="#eaf4ff", outline="#8fcaff", width=1)
        canvas.create_polygon(x+5*s, y-2*s, x+25*s, y+4*s, x+7*s, y+7*s,
                              fill="#ff624e", outline="#ff927f")
        canvas.create_oval(x+2*s, y-7*s, x+5*s, y-4*s, fill="#07111d", outline="")
        canvas.create_arc(x-17*s, y-22*s, x+14*s, y+7*s, start=30, extent=120,
                          style="arc", outline=BLUE2, width=2)

    def clear_content(self):
        for child in self.content.winfo_children():
            child.destroy()
        self.vars.clear()

    def card(self, parent, title, row, col, padx=0, pady=0):
        f = tk.Frame(parent, bg=PANEL, highlightthickness=1, highlightbackground=BORDER)
        f.grid(row=row, column=col, sticky="nsew", padx=padx, pady=pady)
        tk.Label(f, text=title, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=18, pady=(15, 11))
        tk.Frame(f, bg="#1a2a3c", height=1).pack(fill="x", padx=16)
        inner = tk.Frame(f, bg=PANEL)
        inner.pack(fill="both", expand=True, padx=18, pady=12)
        return f, inner

    def check(self, parent, label, default=False, key=None):
        key = key or label
        v = tk.BooleanVar(value=default)
        self.vars[key] = v
        w = tk.Checkbutton(parent, text=label, variable=v, command=self.update_preview,
                           bg=PANEL, fg=TEXT, selectcolor="#17283c", activebackground=PANEL,
                           activeforeground=TEXT, font=("Segoe UI", 9), relief="flat",
                           highlightthickness=0, bd=0, anchor="w")
        w.pack(fill="x", pady=3)
        return w

    def slider(self, parent, label, initial, low, high, key):
        line = tk.Frame(parent, bg=PANEL)
        line.pack(fill="x", pady=7)
        tk.Label(line, text=label, bg=PANEL, fg="#cbd7e7",
                 font=("Segoe UI", 9)).pack(side="left")
        val = tk.IntVar(value=initial)
        self.vars[key] = val
        number = tk.Label(line, textvariable=val, bg="#172231", fg=BLUE2,
                          width=5, font=("Segoe UI", 9, "bold"))
        number.pack(side="right")
        scale = tk.Scale(parent, from_=low, to=high, orient="horizontal", variable=val,
                         command=lambda _=None: self.update_preview(), showvalue=False,
                         bg=PANEL, fg=TEXT, troughcolor="#1b2b3d", activebackground=BLUE,
                         highlightthickness=0, bd=0, sliderrelief="flat", height=14)
        scale.pack(fill="x", pady=(0, 5))
        return scale

    def dropdown(self, parent, label, values, initial, key):
        line = tk.Frame(parent, bg=PANEL)
        line.pack(fill="x", pady=6)
        tk.Label(line, text=label, bg=PANEL, fg="#cbd7e7",
                 font=("Segoe UI", 9)).pack(side="left")
        v = tk.StringVar(value=initial)
        self.vars[key] = v
        cb = ttk.Combobox(line, textvariable=v, values=values, state="readonly", width=12)
        cb.pack(side="right")
        cb.bind("<<ComboboxSelected>>", lambda e: self.update_preview())
        return cb

    def show_page(self, name):
        self.current_page = name
        for n, b in self.nav.items():
            b.configure(bg="#10243a" if n == name else "#090d13",
                        fg=BLUE2 if n == name else "#c8d4e4")
        self.page_title.configure(text=name.upper())
        self.clear_content()
        if name == "Visuals":
            self.visuals_page()
        elif name == "Aimbot":
            self.aimbot_page()
        else:
            self.simple_page(name)

    def visuals_page(self):
        left = tk.Frame(self.content, bg=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 9))
        right = tk.Frame(self.content, bg=BG)
        right.grid(row=0, column=1, sticky="nsew", padx=(9, 0))
        left.grid_rowconfigure(1, weight=1)
        left.grid_columnconfigure(0, weight=1)
        _, config = self.card(left, "ESP CONFIGURATION", 0, 0)
        self.check(config, "Enable ESP", True, "esp")
        self.slider(config, "Render Distance", 200, 25, 500, "render")
        self.check(config, "Show In Local Player", False)
        self.check(config, "Draw In NPC", False)
        self.check(config, "Exclude Deads", False)
        _, features = self.card(left, "FEATURES", 1, 0, pady=(12, 0))
        self.check(features, "Draw Box", True, "box")
        self.dropdown(features, "Box Style", ["Normal", "Corner", "Filled"], "Normal", "boxstyle")
        self.check(features, "Skeleton", True, "skeleton")
        self.check(features, "Draw Head Circle", False)
        self.check(features, "Life Bar", True, "life")
        self.check(features, "Shield Bar", True, "shield")
        self.check(features, "Show Player Name", True, "names")
        self.check(features, "Show Distance", True, "distance")
        self.check(features, "Show Weapon Name", False)
        self.check(features, "Snap Lines", False)
        self.check(features, "Names And Box Color", True)
        _, preview = self.card(right, "LIVE ESP PREVIEW", 0, 0)
        right.grid_rowconfigure(0, weight=1)
        status = tk.Label(preview, text="● SIMULATED", bg=PANEL, fg=BLUE2,
                          font=("Segoe UI", 8, "bold"))
        status.pack(anchor="e")
        self.preview = tk.Canvas(preview, bg="#080e17", height=365, highlightthickness=1,
                                 highlightbackground="#20364d")
        self.preview.pack(fill="both", expand=True, pady=(8, 10))
        tk.Label(preview, text="Change the options to update the preview.\nVisual simulation only.",
                 bg=PANEL, fg=MUTED, justify="center",
                 font=("Segoe UI", 9)).pack(pady=(0, 8))
        self.preview.bind("<Configure>", lambda e: self.update_preview())
        self.update_preview()

    def update_preview(self):
        if not hasattr(self, "preview") or not self.preview.winfo_exists():
            return
        c = self.preview
        c.delete("all")
        w = max(c.winfo_width(), 420)
        h = max(c.winfo_height(), 300)
        c.create_rectangle(0, 0, w, h, fill="#080e17", outline="")
        # Subtle grid / horizon for a mock game-like preview.
        for x in range(0, w, 42):
            c.create_line(x, 0, x, h, fill="#0c1724")
        c.create_line(0, h*0.76, w, h*0.76, fill="#142437")
        enabled = self.vars.get("esp")
        if enabled and not enabled.get():
            c.create_text(w/2, h/2, text="ESP PREVIEW DISABLED", fill=MUTED,
                          font=("Segoe UI", 12, "bold"))
            return
        players = [("JohnDoe", "12m", .20), ("CoolGuy", "34m", .47),
                   ("RandomNoob", "58m", .70), ("SniperX", "78m", .88)]
        for i, (name, dist, px) in enumerate(players):
            bw = 65 if i != 2 else 72
            bh = 170 if i != 2 else 190
            x = int(w*px)
            y = int(h*.55)
            top, bottom = y-bh/2, y+bh/2
            if self.vars.get("box", tk.BooleanVar(value=True)).get():
                c.create_rectangle(x-bw/2, top, x+bw/2, bottom, outline=BLUE, width=2)
            if self.vars.get("skeleton", tk.BooleanVar(value=True)).get():
                head_y = top+24
                c.create_oval(x-10, head_y-10, x+10, head_y+10, outline=BLUE2, width=2)
                c.create_line(x, head_y+10, x, bottom-28, fill=BLUE2, width=2)
                c.create_line(x, top+65, x-20, top+105, fill=BLUE2, width=2)
                c.create_line(x, top+65, x+20, top+105, fill=BLUE2, width=2)
                c.create_line(x, bottom-28, x-18, bottom, fill=BLUE2, width=2)
                c.create_line(x, bottom-28, x+18, bottom, fill=BLUE2, width=2)
            if self.vars.get("life", tk.BooleanVar(value=True)).get():
                c.create_rectangle(x-bw/2-9, top+12, x-bw/2-5, bottom-10, outline="", fill="#1b3140")
                c.create_rectangle(x-bw/2-9, top+12, x-bw/2-5, bottom-42, outline="", fill=GREEN)
            if self.vars.get("shield", tk.BooleanVar(value=True)).get():
                c.create_rectangle(x+bw/2+5, top+30, x+bw/2+9, bottom-10, outline="", fill="#1b3140")
                c.create_rectangle(x+bw/2+5, top+30, x+bw/2+9, top+95, outline="", fill=BLUE)
            if self.vars.get("names", tk.BooleanVar(value=True)).get():
                c.create_text(x, top-17, text=name, fill=BLUE2, font=("Segoe UI", 9, "bold"))
            if self.vars.get("distance", tk.BooleanVar(value=True)).get():
                c.create_text(x, bottom+15, text=dist, fill=TEXT, font=("Segoe UI", 8))
            if self.vars.get("Snap Lines", tk.BooleanVar(value=False)).get():
                c.create_line(w/2, h, x, bottom, fill="#2878b5", dash=(3, 5))

    def aimbot_page(self):
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_columnconfigure(1, weight=1)
        _, a = self.card(self.content, "AIMBOT  •  SIMULATED SETTINGS", 0, 0, padx=(0, 9))
        self.check(a, "Enable", True)
        self.dropdown(a, "Hot Key", ["F1", "F2", "F3", "Mouse 4"], "F1", "aimkey")
        self.dropdown(a, "Hitbox Target", ["Head", "Neck", "Chest"], "Head", "hitbox")
        self.check(a, "Closest FOV", False)
        self.check(a, "Allow NPC", False)
        self.check(a, "Show FOV", True)
        self.slider(a, "FOV Size", 100, 10, 300, "fov")
        self.slider(a, "Smooth Y", 10, 1, 30, "smoothy")
        self.slider(a, "Smooth X", 10, 1, 30, "smoothx")
        self.slider(a, "Max Distance", 300, 25, 500, "aimdistance")
        _, s = self.card(self.content, "SILENT AIM  •  SIMULATED", 0, 1, padx=(9, 0))
        self.check(s, "Enable", False)
        self.dropdown(s, "Hot Key", ["F1", "F2", "F3", "Mouse 4"], "F2", "silentkey")
        self.dropdown(s, "Hitbox Target", ["Head", "Neck", "Chest"], "Head", "silenthitbox")
        self.check(s, "Closest FOV", False)
        self.check(s, "Allow NPC", False)
        self.check(s, "Show FOV", False)
        self.slider(s, "FOV Size", 150, 10, 300, "silentfov")
        self.slider(s, "Max Distance", 200, 25, 500, "silentdistance")
        self.check(s, "Magic Bullet", False)

    def simple_page(self, name):
        self.content.grid_columnconfigure(0, weight=1)
        _, inner = self.card(self.content, name.upper(), 0, 0)
        if name == "Settings":
            self.check(inner, "Launch in compact mode", False)
            self.check(inner, "Remember window size", True)
            self.check(inner, "Show UI notifications", True)
            self.dropdown(inner, "Accent color", ["Blue", "Cyan", "Purple"], "Blue", "accent")
            tk.Button(inner, text="Restore default UI settings", command=lambda: self.show_page("Settings"),
                      bg="#14263a", fg=TEXT, relief="flat", padx=12, pady=8).pack(anchor="w", pady=12)
        elif name == "Resources":
            tk.Label(inner, text="BOCIAN.CLUB  |  UI DEMO BUILD\nNo game process connection or game interaction.",
                     bg=PANEL, fg=MUTED, justify="left", font=("Segoe UI", 10)).pack(anchor="w", pady=12)
        else:
            tk.Label(inner, text=f"{name} controls are visual placeholders in this demo.",
                     bg=PANEL, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", pady=12)
            self.check(inner, "Enable demo toggle", False)
            self.slider(inner, "Demo intensity", 50, 0, 100, "demo_intensity")

if __name__ == "__main__":
    app = BocianClub()
    app.mainloop()
