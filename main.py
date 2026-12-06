import random
import time
import tkinter as tk
from tkinter import ttk

from snippets import SNIPPETS
from storage import load_scores, save_score


class TypingTrainerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Code Snippet & Typing Speed Trainer")
        self.root.geometry("860x640")
        self.root.minsize(760, 560)
        self.root.configure(bg="#0f172a")

        self.current_category = tk.StringVar(value="Python")
        self.target_text = ""
        self.start_time: float | None = None
        self.finished = False
        self.timer_job: str | None = None

        self._setup_styles()
        self._build_ui()
        self._refresh_leaderboard()
        self.load_new_snippet()

        self.root.bind("<Escape>", lambda _event: self.load_new_snippet())

    def _setup_styles(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Category.TCombobox",
            fieldbackground="#1e293b",
            background="#1e293b",
            foreground="#f8fafc",
            arrowcolor="#38bdf8",
        )

    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg="#0f172a", padx=28, pady=22)
        container.pack(fill=tk.BOTH, expand=True)

        header = tk.Frame(container, bg="#0f172a")
        header.pack(fill=tk.X, pady=(0, 16))

        title_block = tk.Frame(header, bg="#0f172a")
        title_block.pack(side=tk.LEFT)

        tk.Label(
            title_block,
            text="Code Snippet Typing Trainer",
            font=("Segoe UI", 18, "bold"),
            fg="#f8fafc",
            bg="#0f172a",
        ).pack(anchor="w")

        tk.Label(
            title_block,
            text="Start typing below to begin timer  |  Tab = 4 spaces  |  Esc = New snippet",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#0f172a",
        ).pack(anchor="w", pady=(2, 0))

        controls = tk.Frame(header, bg="#0f172a")
        controls.pack(side=tk.RIGHT)

        tk.Label(
            controls,
            text="Category:",
            font=("Segoe UI", 10, "bold"),
            fg="#cbd5e1",
            bg="#0f172a",
        ).pack(side=tk.LEFT, padx=(0, 8))

        category_box = ttk.Combobox(
            controls,
            textvariable=self.current_category,
            values=list(SNIPPETS.keys()),
            state="readonly",
            width=12,
            style="Category.TCombobox",
            font=("Segoe UI", 10),
        )
        category_box.pack(side=tk.LEFT, padx=(0, 10))
        category_box.bind("<<ComboboxSelected>>", lambda _e: self.load_new_snippet())

        new_btn = tk.Button(
            controls,
            text="New Snippet",
            command=self.load_new_snippet,
            font=("Segoe UI", 9, "bold"),
            bg="#0284c7",
            fg="#ffffff",
            activebackground="#0369a1",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            padx=12,
            pady=5,
            cursor="hand2",
        )
        new_btn.pack(side=tk.LEFT)

        stats_bar = tk.Frame(container, bg="#1e293b", padx=18, pady=12)
        stats_bar.pack(fill=tk.X, pady=(0, 14))

        self.wpm_label = self._make_stat_card(stats_bar, "WPM", "0.0")
        self.acc_label = self._make_stat_card(stats_bar, "ACCURACY", "100%")
        self.time_label = self._make_stat_card(stats_bar, "TIME", "0.0s")
        self.status_label = self._make_stat_card(stats_bar, "STATUS", "Ready")

        tk.Label(
            container,
            text="TARGET SNIPPET",
            font=("Segoe UI", 8, "bold"),
            fg="#64748b",
            bg="#0f172a",
        ).pack(anchor="w", pady=(0, 4))

        self.target_box = tk.Text(
            container,
            height=7,
            font=("Consolas", 12),
            bg="#1e293b",
            fg="#94a3b8",
            relief=tk.FLAT,
            padx=14,
            pady=12,
            wrap=tk.WORD,
            state=tk.DISABLED,
            cursor="arrow",
        )
        self.target_box.pack(fill=tk.X, pady=(0, 14))

        self.target_box.tag_configure("correct", foreground="#4ade80")
        self.target_box.tag_configure("wrong", foreground="#ffffff", background="#dc2626")
        self.target_box.tag_configure("cursor", underline=True, foreground="#38bdf8")

        tk.Label(
            container,
            text="YOUR INPUT",
            font=("Segoe UI", 8, "bold"),
            fg="#64748b",
            bg="#0f172a",
        ).pack(anchor="w", pady=(0, 4))

        self.input_box = tk.Text(
            container,
            height=7,
            font=("Consolas", 12),
            bg="#0b1120",
            fg="#f8fafc",
            insertbackground="#38bdf8",
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground="#334155",
            highlightcolor="#38bdf8",
            padx=14,
            pady=12,
            wrap=tk.WORD,
        )
        self.input_box.pack(fill=tk.X, pady=(0, 14))
        self.input_box.bind("<KeyRelease>", self._on_key_release)
        self.input_box.bind("<Tab>", self._handle_tab)

        tk.Label(
            container,
            text="PERSONAL BESTS (TOP 5)",
            font=("Segoe UI", 8, "bold"),
            fg="#64748b",
            bg="#0f172a",
        ).pack(anchor="w", pady=(0, 4))

        self.leaderboard_label = tk.Label(
            container,
            text="No completed runs yet.",
            font=("Consolas", 10),
            fg="#cbd5e1",
            bg="#1e293b",
            justify=tk.LEFT,
            anchor="w",
            padx=14,
            pady=10,
        )
        self.leaderboard_label.pack(fill=tk.X)

    def _make_stat_card(self, parent: tk.Frame, title: str, initial: str) -> tk.Label:
        card = tk.Frame(parent, bg="#1e293b")
        card.pack(side=tk.LEFT, expand=True, fill=tk.X)

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 8, "bold"),
            fg="#94a3b8",
            bg="#1e293b",
        ).pack()

        val = tk.Label(
            card,
            text=initial,
            font=("Segoe UI", 15, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
        )
        val.pack()
        return val

    def _handle_tab(self, _event: tk.Event) -> str:
        self.input_box.insert(tk.INSERT, "    ")
        self._on_key_release()
        return "break"

    def load_new_snippet(self) -> None:
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        category = self.current_category.get()
        choices = SNIPPETS.get(category, SNIPPETS["Python"])
        previous = self.target_text

        self.target_text = random.choice(choices)
        if len(choices) > 1 and self.target_text == previous:
            self.target_text = random.choice([c for c in choices if c != previous])

        self.start_time = None
        self.finished = False

        self.wpm_label.config(text="0.0", fg="#38bdf8")
        self.acc_label.config(text="100%", fg="#38bdf8")
        self.time_label.config(text="0.0s", fg="#38bdf8")
        self.status_label.config(text="Ready", fg="#38bdf8")

        self.target_box.config(state=tk.NORMAL)
        self.target_box.delete("1.0", tk.END)
        self.target_box.insert("1.0", self.target_text)
        self.target_box.tag_add("cursor", "1.0", "1.1")
        self.target_box.config(state=tk.DISABLED)

        self.input_box.config(state=tk.NORMAL)
        self.input_box.delete("1.0", tk.END)
        self.input_box.focus_set()

    def _update_timer(self) -> None:
        if self.start_time is not None and not self.finished:
            elapsed = time.perf_counter() - self.start_time
            self.time_label.config(text=f"{elapsed:.1f}s")
            self.timer_job = self.root.after(100, self._update_timer)

    def _on_key_release(self, _event: tk.Event | None = None) -> None:
        if self.finished:
            return

        typed = self.input_box.get("1.0", "end-1c")

        if typed and self.start_time is None:
            self.start_time = time.perf_counter()
            self.status_label.config(text="Typing...", fg="#facc15")
            self._update_timer()

        self.target_box.config(state=tk.NORMAL)
        for tag in ("correct", "wrong", "cursor"):
            self.target_box.tag_remove(tag, "1.0", tk.END)

        correct_chars = 0
        for idx, char in enumerate(typed):
            if idx >= len(self.target_text):
                break
            start_pos = f"1.0 + {idx} chars"
            end_pos = f"1.0 + {idx + 1} chars"
            if char == self.target_text[idx]:
                self.target_box.tag_add("correct", start_pos, end_pos)
                correct_chars += 1
            else:
                self.target_box.tag_add("wrong", start_pos, end_pos)

        if len(typed) < len(self.target_text):
            cur_start = f"1.0 + {len(typed)} chars"
            cur_end = f"1.0 + {len(typed) + 1} chars"
            self.target_box.tag_add("cursor", cur_start, cur_end)

        self.target_box.config(state=tk.DISABLED)

        elapsed = (time.perf_counter() - self.start_time) if self.start_time else 0.0
        minutes = max(elapsed / 60.0, 1e-6)
        wpm = (correct_chars / 5.0) / minutes if self.start_time else 0.0
        accuracy = (correct_chars / len(typed) * 100.0) if typed else 100.0

        self.wpm_label.config(text=f"{wpm:.1f}")
        self.acc_label.config(text=f"{accuracy:.1f}%")

        if typed == self.target_text:
            self.finished = True
            if self.timer_job:
                self.root.after_cancel(self.timer_job)
                self.timer_job = None

            self.status_label.config(text="Completed!", fg="#4ade80")
            self.input_box.config(state=tk.DISABLED)
            save_score(self.current_category.get(), wpm, accuracy)
            self._refresh_leaderboard()

    def _refresh_leaderboard(self) -> None:
        scores = load_scores()
        if not scores:
            self.leaderboard_label.config(text="No completed runs yet. Finish a snippet to log your WPM!")
            return

        lines = [
            f"#{idx + 1}  {entry['category']:<10} | {entry['wpm']:>5.1f} WPM | {entry['accuracy']:>5.1f}% Acc | {entry['date']}"
            for idx, entry in enumerate(scores)
        ]
        self.leaderboard_label.config(text="\n".join(lines))


if __name__ == "__main__":
    app_root = tk.Tk()
    TypingTrainerApp(app_root)
    app_root.mainloop()
     