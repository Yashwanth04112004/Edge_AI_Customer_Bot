#!/usr/bin/env python
"""
🛍️ EDGE AI RETAIL BOT - COMPLETE LAUNCHER
3 Interface Options: Terminal, GUI (Tkinter), Web (Streamlit)
100% Local | Zero Cloud Costs | GGUF Quantized Models
"""

import os
import sys
import subprocess
import time
from pathlib import Path


class RetailBotLauncher:
    """Launcher for all three interface options"""

    def __init__(self):
        self.project_dir = Path(__file__).parent.absolute()
        self.models = self.check_available_models()
        self.default_model = self.select_best_model()

    def print_banner(self):
        """Print fancy banner"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                     🛍️  EDGE AI RETAIL BOT                    ║
║        3-in-1 Solution: Terminal | GUI | Web Interface       ║
║           100% Local | Zero Cloud Costs | GGUF Models        ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)

    def select_best_model(self):
        """Automatically select the best available model"""
        preferred_models = ["llama3.2:3b", "phi3:mini", "llama3.2:latest", "llama3.2:1b"]

        if not self.models:
            print("⚠️  No models found! Please run: ollama pull llama3.2:3b")
            return "llama3.2:3b"

        for model in preferred_models:
            if model in self.models:
                print(f"✅ Auto-selected model: {model}")
                return model

        print(f"✅ Using available model: {self.models[0]}")
        return self.models[0]

    def check_available_models(self):
        """Check which models are available"""
        try:
            result = subprocess.run(["ollama", "list"],
                                    capture_output=True, text=True)
            lines = result.stdout.strip().split('\n')[1:]
            models = []
            for line in lines:
                if line.strip():
                    model_name = line.split()[0]
                    models.append(model_name)
            return models
        except:
            return []

    def check_dependencies(self):
        """Check if required packages are installed"""
        required = ['streamlit', 'tkinter', 'requests']
        missing = []

        for package in required:
            try:
                __import__(package)
                print(f"✅ {package} installed")
            except ImportError:
                if package != 'tkinter':
                    missing.append(package)
                    print(f"❌ {package} missing")

        if missing:
            print(f"\n📦 Installing missing packages...")
            for package in missing:
                subprocess.run([sys.executable, "-m", "pip", "install", package])

    def show_menu(self):
        """Display interactive menu"""
        self.print_banner()

        # Show available models
        if self.models:
            print(f"\n📦 Available Models ({len(self.models)}):")
            for model in self.models[:3]:
                check = "✅" if model == self.default_model else " "
                print(f"   {check} {model}")
        else:
            print("\n⚠️  No models found!")

        print(f"\n🎯 Default Model: {self.default_model}")

        print("\n" + "=" * 60)
        print("🎯 SELECT INTERFACE:")
        print("=" * 60)
        print("1. 💻 Terminal Interface")
        print("2. 🖼️  GUI Interface (Tkinter)")
        print("3. 🌐 Web Interface (Streamlit)")
        print("4. ⚙️  Settings")
        print("5. 🚪 Exit")
        print("=" * 60)

    def run_terminal(self):
        """Run terminal interface"""
        print(f"\n🚀 Starting Terminal Interface...")
        time.sleep(1)

        from edge_retail_bot import EdgeRetailBot
        bot = EdgeRetailBot(model_name=self.default_model)
        bot.run_terminal_interface()

    def run_gui(self):
        """Run GUI interface"""
        print(f"\n🚀 Starting GUI Interface...")
        time.sleep(1)

        try:
            import tkinter as tk
            from tkinter import scrolledtext
        except ImportError:
            print("❌ Tkinter not available. Using terminal instead.")
            self.run_terminal()
            return

        from edge_retail_bot import EdgeRetailBot
        bot = EdgeRetailBot(model_name=self.default_model)

        # Create main window
        root = tk.Tk()
        root.title("🛍️ Retail Assistant Bot")
        root.geometry("600x500")
        root.configure(bg="#f0f0f0")

        # Header
        header_frame = tk.Frame(root, bg="#2c3e50", height=60)
        header_frame.pack(fill=tk.X)

        title_label = tk.Label(
            header_frame,
            text="🛍️ RETAIL ASSISTANT BOT",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 14, "bold")
        )
        title_label.pack(pady=10)

        # Chat display
        chat_frame = tk.Frame(root, bg="#f0f0f0")
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            font=("Arial", 11),
            bg="white",
            height=20
        )
        chat_display.pack(fill=tk.BOTH, expand=True)

        # Configure tags
        chat_display.tag_config("user", foreground="#3498db", font=("Arial", 11, "bold"))
        chat_display.tag_config("bot", foreground="#27ae60", font=("Arial", 11))
        chat_display.tag_config("system", foreground="#95a5a6", font=("Arial", 9, "italic"))

        # Input area
        input_frame = tk.Frame(root, bg="#f0f0f0")
        input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        input_field = tk.Entry(
            input_frame,
            font=("Arial", 12),
            bg="white"
        )
        input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

        def send_message():
            user_msg = input_field.get().strip()
            if not user_msg:
                return

            input_field.delete(0, tk.END)

            # Display user message
            chat_display.insert(tk.END, f"\n👤 You: {user_msg}\n", "user")
            chat_display.see(tk.END)
            root.update()

            # Get response
            response = bot.process_query(user_msg)

            # Display response
            chat_display.insert(tk.END, f"🤖 Bot: {response['answer']}\n", "bot")
            chat_display.insert(tk.END, f"   [{response['method']}]\n\n", "system")
            chat_display.see(tk.END)

        send_button = tk.Button(
            input_frame,
            text="Send",
            command=send_message,
            bg="#27ae60",
            fg="white",
            padx=15
        )
        send_button.pack(side=tk.RIGHT)

        input_field.bind("<Return>", lambda e: send_message())

        # Welcome message
        chat_display.insert(tk.END, "🤖 Bot: Hello! I'm your retail assistant. How can I help you today?\n", "bot")
        chat_display.insert(tk.END, "   Ask me about returns, store hours, exchanges, and more!\n\n", "system")

        root.mainloop()

    def run_streamlit(self):
        """Run Streamlit web interface"""
        print(f"\n🚀 Starting Streamlit Web Interface...")
        print("📱 Opening browser at http://localhost:8501")
        print("⏳ Please wait...")
        time.sleep(2)

        streamlit_app = self.project_dir / "streamlit_app.py"

        if not streamlit_app.exists():
            print("❌ streamlit_app.py not found!")
            return

        subprocess.run([sys.executable, "-m", "streamlit", "run", str(streamlit_app)])

    def manage_settings(self):
        """Simple settings management"""
        while True:
            print("\n" + "=" * 60)
            print("⚙️  SETTINGS")
            print("=" * 60)

            models = self.check_available_models()
            if models:
                print(f"\nInstalled Models:")
                for i, model in enumerate(models, 1):
                    print(f"   {i}. {model}")
                print(f"\nCurrent Default: {self.default_model}")

            print("\nOptions:")
            print("1. Change default model")
            print("2. Download new model")
            print("3. Back to main menu")

            choice = input("\nEnter choice: ").strip()

            if choice == "1" and models:
                try:
                    idx = int(input("Enter model number: ")) - 1
                    if 0 <= idx < len(models):
                        self.default_model = models[idx]
                        print(f"✅ Default set to: {self.default_model}")
                except:
                    print("Invalid selection")
            elif choice == "2":
                print("\nRecommended: llama3.2:3b, phi3:mini, llama3.2:1b")
                model = input("Enter model name: ").strip()
                if model:
                    print(f"Downloading {model}...")
                    subprocess.run(["ollama", "pull", model])
                    self.models = self.check_available_models()
            elif choice == "3":
                break

    def run(self):
        """Main launcher loop"""
        self.check_dependencies()

        while True:
            self.show_menu()
            choice = input("\n👉 Enter your choice (1-5): ").strip()

            if choice == "1":
                self.run_terminal()
            elif choice == "2":
                self.run_gui()
            elif choice == "3":
                self.run_streamlit()
            elif choice == "4":
                self.manage_settings()
            elif choice == "5":
                print("\n👋 Thank you for using Edge AI Retail Bot!")
                break
            else:
                print("\n❌ Invalid choice.")

            if choice in ["1", "2", "3"]:
                input("\nPress Enter to continue...")


if __name__ == "__main__":
    launcher = RetailBotLauncher()
    launcher.run()