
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

    BG = "#080c12"
    PANEL = "#101720"
    CARD = "#141e29"
    BORDER = "#233141"

    ACCENT = "#00c2ff"
    TEXT = "#e5edf5"
    MUTED = "#899aab"

    GREEN = "#22c55e"
    RED = "#ef4444"
    AMBER = "#f59e0b"

    FONT = "Segoe UI"

    def __init__(self):

        self.root = tk.Tk()

        self.root.title(
            "VIGILANTE AI | Command Centre"
        )

        self.root.geometry("1180x760")
        self.root.minsize(850, 550)
        self.root.configure(bg=self.BG)

        self.processes = {}
        self.navigation_buttons = {}

        self.facts = FactEngine()

        self.logo_image = None
        self.icon_image = None

        self.selected_page = "Overview"

        self.status = tk.StringVar(
            value="SYSTEM INITIALIZED"
        )

        self.configure_styles()
        self.load_icon()
        self.build_interface()
        self.show_overview()

    def configure_styles(self):

        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Dark.Vertical.TScrollbar",
            background=self.BORDER,
            troughcolor=self.PANEL,
            bordercolor=self.PANEL,
            arrowcolor=self.MUTED,
            relief="flat",
            gripcount=0,
            width=9
        )

        style.map(
            "Dark.Vertical.TScrollbar",
            background=[
                ("active", self.ACCENT)
            ]
        )

        style.configure(
            "Treeview",
            background=self.PANEL,
            fieldbackground=self.PANEL,
            foreground=self.TEXT,
            rowheight=38,
            borderwidth=0,
            font=(self.FONT, 10)
        )

        style.configure(
            "Treeview.Heading",
            background=self.CARD,
            foreground=self.ACCENT,
            relief="flat",
            font=(self.FONT, 10, "bold")
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#15394d")
            ]
        )

    def load_icon(self):

        path = ROOT / "assets" / "logo.png"

        if not path.exists():
            return

        try:

            with Image.open(path) as source:

                image = source.convert("RGB")

                width, height = image.size

                icon = image.crop((
                    int(width * 0.25),
                    int(height * 0.17),
                    int(width * 0.75),
                    int(height * 0.60)
                ))

                icon.thumbnail(
                    (64, 64),
                    Image.Resampling.LANCZOS
                )

                self.icon_image = ImageTk.PhotoImage(
                    icon
                )

                self.root.iconphoto(
                    True,
                    self.icon_image
                )

        except (OSError, ValueError):
            pass

    def label(
        self,
        parent,
        text,
        size=11,
        color=None,
        bold=False,
        bg=None
    ):

        return tk.Label(
            parent,
            text=text,
            font=(
                self.FONT,
                size,
                "bold" if bold else "normal"
            ),
            fg=color or self.TEXT,
            bg=bg or self.BG
        )

    def button(
        self,
        parent,
        text,
        command,
        padx=14,
        pady=8
    ):

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=(self.FONT, 10),
            fg=self.TEXT,
            bg=self.PANEL,
            activeforeground=self.ACCENT,
            activebackground="#15394d",
            relief="flat",
            borderwidth=0,
            anchor="w",
            padx=padx,
            pady=pady,
            cursor="hand2"
        )

        button.bind(
            "<Enter>",
            lambda event: button.configure(
                bg="#15394d"
            )
        )

        def leave(event):

            selected = (
                self.navigation_buttons.get(
                    self.selected_page
                ) is button
            )

            button.configure(
                bg=(
                    "#15394d"
                    if selected
                    else self.PANEL
                )
            )

        button.bind("<Leave>", leave)

        return button

    def scroll_area(self, parent, background):

        frame = tk.Frame(
            parent,
            bg=background
        )

        frame.pack(
            fill="both",
            expand=True
        )

        canvas = tk.Canvas(
            frame,
            bg=background,
            highlightthickness=0,
            borderwidth=0
        )

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=canvas.yview,
            style="Dark.Vertical.TScrollbar"
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        inner = tk.Frame(
            canvas,
            bg=background
        )

        window = canvas.create_window(
            (0, 0),
            window=inner,
            anchor="nw"
        )

        inner.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                window,
                width=event.width
            )
        )

        def wheel(event):

            canvas.yview_scroll(
                -int(event.delta / 120),
                "units"
            )

        def enable_wheel(event):

            canvas.bind_all(
                "<MouseWheel>",
                wheel
            )

        def disable_wheel(event):

            canvas.unbind_all(
                "<MouseWheel>"
            )

        canvas.bind("<Enter>", enable_wheel)
        canvas.bind("<Leave>", disable_wheel)

        return canvas, inner

    def build_header(self):

        header = tk.Frame(
            self.root,
            bg=self.BG
        )

        header.pack(
            fill="x",
            padx=20,
            pady=10
        )

        path = ROOT / "assets" / "logo.png"

        logo_loaded = False

        if path.exists():

            try:

                with Image.open(path) as source:

                    image = source.convert("RGB")

                    width, height = image.size

                    image = image.crop((
                        int(width * 0.25),
                        int(height * 0.16),
                        int(width * 0.75),
                        int(height * 0.60)
                    ))

                    image.thumbnail(
                        (110, 80),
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
                    padx=(0, 15)
                )

                logo_loaded = True

            except (OSError, ValueError):
                pass

        if not logo_loaded:

            self.label(
                header,
                "V",
                36,
                self.ACCENT,
                True
            ).pack(
                side="left",
                padx=(0, 15)
            )

        title_area = tk.Frame(
            header,
            bg=self.BG
        )

        title_area.pack(
            side="left",
            fill="x",
            expand=True
        )

        self.label(
            title_area,
            "VIGILANTE AI",
            24,
            self.ACCENT,
            True
        ).pack(anchor="w")

        self.label(
            title_area,
            "Autonomous Simulation & Intelligence",
            10,
            self.MUTED
        ).pack(anchor="w")

        self.label(
            title_area,
            "SIMULATE. ADAPT. LEARN.",
            9,
            self.MUTED
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        system = tk.Frame(
            header,
            bg=self.BG
        )

        system.pack(side="right")

        self.label(
            system,
            "● LOCAL SYSTEM",
            10,
            self.GREEN,
            True
        ).pack(anchor="e")

        self.label(
            system,
            "VERSION 1.0",
            9,
            self.MUTED
        ).pack(
            anchor="e",
            pady=4
        )

        tk.Frame(
            self.root,
            bg=self.BORDER,
            height=1
        ).pack(
            fill="x",
            padx=20
        )

    def build_interface(self):

        self.build_header()

        footer = tk.Label(
            self.root,
            textvariable=self.status,
            font=(self.FONT, 9),
            fg=self.GREEN,
            bg=self.PANEL,
            anchor="w",
            padx=16,
            pady=6
        )

        footer.pack(
            side="bottom",
            fill="x"
        )

        body = tk.Frame(
            self.root,
            bg=self.BG
        )

        body.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

        sidebar = tk.Frame(
            body,
            bg=self.PANEL,
            width=205
        )

        sidebar.pack(
            side="left",
            fill="y",
            padx=(0, 12)
        )

        sidebar.pack_propagate(False)

        self.label(
            sidebar,
            "OPERATIONS",
            10,
            self.ACCENT,
            True,
            self.PANEL
        ).pack(
            anchor="w",
            padx=14,
            pady=14
        )

        _, navigation = self.scroll_area(
            sidebar,
            self.PANEL
        )

        modules = [
            ("Overview", self.show_overview),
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

            button = self.button(
                navigation,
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
            expand=True
        )

    def highlight_navigation(self, selected):

        self.selected_page = selected

        for name, button in self.navigation_buttons.items():

            button.configure(
                bg=(
                    "#15394d"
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

        self.root.unbind_all("<MouseWheel>")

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
            pady=(0, 12)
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
                "Refresh",
                refresh
            ).pack(side="right")

    def metric(self, parent, name, value, column):

        card = tk.Frame(
            parent,
            bg=self.CARD
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=3
        )

        parent.columnconfigure(
            column,
            weight=1,
            uniform="metrics"
        )

        self.label(
            card,
            name,
            9,
            self.MUTED,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=12,
            pady=(10, 3)
        )

        self.label(
            card,
            value,
            21,
            self.ACCENT,
            True,
            self.CARD
        ).pack(
            anchor="w",
            padx=12,
            pady=(0, 10)
        )

    def show_overview(self):

        self.clear_content()

        self.highlight_navigation("Overview")

        self.page_title(
            "System Overview",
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

        _, content = self.scroll_area(
            self.content,
            self.BG
        )

        metrics = tk.Frame(
            content,
            bg=self.BG
        )

        metrics.pack(
            fill="x",
            pady=(0, 15)
        )

        efficiency = learning.get(
            "path_efficiency_percentage"
        )

        metrics_data = [
            ("SIMULATIONS", f"{trials:,}"),
            ("AGENT INSTANCES", f"{instances:,}"),
            ("MISSION SUCCESS", f"{success_rate:.1f}%"),
            (
                "RL EFFICIENCY",
                f"{efficiency}%"
                if efficiency is not None
                else "N/A"
            )
        ]

        for column, (name, value) in enumerate(
            metrics_data
        ):

            self.metric(
                metrics,
                name,
                value,
                column
            )

        panel = tk.Frame(
            content,
            bg=self.PANEL
        )

        panel.pack(
            fill="x",
            padx=3,
            pady=5
        )

        self.label(
            panel,
            "Mission Reliability",
            14,
            self.ACCENT,
            True,
            self.PANEL
        ).pack(
            anchor="w",
            padx=15,
            pady=(12, 5)
        )

        self.label(
            panel,
            "Observed success across experimental scenarios",
            9,
            self.MUTED,
            bg=self.PANEL
        ).pack(
            anchor="w",
            padx=15,
            pady=(0, 10)
        )

        experiments = sorted(
            experiments,
            key=lambda item:
                item["mission_success_probability"],
            reverse=True
        )

        for item in experiments:

            row = tk.Frame(
                panel,
                bg=self.PANEL
            )

            row.pack(
                fill="x",
                padx=15,
                pady=6
            )

            rate = item[
                "mission_success_probability"
            ]

            self.label(
                row,
                item["scenario"],
                10,
                bg=self.PANEL
            ).pack(
                anchor="w",
                pady=(0, 3)
            )

            color = (
                self.ACCENT if rate >= 95
                else self.AMBER if rate >= 80
                else self.RED
            )

            self.label(
                row,
                f"{rate:.1f}%",
                10,
                color,
                True,
                self.PANEL
            ).pack(
                side="right",
                padx=(10, 0)
            )

            bar = tk.Canvas(
                row,
                height=13,
                bg=self.BORDER,
                highlightthickness=0
            )

            bar.pack(
                side="left",
                fill="x",
                expand=True
            )

            def redraw(
                event,
                canvas=bar,
                value=rate,
                fill=color
            ):

                canvas.delete("all")

                canvas.create_rectangle(
                    0, 0,
                    event.width * value / 100,
                    13,
                    fill=fill,
                    outline=""
                )

            bar.bind(
                "<Configure>",
                redraw
            )

        self.label(
            content,
            "Simulation results only. RL efficiency is measured "
            "on the fixed training map.",
            9,
            self.MUTED
        ).pack(
            anchor="w",
            padx=5,
            pady=12
        )

        self.status.set(
            "OVERVIEW  |  EXPERIMENTAL DATA LOADED"
        )

    def show_analytics(self):

        self.clear_content()

        self.highlight_navigation(
            "Predictive Analytics"
        )

        self.page_title(
            "Predictive Analytics",
            self.show_analytics
        )

        frame = tk.Frame(
            self.content,
            bg=self.PANEL
        )

        frame.pack(
            fill="both",
            expand=True
        )

        columns = (
            "scenario",
            "agents",
            "success",
            "ticks",
            "replans"
        )

        table = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=table.yview,
            style="Dark.Vertical.TScrollbar"
        )

        table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        table.pack(
            side="left",
            fill="both",
            expand=True
        )

        headings = [
            ("scenario", "Scenario", 170),
            ("agents", "Agents", 55),
            ("success", "Success", 70),
            ("ticks", "Avg. ticks", 80),
            ("replans", "Replans", 75)
        ]

        for column, title, width in headings:

            table.heading(
                column,
                text=title
            )

            table.column(
                column,
                width=width,
                minwidth=45,
                anchor=(
                    "w"
                    if column == "scenario"
                    else "center"
                )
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

        self.label(
            self.content,
            "Experimental outcomes are not real-world "
            "performance guarantees.",
            9,
            self.MUTED
        ).pack(
            anchor="w",
            pady=10
        )

        self.status.set(
            "ANALYTICS  |  COMPARATIVE EXPERIMENTS"
        )

    def show_report(self):

        self.clear_content()

        self.highlight_navigation(
            "Verified Report"
        )

        self.page_title(
            "Verified Intelligence Report",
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

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            style="Dark.Vertical.TScrollbar"
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        report = tk.Text(
            frame,
            bg=self.PANEL,
            fg=self.TEXT,
            font=(self.FONT, 11),
            relief="flat",
            borderwidth=0,
            padx=18,
            pady=18,
            wrap="word",
            spacing3=4,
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
            "REPORT  |  VERIFIED PYTHON ANALYTICS"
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
                f"ALREADY RUNNING  |  {filename}"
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
                f"MODULE LAUNCHED  |  {filename}"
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
                "EXPORTED DATA  |  DIRECTORY OPENED"
            )

        except OSError as error:

            messagebox.showerror(
                "Unable to open data",
                str(error)
            )

    def run(self):

        self.root.mainloop()
