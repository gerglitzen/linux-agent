#!/usr/bin/env python3
"""
Linux Agent - Desktop AI Assistant
A Linux application that allows an LLM Agent to interact with your desktop
by taking screenshots and reading clipboard content via a global hotkey.
"""

import os
import sys
import threading
import time
from pathlib import Path

import mss
import pyperclip
import pynput
import tkinter as tk
from PIL import Image, ImageTk
from pynput import keyboard
from tkinter import messagebox, scrolledtext, ttk


class LinuxAgent:
    def __init__(self):
        self.root = None
        self.chat_window = None
        self.screenshot_path = None
        self.clipboard_content = ""
        self.hotkey_listener = None

        # Default hotkey: Ctrl+Shift+A
        self.hotkey = {
            keyboard.Key.ctrl,
            keyboard.Key.shift,
            keyboard.KeyCode.from_char("a"),
        }
        self.pressed_keys = set()

    def setup_directories(self):
        """Create necessary directories for the application."""
        self.app_dir = Path.home() / ".linux-agent"
        self.screenshots_dir = self.app_dir / "screenshots"
        
        self.app_dir.mkdir(exist_ok=True)
        self.screenshots_dir.mkdir(exist_ok=True)

    def take_screenshot(self):
        """Take a screenshot and save it to the screenshots directory."""
        try:
            with mss.mss() as sct:
                # Take screenshot of all monitors
                screenshot = sct.grab(sct.monitors[0])
                
                # Save screenshot
                timestamp = int(time.time())
                filename = f"screenshot_{timestamp}.png"
                self.screenshot_path = self.screenshots_dir / filename
                
                # Convert to PIL Image and save
                img = Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")
                img.save(self.screenshot_path)
                
                return True
        except Exception as e:
            print(f"Error taking screenshot: {e}")
            return False
            
    def read_clipboard(self):
        """Read content from clipboard."""
        try:
            self.clipboard_content = pyperclip.paste()
            return True
        except Exception as e:
            print(f"Error reading clipboard: {e}")
            self.clipboard_content = ""
            return False
            
    def on_hotkey_press(self, key):
        """Handle key press events for hotkey detection."""
        try:
            self.pressed_keys.add(key)
            
            if self.hotkey.issubset(self.pressed_keys):
                # Hotkey combination detected
                self.trigger_agent()
                
        except AttributeError:
            # Special keys (ctrl, alt, etc.) might not have char
            pass
            
    def on_hotkey_release(self, key):
        """Handle key release events."""
        try:
            self.pressed_keys.discard(key)
        except KeyError:
            pass
            
    def trigger_agent(self):
        """Triggered when hotkey is pressed - capture screenshot, clipboard, and show chat."""
        print("Hotkey triggered! Capturing screenshot and clipboard...")
        
        # Capture screenshot and clipboard
        screenshot_ok = self.take_screenshot()
        clipboard_ok = self.read_clipboard()
        
        if screenshot_ok:
            print(f"Screenshot saved: {self.screenshot_path}")
        
        if clipboard_ok and self.clipboard_content:
            print(f"Clipboard content: {self.clipboard_content[:100]}...")
        
        # Show chat window
        self.show_chat_window()
        
    def show_chat_window(self):
        """Show the chat interface window."""
        if self.chat_window is not None:
            try:
                self.chat_window.lift()
                self.chat_window.focus_force()
                return
            except tk.TclError:
                pass
                
        self.create_chat_window()
        
    def create_chat_window(self):
        """Create the chat interface window."""
        self.chat_window = tk.Toplevel()
        self.chat_window.title("Linux Agent Chat")
        self.chat_window.geometry("800x600")
        
        # Make window stay on top
        self.chat_window.attributes('-topmost', True)
        
        # Main frame
        main_frame = ttk.Frame(self.chat_window, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.chat_window.columnconfigure(0, weight=1)
        self.chat_window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Screenshot preview (left side)
        screenshot_frame = ttk.LabelFrame(main_frame, text="Current Screenshot", padding="5")
        screenshot_frame.grid(row=0, column=0, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        self.screenshot_label = ttk.Label(screenshot_frame, text="No screenshot")
        self.screenshot_label.pack(expand=True, fill="both")
        
        # Load and display screenshot if available
        self.load_screenshot_preview()
        
        # Clipboard content (top right)
        clipboard_frame = ttk.LabelFrame(main_frame, text="Clipboard Content", padding="5")
        clipboard_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 5))
        clipboard_frame.columnconfigure(0, weight=1)
        clipboard_frame.rowconfigure(0, weight=1)
        
        self.clipboard_text = scrolledtext.ScrolledText(clipboard_frame, height=8, wrap=tk.WORD)
        self.clipboard_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.clipboard_text.insert('1.0', self.clipboard_content)
        self.clipboard_text.config(state='disabled')
        
        # Chat area (bottom right)
        chat_frame = ttk.LabelFrame(main_frame, text="Chat with Agent", padding="5")
        chat_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        chat_frame.columnconfigure(0, weight=1)
        chat_frame.rowconfigure(0, weight=1)
        chat_frame.rowconfigure(1, weight=0)
        
        # Chat display
        self.chat_display = scrolledtext.ScrolledText(chat_frame, wrap=tk.WORD, state='disabled')
        self.chat_display.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 5))
        
        # Input frame
        input_frame = ttk.Frame(chat_frame)
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))
        input_frame.columnconfigure(0, weight=1)
        
        self.chat_input = ttk.Entry(input_frame)
        self.chat_input.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        self.chat_input.bind('<Return>', self.send_message)
        
        send_button = ttk.Button(input_frame, text="Send", command=self.send_message)
        send_button.grid(row=0, column=1)
        
        # Focus on input
        self.chat_input.focus()
        
        # Handle window close
        self.chat_window.protocol("WM_DELETE_WINDOW", self.close_chat_window)
        
    def load_screenshot_preview(self):
        """Load and display screenshot preview."""
        if self.screenshot_path and self.screenshot_path.exists():
            try:
                # Load and resize image for preview
                img = Image.open(self.screenshot_path)
                img.thumbnail((300, 200), Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(img)
                self.screenshot_label.config(image=photo, text="")
                self.screenshot_label.image = photo  # Keep a reference
                
            except Exception as e:
                print(f"Error loading screenshot preview: {e}")
                self.screenshot_label.config(text=f"Screenshot: {self.screenshot_path.name}")
        
    def send_message(self, event=None):
        """Send a message in the chat."""
        message = self.chat_input.get().strip()
        if not message:
            return
            
        # Clear input
        self.chat_input.delete(0, tk.END)
        
        # Add message to chat display
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, f"You: {message}\n")
        
        # Placeholder for AI response
        self.chat_display.insert(tk.END, "Agent: I can see your screenshot and clipboard content. This is a placeholder response - integrate with your preferred LLM API here.\n\n")
        
        self.chat_display.config(state='disabled')
        self.chat_display.see(tk.END)
        
    def close_chat_window(self):
        """Close the chat window."""
        if self.chat_window:
            self.chat_window.destroy()
            self.chat_window = None
            
    def start_hotkey_listener(self):
        """Start listening for the global hotkey."""
        try:
            self.hotkey_listener = keyboard.Listener(
                on_press=self.on_hotkey_press,
                on_release=self.on_hotkey_release
            )
            self.hotkey_listener.start()
            print("Hotkey listener started. Press Ctrl+Shift+A to activate the agent.")
            
        except Exception as e:
            print(f"Error starting hotkey listener: {e}")
            
    def create_system_tray(self):
        """Create system tray icon (placeholder for future implementation)."""
        pass
        
    def run(self):
        """Run the application."""
        print("Starting Linux Agent...")
        
        # Setup directories
        self.setup_directories()
        
        # Create main window (hidden)
        self.root = tk.Tk()
        self.root.withdraw()  # Hide main window
        
        # Start hotkey listener in separate thread
        hotkey_thread = threading.Thread(target=self.start_hotkey_listener, daemon=True)
        hotkey_thread.start()
        
        # Show initial message
        messagebox.showinfo(
            "Linux Agent Started", 
            "Linux Agent is now running in the background.\n\n"
            "Press Ctrl+Shift+A to activate the agent.\n"
            "The agent will capture your screen and clipboard content."
        )
        
        try:
            # Run the GUI main loop
            self.root.mainloop()
            
        except KeyboardInterrupt:
            print("\nShutting down Linux Agent...")
            
        finally:
            if self.hotkey_listener:
                self.hotkey_listener.stop()


def main():
    """Main entry point."""
    try:
        agent = LinuxAgent()
        agent.run()
        
    except Exception as e:
        print(f"Error starting Linux Agent: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()