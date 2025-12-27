import tkinter as tk
import threading
import time
from pynput.mouse import Controller
from pynput.keyboard import Listener, Key

mouse = Controller()

class AutoScrollApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Scroll Tool")
        self.root.geometry("300x250")
        self.root.resizable(False, False)

        # State
        self.running = False
        self.scroll_speed = tk.IntVar(value=5)
        self.scroll_direction = tk.IntVar(value=1)  # 1 = down, -1 = up
        self.exit_program = False

        # UI
        self.build_ui()

        # Start scrolling thread
        threading.Thread(target=self.auto_scroll, daemon=True).start()

        # Keyboard listener
        threading.Thread(target=self.keyboard_listener, daemon=True).start()

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def build_ui(self):
        tk.Label(self.root, text="Auto Mouse Scroll", font=("Arial", 14, "bold")).pack(pady=10)

        self.toggle_btn = tk.Button(
            self.root, text="Start", width=12, command=self.toggle_scroll
        )
        self.toggle_btn.pack(pady=5)

        tk.Label(self.root, text="Scroll Speed").pack()
        tk.Scale(
            self.root,
            from_=1,
            to=20,
            orient="horizontal",
            variable=self.scroll_speed
        ).pack(fill="x", padx=20)

        tk.Label(self.root, text="Direction").pack(pady=(10, 0))
        tk.Radiobutton(self.root, text="Down", variable=self.scroll_direction, value=1).pack()
        tk.Radiobutton(self.root, text="Up", variable=self.scroll_direction, value=-1).pack()

        tk.Label(
            self.root,
            text="Hotkeys:\nSPACE → Start/Stop\nESC → Exit",
            fg="gray"
        ).pack(pady=10)

    def toggle_scroll(self):
        self.running = not self.running
        self.toggle_btn.config(text="Stop" if self.running else "Start")

    def auto_scroll(self):
        while not self.exit_program:
            if self.running:
                mouse.scroll(0, self.scroll_speed.get() * self.scroll_direction.get())
            time.sleep(0.1)

    def keyboard_listener(self):
        def on_press(key):
            if key == Key.space:
                self.root.after(0, self.toggle_scroll)

            elif key == Key.esc:
                self.root.after(0, self.close_app)
                return False

        with Listener(on_press=on_press) as listener:
            listener.join()

    def close_app(self):
        self.exit_program = True
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = AutoScrollApp(root)
    root.mainloop()
