import customtkinter as ctk
import subprocess
import threading
import os
import sys

# Configuration
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class AntigravityApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("ANTIGRAVITY BOT CONTROL")
        self.geometry("600x500")
        self.resizable(False, False)

        # Title
        self.label_title = ctk.CTkLabel(
            self, text="ANTIGRAVITY TRADING", font=("Roboto", 24, "bold")
        )
        self.label_title.pack(pady=20)

        # Status
        self.label_status = ctk.CTkLabel(self, text="System: READY", text_color="green")
        self.label_status.pack(pady=5)

        # Buttons Frame
        self.frame_controls = ctk.CTkFrame(self)
        self.frame_controls.pack(pady=20, padx=20, fill="both", expand=True)

        # BUTTON: START
        self.btn_start = ctk.CTkButton(
            self.frame_controls,
            text="🚀 START BOT",
            command=self.start_bot,
            height=50,
            font=("Roboto", 16),
        )
        self.btn_start.pack(pady=10, padx=20, fill="x")

        # BUTTON: CALIBRATE
        self.btn_calibrate = ctk.CTkButton(
            self.frame_controls,
            text="🎯 CALIBRATE UI",
            command=self.calibrate_ui,
            height=40,
            fg_color="#E59400",
            hover_color="#B37400",
        )
        self.btn_calibrate.pack(pady=10, padx=20, fill="x")

        # BUTTON: INSTALL/UPDATE
        self.btn_install = ctk.CTkButton(
            self.frame_controls,
            text="🛠️ INSTALL/UPDATE",
            command=self.install_update,
            height=40,
            fg_color="#555555",
            hover_color="#333333",
        )
        self.btn_install.pack(pady=10, padx=20, fill="x")

        # BUTTON: OPEN KNOWLEDGE
        self.btn_knowledge = ctk.CTkButton(
            self.frame_controls,
            text="📚 KNOWLEDGE BASE",
            command=self.open_knowledge,
            height=40,
            fg_color="#0066CC",
            hover_color="#004C99",
        )
        self.btn_knowledge.pack(pady=10, padx=20, fill="x")

        # BUTTON: DIGEST KNOWLEDGE
        self.btn_digest = ctk.CTkButton(
            self.frame_controls,
            text="🧠 DIGEST BOOKS (Run Once)",
            command=self.digest_books,
            height=40,
            fg_color="#990099",
            hover_color="#660066",
        )
        self.btn_digest.pack(pady=10, padx=20, fill="x")

        # Console Output (Simplified)
        self.textbox = ctk.CTkTextbox(self, height=100)
        self.textbox.pack(pady=10, padx=20, fill="x")
        self.textbox.insert("0.0", "Console ready...\n")

    def log(self, message):
        self.textbox.insert("end", message + "\n")
        self.textbox.see("end")

    def run_command(self, command):
        try:
            # Run in separate thread to not freeze GUI
            def task():
                self.label_status.configure(
                    text="System: RUNNING...", text_color="yellow"
                )
                self.log(f"Executing: {command}")
                # For Windows batch files, we use shell=True
                process = subprocess.Popen(
                    command,
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                )

                # Real-time output handling could be added here, but for simplicity we wait
                stdout, stderr = process.communicate()

                if stdout:
                    self.log(stdout)
                if stderr:
                    self.log(f"ERROR: {stderr}")

                self.label_status.configure(text="System: READY", text_color="green")
                self.log("Done.")

            threading.Thread(target=task, daemon=True).start()
        except Exception as e:
            self.log(f"Error: {e}")

    def start_bot(self):
        # We assume start.bat keeps running, so we just launch it in a new window
        self.log("Launching Start Script in new window...")
        os.system("start start.bat")

    def calibrate_ui(self):
        self.log("Launching Calibration...")
        os.system("start calibrate.bat")

    def install_update(self):
        self.run_command("install.bat")

    def open_knowledge(self):
        path = os.path.abspath("knowledge")
        self.log(f"Opening {path}...")
        os.startfile(path)

    def digest_books(self):
        self.log("Starting Knowledge Digestion... Check console for details.")
        # Open in new window so they can see progress
        os.system("start cmd /k python src/knowledge_digest.py")


if __name__ == "__main__":
    app = AntigravityApp()
    app.mainloop()
