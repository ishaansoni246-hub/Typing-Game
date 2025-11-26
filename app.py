# typing_game_modern_tk_ishaan.py
# Lightweight modern typing sprint (Tkinter)
# Clean, compact style to match my personal coding voice.
# Author: Ishaan Soni  
# GitHub: ishaansoni246 (add your handle if you want)  
# Signature: — I.S. (2025)

import tkinter as tk
from tkinter import messagebox
import time
import random
import json
from pathlib import Path
from datetime import datetime

# ---------- CONFIG (easy to tweak) ----------
DURATION = 10                     # seconds
_LEADER = Path("leaderboard_ishaan.json")
SNIPPETS = [
    "The quick brown fox jumps over the lazy dog. - Ishaan Soni",
    "Typing fast requires focus and regular practice - Ishaan Soni.",
    "Open source projects help you learn and build faster - Ishaan Soni.",
    "Write clean code and your future self will thank you - Ishaan Soni.",
    "Good UI is invisible — it helps people get things done. - Ishaan Soni.",
]

# simple theme palette
_BG = "#071022"
_CARD = "#0e1624"
_TX = "#e6eef8"
_MUT = "#9fb0d6"
_ACC = "#4FD1C5"
_PROG = "#2dd4bf"

# ---------- tiny helpers ----------

def _read_leader():
    try:
        if not _LEADER.exists():
            return []
        return json.loads(_LEADER.read_text(encoding="utf8"))
    except Exception:
        return []


def _write_leader(data):
    _LEADER.write_text(json.dumps(data, indent=2), encoding="utf8")


def _wpm(correct_chars, elapsed_seconds):
    mins = elapsed_seconds / 60 if elapsed_seconds > 0 else 1/60
    return round((correct_chars / 5) / mins)


def _accuracy(correct_chars, total):
    return round((correct_chars / total) * 100, 2) if total else 0.0


# ---------- App (my style) ----------
class TypingApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Typing Sprint — I.S.")
        self.geometry("980x600")
        self.configure(bg=_BG)
        self.resizable(False, False)

        # state
        self._target = random.choice(SNIPPETS)
        self._started = False
        self._start_ts = None
        self._finished = False

        self._build()
        self._loop()

    def _build(self):
        # header
        h = tk.Canvas(self, height=110, bg=_BG, highlightthickness=0)
        h.pack(fill="x", pady=(10,0))
        for i, a in enumerate(range(0, 140, 7)):
            color = self._blend(_BG, _ACC, a/140)
            h.create_rectangle(i*8, 0, i*8+8, 110, outline="", fill=color)
        h.create_text(40, 38, anchor="w", text="Typing Sprint", font=("Inter", 22, "bold"), fill=_TX)
        h.create_text(40, 66, anchor="w", text=f"{DURATION}-second sprints — practice daily", font=("Inter", 10), fill=_MUT)

        # canvas cards
        main = tk.Canvas(self, bg=_BG, highlightthickness=0)
        main.pack(fill="both", expand=True, padx=18, pady=10)

        pad = 18
        left_w = 660
        right_w = 260
        card_h = 420
        lx1 = pad; ly1 = 18; lx2 = lx1 + left_w; ly2 = ly1 + card_h
        rx1 = lx2 + 12; rx2 = rx1 + right_w; ry1 = ly1; ry2 = ry1 + card_h

        self._round(main, lx1, ly1, lx2, ly2, r=14, fill=_CARD)
        self._round(main, rx1, ry1, rx2, ry2, r=14, fill=_CARD)

        # left frame overlay (placed over left card area)
        left = tk.Frame(self, bg=_CARD)
        left.place(x=lx1+8, y=ly1+8, width=left_w-16, height=card_h-16)

        tk.Label(left, text="Type this:", bg=_CARD, fg=_MUT, font=("Inter", 10)).pack(anchor="w", pady=(6,0), padx=6)
        self._target_box = tk.Text(left, height=4, wrap="word", bd=0, padx=10, pady=8,
                                   font=("Roboto", 13), bg=_CARD, fg=_TX, highlightthickness=0)
        self._target_box.insert("1.0", self._target)
        self._target_box.configure(state="disabled")
        self._target_box.pack(fill="x", padx=8, pady=(6,8))

        self._input = tk.Text(left, height=5, wrap="word", bd=0, padx=12, pady=8,
                              font=("Roboto Mono", 13), bg="#06101a", fg="#fff", insertbackground="#fff")
        self._input.pack(fill="both", expand=True, padx=8, pady=(0,8))
        self._input.bind("<Key>", self._on_key)

        # progress row
        pr = tk.Frame(left, bg=_CARD)
        pr.pack(fill="x", padx=8, pady=(4,8))
        self._time_lbl = tk.Label(pr, text=f"Time: 0 / {DURATION} sec", bg=_CARD, fg=_MUT, font=("Inter", 10))
        self._time_lbl.pack(side="left")
        self._stat_lbl = tk.Label(pr, text="WPM: 0 • Acc: 0%", bg=_CARD, fg=_MUT, font=("Inter", 10))
        self._stat_lbl.pack(side="left", padx=12)
        self._again = tk.Button(pr, text="Play again", command=self._reset, state="disabled", bg="#0b1620", fg=_TX, bd=0, padx=10)
        self._again.pack(side="right")

        # progress canvas
        self._pbar = tk.Canvas(left, height=10, bg="#071022", highlightthickness=0)
        self._pbar.pack(fill="x", padx=8, pady=(0,6))
        self._p_rect = self._pbar.create_rectangle(0,0,0,10, fill=_PROG, width=0)

        # right frame (leaderboard)
        right = tk.Frame(self, bg=_CARD)
        right.place(x=rx1+8, y=ry1+8, width=right_w-16, height=card_h-16)

        tk.Label(right, text="Leaderboard", bg=_CARD, fg=_TX, font=("Inter", 12, "bold")).pack(anchor="w", padx=8, pady=(6,0))
        self._lb = tk.Listbox(right, bg="#071622", fg=_TX, bd=0, highlightthickness=0, font=("Inter", 10))
        self._lb.pack(fill="both", padx=8, pady=(8,4), ipady=4)
        self._refresh_lb()

        tk.Label(right, text="Name:", bg=_CARD, fg=_MUT, font=("Inter", 9)).pack(anchor="w", padx=8)
        self._name = tk.StringVar(value="Ishaan")
        self._name_entry = tk.Entry(right, textvariable=self._name, bg="#081522", fg=_TX, bd=0, insertbackground=_TX)
        self._name_entry.pack(fill="x", padx=8, pady=(6,0))

        tk.Label(self, text="Made by Ishaan Soni — I.S.", bg=_BG, fg=_MUT, font=("Inter", 8)).place(x=18, y=585)

    # draw rounded card (simple polygon) on canvas
    def _round(self, c, x1, y1, x2, y2, r=12, **opts):
        pts = [
            x1+r, y1,
            x2-r, y1,
            x2, y1,
            x2, y1+r,
            x2, y2-r,
            x2, y2,
            x2-r, y2,
            x1+r, y2,
            x1, y2,
            x1, y2-r,
            x1, y1+r,
            x1, y1,
        ]
        return c.create_polygon(pts, smooth=True, **opts)

    # simple color blend helper
    def _blend(self, a, b, t):
        def _h2rgb(h):
            return tuple(int(h[i:i+2], 16) for i in (1,3,5))
        def _rgb2h(rgb):
            return "#" + "".join(f"{int(max(0,min(255,x))):02x}" for x in rgb)
        ra,ga,ba = _h2rgb(a); rb,gb,bb = _h2rgb(b)
        r = ra + (rb-ra)*t
        g = ga + (gb-ga)*t
        b_ = ba + (bb-ba)*t
        return _rgb2h((r,g,b_))

    def _on_key(self, ev):
        if not self._started:
            self._started = True
            self._start_ts = time.time()
            self._finished = False
            self._again.configure(state="disabled")

    def _loop(self):
        if self._started and not self._finished:
            elapsed = time.time() - self._start_ts
            if elapsed >= DURATION:
                self._finish()
            else:
                typed = self._input.get("1.0", "end-1c")
                correct = sum(1 for i,ch in enumerate(typed) if i < len(self._target) and ch == self._target[i])
                w = _wpm(correct, max(1, elapsed))
                a = _accuracy(correct, len(typed))
                self._time_lbl.config(text=f"Time: {int(elapsed)} / {DURATION} sec")
                self._stat_lbl.config(text=f"WPM: {w} • Acc: {a}%")
                width = self._pbar.winfo_width()
                pct = min(1.0, elapsed / DURATION)
                self._pbar.coords(self._p_rect, 0,0, int(width * pct), 10)
        self.after(100, self._loop)

    def _finish(self):
        self._finished = True
        elapsed = min(time.time() - self._start_ts, DURATION)
        typed = self._input.get("1.0", "end-1c")
        correct = sum(1 for i,ch in enumerate(typed) if i < len(self._target) and ch == self._target[i])
        w = _wpm(correct, elapsed)
        a = _accuracy(correct, len(typed))
        self._stat_lbl.config(text=f"WPM: {w} • Acc: {a}%")
        self._time_lbl.config(text=f"Time: {int(elapsed)} / {DURATION} sec")
        self._again.configure(state="normal")

        # save
        name = (self._name.get() or "Ishaan").strip()
        lb = _read_leader()
        lb.append({"name": name, "wpm": w, "acc": a, "date": datetime.utcnow().isoformat()})
        lb = sorted(lb, key=lambda x: x["wpm"], reverse=True)[:30]
        _write_leader(lb)
        self._refresh_lb()

        messagebox.showinfo("Done", f"WPM: {w}\nAcc: {a}%")

    def _reset(self):
        self._target = random.choice(SNIPPETS)
        self._target_box.configure(state="normal")
        self._target_box.delete("1.0", "end")
        self._target_box.insert("1.0", self._target)
        self._target_box.configure(state="disabled")
        self._input.delete("1.0", "end")
        self._started = False
        self._start_ts = None
        self._finished = False
        self._time_lbl.config(text=f"Time: 0 / {DURATION} sec")
        self._stat_lbl.config(text="WPM: 0 • Acc: 0%")
        self._pbar.coords(self._p_rect, 0,0,0,10)
        self._again.configure(state="disabled")

    def _refresh_lb(self):
        self._lb.delete(0, "end")
        lb = _read_leader()
        if not lb:
            self._lb.insert("end", "No entries yet — be the first!")
        else:
            for i, e in enumerate(lb[:10], start=1):
                self._lb.insert("end", f"{i}. {e['name']} — {e['wpm']} WPM • {e['acc']}%")


if __name__ == '__main__':
    app = TypingApp()
    app.mainloop()
