import os
import sys
import json
import subprocess
import tkinter as tk

from pathlib import Path
from tkinter import ttk, messagebox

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

    def __init__(self):

        self.root = tk.Tk()

        self.root.title(
            "VIGILANTE AI | Command Centre"
        )

        self.root.geometry("1100x720")
        self.root.minsize(900, 600)

        self.root.configure(bg=self.BG)

        self.processes = {}
        self.facts = FactEngine()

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
            rowheight=32,
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background=self.BORDER,
            foreground=self.ACCENT,
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#16405a")
            ]
        )

    def label(
        self, parent, text,
        size=12, color=None,
        bold=False, bg=None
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
            pady=12,
            cursor="hand2"
        )

    def build_interface(self):

        header = tk.Frame(
            self.root,
            bg=self.BG
        )

        header.pack(
            fill="x",
            padx=22,
            pady=15
        )

        self.label(
            header,
            "VIGILANTE AI",
            26,
            self.ACCENT,
            True
        ).pack(anchor="w")

        self.label(
            header,
            "AUTONOMOUS SIMULATION & INTELLIGENCE",
            11,
            self.MUTED
        ).pack(anchor="w")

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
            width=215
        )

        sidebar.pack(
            side="left",
            fill="y",
            padx=(15, 8),
            pady=5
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
            pady=15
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

        for name, action in modules:

            self.button(
                sidebar,
                name,
                action
            ).pack(
                fill="x",
                padx=5,
                pady=1
            )

        self.content = tk.Frame(
            body,
            bg=self.BG
        )

        self.content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=5
        )

        self.status = tk.StringVar(
            value="COMMAND CENTRE READY"
        )

        tk.Label(
            self.root,
            textvariable=self.status,
            bg=self.PANEL,
            fg=self.GREEN,
            font=("Consolas", 10),
            anchor="w",
            padx=15,
            pady=8
        ).pack(fill="x", side="bottom")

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

    def metric(
        self, parent, name, value
    ):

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
            21,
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

        self.label(
            self.content,
            "SYSTEM OVERVIEW",
            18,
            self.ACCENT,
            True
        ).pack(
            anchor="w",
            pady=(0, 15)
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
            pady=(25, 10)
        )

        experiments = sorted(
            experiments,
            key=lambda item:
                item["mission_success_probability"],
            reverse=True
        )

        for item in experiments:

            row = tk.Frame(
                self.content,
                bg=self.BG
            )

            row.pack(
                fill="x",
                pady=5
            )

            name = item["scenario"]

            rate = item[
                "mission_success_probability"
            ]

            self.label(
                row, name, 10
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
                else "#d97706" if rate >= 80
                else "#ef4444"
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

            bar.bind("<Configure>", redraw)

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

        self.label(
            self.content,
            "PREDICTIVE ANALYTICS",
            18,
            self.ACCENT,
            True
        ).pack(
            anchor="w",
            pady=(0, 15)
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

        try:

            for item in self.load_experiments():

                table.insert(
                    "",
                    "end",
                    values=(
                        item["scenario"],
                        item["agent_count"],
                        f"{item['mission_success_probability']}%",
                        item["average_ticks_all_trials"],
                        item["average_replans"]
                    )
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

        self.status.set(
            "ANALYTICS | COMPARATIVE EXPERIMENTS"
        )

    def show_report(self):

        self.clear_content()

        self.label(
            self.content,
            "VERIFIED INTELLIGENCE REPORT",
            18,
            self.ACCENT,
            True
        ).pack(
            anchor="w",
            pady=(0, 15)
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

        except OSError as error:

            messagebox.showerror(
                "Unable to open data",
                str(error)
            )

    def run(self):

        self.root.mainloop()