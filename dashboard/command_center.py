
import os
import sys
import json
import subprocess
import tkinter as tk

from pathlib import Path
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

from intelligence.fact_engine import FactEngine


ROOT = Path(__file__).resolve().parents[1]


class CommandCenter:

    BG = "#090d13"
    PANEL = "#111923"
    BORDER = "#263342"

    ACCENT = "#00b4ff"
    TEXT = "#e2e8f0"
    MUTED = "#94a3b8"
    GREEN = "#22c55e"
    RED = "#ef4444"
    AMBER = "#d97706"

    def __init__(self):

        self.root = tk.Tk()

        self.root.title(
            "VIGILANTE AI | Command Centre"
        )

        self.root.geometry("1200x800")
        self.root.minsize(1000, 650)

        self.root.configure(bg=self.BG)

        self.processes = {}
        self.facts = FactEngine()
        self.logo_image = None
        self.navigation_buttons = {}

        self.status = tk.StringVar(
            value="COMMAND CENTRE READY"
        )

        self.configure_styles()
        self.build_interface()
        self.show_overview()

    def configure_styles(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=self.PANEL,
            foreground=self.TEXT,
            fieldbackground=self.PANEL,
            rowheight=36,
            borderwidth=0,
            font=("Consolas", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=self.BORDER,
            foreground=self.ACCENT,
            relief="flat",
            font=("Consolas", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#16405a")
            ]
        )

    def label(
        self,
        parent,
        text,
        size=12,
        color=None,
        bold=False,
        bg=None
    ):

        return tk.Label(
            parent,
            text=text,
            font=(
                "Consolas",
                size,
                "bold" if bold else "normal"
            ),
            fg=color or self.TEXT,
            bg=bg or self.BG
        )

    def button(self, parent, text, command):

        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Consolas", 11),
            fg=self.TEXT,
            bg=self.PANEL,
            activebackground="#16405a",
            activeforeground=self.ACCENT,
            relief="flat",
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2",
            borderwidth=0
        )

    def build_header(self):

        header = tk.Frame(
            self.root,
            bg=self.BG
        )

        header.pack(
            fill="x",
            padx=20,
            pady=(10, 5)
        )

        logo_path = ROOT / "assets" / "logo.png"

        logo_loaded = False

        if logo_path.exists():

            try:

                with Image.open(logo_path) as source:

                    image = source.convert("RGB")

                    image.thumbnail(
                        (230, 150),
                        Image.Resampling.LANCZOS
                    )

                self.logo_image = ImageTk.PhotoImage(
                    image
                )

                tk.Label(
                    header,
                    image=self.logo_image,
                    bg=self.BG,
                    borderwidth=0
                ).pack(
                    side="left",
                    padx=(0, 20)
                )

                logo_loaded = True

            except (OSError, ValueError):

                logo_loaded = False

        if not logo_loaded:

            self.label(
                header,
                "V",
                48,
                self.ACCENT,
                True
            ).pack(
                side="left",
                padx=(0, 20)
            )

        title_area = tk.Frame(
            header,
            bg=self.BG
        )

        title_area.pack(
            side="left",
            fill="both",
            expand=True,
            pady=15
        )

        self.label(
            title_area,
            "VIGILANTE AI",
            26,
            self.ACCENT,
            True
        ).pack(anchor="w")

        self.label(
            title_area,
            "AUTONOMOUS SIMULATION & INTELLIGENCE",
            11,
            self.MUTED
        ).pack(
            anchor="w",
            pady=(5, 0)
        )

        self.label(
            title_area,
            "SIMULATE. ADAPT. LEARN.",
            10,
            self.MUTED
        ).pack(
            anchor="w",
            pady=(5, 0)
        )

        system = tk.Frame(
            header,
            bg=self.BG
        )

        system.pack(
            side="right",
            padx=15
        )

        self.label(
            system,
            "● LOCAL SYSTEM",
            11,
            self.GREEN,
            True
        ).pack(anchor="e")

        self.label(
            system,
            "VERSION 1.0",
            10,
            self.MUTED
        ).pack(
            anchor="e",
            pady=5
        )

        tk.Frame(
            self.root,
            height=1,
            bg=self.BORDER
        ).pack(
            fill="x",
            padx=20
        )

    def build_interface(self):

        self.build_header()

        footer = tk.Label(
            self.root,
            textvariable=self.status,
            bg=self.PANEL,
            fg=self.GREEN,
            font=("Consolas", 10),
            anchor="w",
            padx=15,
            pady=8
        )

        footer.pack(
            fill="x",
            side="bottom"
        )

        body = tk.Frame(
            self.root,
            bg=self.BG
        )

        body.pack(
            fill="both",
            expand=True
        )

        sidebar = tk.Frame(
            body,
            bg=self.PANEL,
            width=220
        )

        sidebar.pack(
            side="left",
            fill="y",
            padx=(15, 8),
            pady=10
        )

        sidebar.pack_propagate(False)

        self.label(
            sidebar,
            "OPERATIONS",
            11,
            self.ACCENT,
            True,
            self.PANEL
        ).pack(
            anchor="w",
            padx=15,
            pady=12
        )

        modules = [
            (
                "Overview",
                self.show_overview
            ),
            (
                "Single Agent",
                lambda: self.launch("main.py")
            ),
            (
                "Multi-Agent",
                lambda: self.launch("multi_main.py")
            ),
            (
                "Adaptive Lab",
                lambda: self.launch("adaptive_main.py")
            ),
            (
                "Predictive Analytics",
                self.show_analytics
            ),
            (
                "Run Experiments",
                lambda: self.launch("experiment_main.py")
            ),
            (
                "RL Laboratory",
                lambda: self.launch("rl_main.py")
            ),
            (
                "Train RL Agent",
                lambda: self.launch("train_main.py")
            ),
            (
                "Local AI Analyst",
                lambda: self.launch("intelligence_main.py")
            ),
            (
                "Verified Report",
                self.show_report
            ),
            (
                "Exported Data",
                self.open_data
            )
        ]

        nav_canvas = tk.Canvas(
            sidebar,
            bg=self.PANEL,
            highlightthickness=0
        )

        nav_scrollbar = tk.Scrollbar(
            sidebar,
            orient="vertical",
            command=nav_canvas.yview
        )

        nav_canvas.configure(
            yscrollcommand=nav_scrollbar.set
        )

        nav_scrollbar.pack(
            side="right",
            fill="y"
        )

        nav_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        nav_frame = tk.Frame(
            nav_canvas,
            bg=self.PANEL
        )

        nav_window = nav_canvas.create_window(
            (0, 0),
            window=nav_frame,
            anchor="nw"
        )

        nav_frame.bind(
            "<Configure>",
            lambda event: nav_canvas.configure(
                scrollregion=nav_canvas.bbox("all")
            )
        )

        nav_canvas.bind(
            "<Configure>",
            lambda event: nav_canvas.itemconfigure(
                nav_window,
                width=event.width
            )
        )

        for name, action in modules:

            button = self.button(
                nav_frame,
                name,
                action
            )

            button.pack(
                fill="x",
                padx=5,
                pady=1
            )

            self.navigation_buttons[name] = button

        self.content = tk.Frame(
            body,
            bg=self.BG
        )

        self.content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    def highlight_navigation(self, selected):

        for name, button in self.navigation_buttons.items():

            button.configure(
                bg=(
                    "#16405a"
                    if name == selected
                    else self.PANEL
                ),
                fg=(
                    self.ACCENT
                    if name == selected
                    else self.TEXT
                )
            )

    def clear_content(self):

        for widget in self.content.winfo_children():

            widget.destroy()

    def load_experiments(self):

        path = (
            ROOT
            / "data"
            / "experiments"
            / "experiment_report.json"
        )

        with path.open(
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def page_title(self, title, refresh=None):

        row = tk.Frame(
            self.content,
            bg=self.BG
        )

        row.pack(
            fill="x",
            pady=(0, 15)
        )

        self.label(
            row,
            title,
            18,
            self.ACCENT,
            True
        ).pack(side="left")

        if refresh:

            self.button(
                row,
                "REFRESH",
                refresh
            ).pack(side="right")

    def metric(self, parent, name, value):

        card = tk.Frame(
            parent,
            bg=self.PANEL
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=4
        )

        self.label(
            card,
            name,
            9,
            self.MUTED,
            bg=self.PANEL
        ).pack(
            anchor="w",
            padx=12,
            pady=(12, 4)
        )

        self.label(
            card,
            value,
            22,
            self.ACCENT,
            True,
            self.PANEL
        ).pack(
            anchor="w",
            padx=12,
            pady=(0, 12)
        )

    def show_overview(self):

        self.clear_content()

        self.highlight_navigation("Overview")

        self.page_title(
            "SYSTEM OVERVIEW",
            self.show_overview
        )

        try:

            experiments = self.load_experiments()

            trials = sum(
                s["total_trials"]
                for s in experiments
            )

            successes = sum(
                s["successful_trials"]
                for s in experiments
            )

            instances = sum(
                s["agent_count"] * s["total_trials"]
                for s in experiments
            )

            success_rate = (
                successes / trials * 100
            )

            learning = self.facts.learning()

        except (
            OSError,
            ValueError,
            KeyError,
            ZeroDivisionError
        ) as error:

            messagebox.showerror(
                "Data unavailable",
                str(error)
            )

            return

        metrics = tk.Frame(
            self.content,
            bg=self.BG
        )

        metrics.pack(fill="x")

        self.metric(
            metrics,
            "SIMULATIONS",
            f"{trials:,}"
        )

        self.metric(
            metrics,
            "AGENT INSTANCES",
            f"{instances:,}"
        )

        self.metric(
            metrics,
            "MISSION SUCCESS",
            f"{success_rate:.1f}%"
        )

        self.metric(
            metrics,
            "RL EFFICIENCY",
            f"{learning['path_efficiency_percentage']}%"
        )

        self.label(
            self.content,
            "MISSION RELIABILITY",
            14,
            self.ACCENT,
            True
        ).pack(
            anchor="w",
            pady=(18, 10)
        )

        chart_frame = tk.Frame(
            self.content,
            bg=self.BG
        )

        chart_frame.pack(
            fill="both",
            expand=True
        )

        experiments = sorted(
            experiments,
            key=lambda item:
                item["mission_success_probability"],
            reverse=True
        )

        for item in experiments:

            row = tk.Frame(
                chart_frame,
                bg=self.BG
            )

            row.pack(
                fill="x",
                expand=True,
                pady=3
            )

            name = item["scenario"]

            rate = item[
                "mission_success_probability"
            ]

            self.label(
                row,
                name,
                10
            ).pack(anchor="w")

            bar = tk.Canvas(
                row,
                height=18,
                bg=self.BORDER,
                highlightthickness=0
            )

            bar.pack(
                side="left",
                fill="x",
                expand=True
            )

            color = (
                self.ACCENT if rate >= 95
                else self.AMBER if rate >= 80
                else self.RED
            )

            def redraw(
                event,
                canvas=bar,
                value=rate,
                fill=color
            ):

                canvas.delete("all")

                canvas.create_rectangle(
                    0,
                    0,
                    event.width * value / 100,
                    18,
                    fill=fill,
                    outline=""
                )

            bar.bind(
                "<Configure>",
                redraw
            )

            self.label(
                row,
                f"{rate:.1f}%",
                11
            ).pack(
                side="right",
                padx=10
            )

        self.status.set(
            "OVERVIEW | EXPERIMENTAL DATA LOADED"
        )

    def show_analytics(self):

        self.clear_content()

        self.highlight_navigation(
            "Predictive Analytics"
        )

        self.page_title(
            "PREDICTIVE ANALYTICS",
            self.show_analytics
        )

        columns = (
            "scenario",
            "agents",
            "success",
            "ticks",
            "replans"
        )

        table = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings"
        )

        headings = [
            ("scenario", "SCENARIO", 180),
            ("agents", "AGENTS", 65),
            ("success", "SUCCESS", 80),
            ("ticks", "AVG TICKS", 90),
            ("replans", "REPLANS", 85)
        ]

        for column, name, width in headings:

            table.heading(
                column,
                text=name
            )

            table.column(
                column,
                width=width,
                anchor="center"
            )

        table.tag_configure(
            "high",
            foreground=self.GREEN
        )

        table.tag_configure(
            "medium",
            foreground=self.AMBER
        )

        table.tag_configure(
            "low",
            foreground=self.RED
        )

        try:

            for item in self.load_experiments():

                rate = item[
                    "mission_success_probability"
                ]

                tag = (
                    "high" if rate >= 95
                    else "medium" if rate >= 80
                    else "low"
                )

                table.insert(
                    "",
                    "end",
                    values=(
                        item["scenario"],
                        item["agent_count"],
                        f"{rate:.2f}%",
                        item["average_ticks_all_trials"],
                        item["average_replans"]
                    ),
                    tags=(tag,)
                )

        except (
            OSError,
            ValueError,
            KeyError
        ) as error:

            messagebox.showerror(
                "Analytics error",
                str(error)
            )

        table.pack(
            fill="both",
            expand=True
        )

        self.label(
            self.content,
            "Results represent simulated conditions, "
            "not real-world validation.",
            10,
            self.MUTED
        ).pack(
            anchor="w",
            pady=10
        )

        self.status.set(
            "ANALYTICS | COMPARATIVE EXPERIMENTS"
        )

    def show_report(self):

        self.clear_content()

        self.highlight_navigation(
            "Verified Report"
        )

        self.page_title(
            "VERIFIED INTELLIGENCE REPORT",
            self.show_report
        )

        frame = tk.Frame(
            self.content,
            bg=self.PANEL
        )

        frame.pack(
            fill="both",
            expand=True
        )

        scrollbar = tk.Scrollbar(frame)

        scrollbar.pack(
            side="right",
            fill="y"
        )

        report = tk.Text(
            frame,
            bg=self.PANEL,
            fg=self.TEXT,
            font=("Consolas", 11),
            relief="flat",
            padx=15,
            pady=15,
            wrap="word",
            yscrollcommand=scrollbar.set
        )

        report.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.configure(
            command=report.yview
        )

        try:

            report.insert(
                "1.0",
                self.facts.full_report()
            )

        except (
            OSError,
            ValueError,
            KeyError
        ) as error:

            report.insert(
                "1.0",
                f"Unable to load report: {error}"
            )

        report.configure(
            state="disabled"
        )

        self.status.set(
            "VERIFIED REPORT | PYTHON ANALYTICS"
        )

    def launch(self, filename):

        path = ROOT / filename

        if not path.exists():

            messagebox.showerror(
                "Module unavailable",
                f"File not found: {filename}"
            )

            return

        existing = self.processes.get(filename)

        if existing and existing.poll() is None:

            self.status.set(
                f"ALREADY RUNNING | {filename}"
            )

            return

        try:

            process = subprocess.Popen(
                [sys.executable, str(path)],
                cwd=str(ROOT),
                creationflags=(
                    subprocess.CREATE_NEW_CONSOLE
                    if os.name == "nt"
                    else 0
                )
            )

            self.processes[filename] = process

            self.status.set(
                f"MODULE LAUNCHED | {filename}"
            )

        except OSError as error:

            messagebox.showerror(
                "Launch failed",
                str(error)
            )

    def open_data(self):

        directory = ROOT / "data"

        directory.mkdir(
            exist_ok=True
        )

        try:

            os.startfile(str(directory))

            self.status.set(
                "EXPORTED DATA | DIRECTORY OPENED"
            )

        except OSError as error:

            messagebox.showerror(
                "Unable to open data",
                str(error)
            )

    def run(self):

        self.root.mainloop()
