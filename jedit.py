#!/usr/bin/env python3
"""
jedit
A minimalist text editor for daily journal entries.
mostly based on the tkinter library
PJH 7-17-2025
another step toward the unix software philosophy: simple tools that each do one thing well

usage: python jedit.py
(it runs as a python process in Terminal, so the terminal window is still there, and MacOS identifies jedit as "python," which it is)
"""

import tkinter as tk
from tkinter import messagebox, filedialog, font
import os
from datetime import datetime
import json

class JournalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Journal")
        self.root.geometry("800x600")
        
        # Load settings
        self.settings_file = os.path.expanduser("~/.journal_settings.json")
        self.load_settings()
        
        # Current file tracking
        self.current_file = None
        self.text_modified = False
        
        # Create menu
        self.create_menu()
        
        # Create text widget
        self.create_text_widget()
        
        # Bind events
        self.text_widget.bind('<KeyPress>', self.on_text_change)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Create new journal entry on startup
        self.new_entry()
    
    def load_settings(self):
        """Load settings from JSON file"""
        default_settings = {
            "default_directory": os.path.expanduser("~/Documents/Journal"),
            "filename_pattern": "%b_%d_%y.txt"  # mmm_dd_yy.txt format
        }
        
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    self.settings = json.load(f)
            else:
                self.settings = default_settings
                self.save_settings()
        except Exception as e:
            print(f"Error loading settings: {e}")
            self.settings = default_settings
    
    def save_settings(self):
        """Save settings to JSON file"""
        try:
            with open(self.settings_file, 'w') as f:
                json.dump(self.settings, f, indent=2)
        except Exception as e:
            print(f"Could not save settings: {e}")
    
    def create_menu(self):
        """Create the application menu"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New Entry", command=self.new_entry, accelerator="Cmd+N")
        file_menu.add_command(label="Open...", command=self.open_file, accelerator="Cmd+O")
        file_menu.add_separator()
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Cmd+S")
        file_menu.add_command(label="Save As...", command=self.save_as_file, accelerator="Cmd+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Settings...", command=self.show_settings)
        file_menu.add_separator()
        file_menu.add_command(label="Quit", command=self.on_closing, accelerator="Cmd+Q")
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=lambda: self.text_widget.edit_undo())
        edit_menu.add_command(label="Redo", command=lambda: self.text_widget.edit_redo())
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=lambda: self.text_widget.event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy", command=lambda: self.text_widget.event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste", command=lambda: self.text_widget.event_generate("<<Paste>>"))
        edit_menu.add_separator()
        edit_menu.add_command(label="Select All", command=lambda: self.text_widget.tag_add("sel", "1.0", "end"))
        
        # Keyboard shortcuts
        self.root.bind_all("<Command-n>", lambda e: self.new_entry())
        self.root.bind_all("<Command-o>", lambda e: self.open_file())
        self.root.bind_all("<Command-s>", lambda e: self.save_file())
        self.root.bind_all("<Command-Shift-S>", lambda e: self.save_as_file())
        self.root.bind_all("<Command-q>", lambda e: self.on_closing())
    
    def create_text_widget(self):
        """Create the main text editing widget"""
        # Frame for text widget and scrollbar
        text_frame = tk.Frame(self.root)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Text widget
        self.text_widget = tk.Text(
            text_frame,
            wrap=tk.WORD,
            undo=True,
            font=font.Font(family="SF Pro Text", size=14),  # macOS system font
            bg="#ffffff",
            fg="#000000",
            insertbackground="#000000",
            selectbackground="#b3d7ff",
            relief=tk.FLAT,
            borderwidth=0,
            padx=10,
            pady=10
        )
        
        # Scrollbar
        scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.text_widget.yview)
        self.text_widget.configure(yscrollcommand=scrollbar.set)
        
        # Pack widgets
        self.text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def new_entry(self):
        """Create a new journal entry or open existing one for today"""
        if self.text_modified:
            if not self.ask_save_changes():
                return
        
        # Generate filename for today
        now = datetime.now()
        filename = now.strftime(self.settings["filename_pattern"])
        file_path = os.path.join(self.settings["default_directory"], filename)
        
        # Create directory if it doesn't exist
        os.makedirs(self.settings["default_directory"], exist_ok=True)
        
        # Check if file already exists
        if os.path.exists(file_path):
            # File exists - open it instead of creating new
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                
                self.text_widget.delete("1.0", tk.END)
                self.text_widget.insert("1.0", content)
                self.current_file = file_path
                self.text_modified = False
                
                # Position cursor at the end of existing content
                self.text_widget.mark_set(tk.INSERT, tk.END)
                self.text_widget.focus_set()
                
                # Update window title
                self.update_title()
                
                # print(f"Opened existing journal entry: {filename}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Could not open existing file: {e}")
                return
        else:
            # File doesn't exist - create new entry
            # Clear text widget
            self.text_widget.delete("1.0", tk.END)
            
            # Add date stamp
            date_stamp = now.strftime("%B %d %Y") + "\n\n"
            self.text_widget.insert("1.0", date_stamp)
            
            # Set current file path
            self.current_file = file_path
            
            # Save the file immediately with date stamp
            self.save_current_file()
            
            # Position cursor after date stamp
            self.text_widget.mark_set(tk.INSERT, "3.0")
            self.text_widget.focus_set()
            
            # Update window title
            self.update_title()
            
            print(f"Created new journal entry: {filename}")
        
        self.text_modified = False
    
    def open_file(self):
        """Open an existing file"""
        if self.text_modified:
            if not self.ask_save_changes():
                return
        
        filename = filedialog.askopenfilename(
            title="Open Journal Entry",
            initialdir=self.settings["default_directory"],
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    content = file.read()
                
                self.text_widget.delete("1.0", tk.END)
                self.text_widget.insert("1.0", content)
                self.current_file = filename
                self.text_modified = False
                self.update_title()
                
            except Exception as e:
                messagebox.showerror("Error", f"Could not open file: {e}")
    
    def save_file(self):
        """Save the current file"""
        if self.current_file:
            self.save_current_file()
        else:
            self.save_as_file()
    
    def save_as_file(self):
        """Save the file with a new name"""
        filename = filedialog.asksaveasfilename(
            title="Save Journal Entry",
            initialdir=self.settings["default_directory"],
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            self.current_file = filename
            self.save_current_file()
    
    def save_current_file(self):
        """Save content to the current file"""
        if self.current_file:
            try:
                content = self.text_widget.get("1.0", tk.END)
                # Remove the extra newline that tkinter adds
                if content.endswith('\n'):
                    content = content[:-1]
                
                with open(self.current_file, 'w', encoding='utf-8') as file:
                    file.write(content)
                
                self.text_modified = False
                self.update_title()
                
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {e}")
    
    def show_settings(self):
        """Show settings dialog"""
        print("show_settings called")  # Debug
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Settings")
        settings_window.geometry("500x300")  # Made taller
        settings_window.resizable(False, False)
        print("Settings window created")  # Debug
        
        # Directory setting
        tk.Label(settings_window, text="Default Directory:").pack(pady=(20, 5))
        dir_frame = tk.Frame(settings_window)
        dir_frame.pack(fill=tk.X, padx=20)
        
        dir_var = tk.StringVar(value=self.settings["default_directory"])
        dir_entry = tk.Entry(dir_frame, textvariable=dir_var)
        dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        def choose_directory():
            print("choose_directory called")  # Debug
            directory = filedialog.askdirectory(initialdir=dir_var.get())
            if directory:
                print(f"Selected directory: {directory}")  # Debug
                dir_var.set(directory)
        
        tk.Button(dir_frame, text="Browse...", command=choose_directory).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Filename pattern setting
        tk.Label(settings_window, text="Filename Pattern:").pack(pady=(20, 5))
        pattern_var = tk.StringVar(value=self.settings["filename_pattern"])
        pattern_entry = tk.Entry(settings_window, textvariable=pattern_var)
        pattern_entry.pack(fill=tk.X, padx=20)
        
        tk.Label(settings_window, text="Examples: %b_%d_%y.txt → Jul_18_25.txt", 
                fg="gray").pack(pady=(2, 30))  # More space before buttons
        
        # Buttons at bottom
        button_frame = tk.Frame(settings_window)
        button_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=20)  # Changed to BOTTOM
        
        def apply_settings():
            print("apply_settings called")  # Debug
            new_dir = dir_var.get()
            new_pattern = pattern_var.get()
            print(f"Saving settings - Dir: {new_dir}, Pattern: {new_pattern}")  # Debug
            
            self.settings["default_directory"] = new_dir
            self.settings["filename_pattern"] = new_pattern
            
            # Call the instance method to save to file
            try:
                self.save_settings()
                print("Settings saved successfully")  # Debug
            except Exception as e:
                print(f"Error saving settings: {e}")  # Debug
                messagebox.showerror("Error", f"Could not save settings: {e}")
            
            settings_window.destroy()
        
        def cancel_settings():
            print("cancel_settings called")  # Debug
            settings_window.destroy()
        
        # Create buttons with explicit sizing
        cancel_btn = tk.Button(button_frame, text="Cancel", command=cancel_settings)
        save_btn = tk.Button(button_frame, text="Save", command=apply_settings)
        
        # Pack buttons with some spacing
        save_btn.pack(side=tk.RIGHT)
        cancel_btn.pack(side=tk.RIGHT, padx=(0, 10))
        
        print("Buttons created and packed")  # Debug
        
        print("Settings dialog setup complete")  # Debug
    
    def on_text_change(self, event):
        """Handle text changes"""
        self.text_modified = True
        self.root.after_idle(self.update_title)
    
    def update_title(self):
        """Update window title"""
        if self.current_file:
            filename = os.path.basename(self.current_file)
            if self.text_modified:
                title = f"Journal - {filename} •"
            else:
                title = f"Journal - {filename}"
        else:
            title = "Journal - Untitled"
        
        self.root.title(title)
    
    def ask_save_changes(self):
        """Ask user if they want to save changes"""
        if self.text_modified:
            result = messagebox.askyesnocancel(
                "Save Changes", 
                "Do you want to save changes to your journal entry?"
            )
            if result is True:  # Yes
                self.save_file()
                return True
            elif result is False:  # No
                return True
            else:  # Cancel
                return False
        return True
    
    def on_closing(self):
        """Handle application closing"""
        if self.ask_save_changes():
            self.root.destroy()

def main():
    # Force the app to be the frontmost application
    import sys
    if sys.platform == "darwin":  # macOS
        try:
            import subprocess
            # Try to bring the app to front
            subprocess.run(['osascript', '-e', 'tell application "System Events" to set frontmost of first process whose name is "Python" to true'], 
                         capture_output=True, timeout=2)
        except:
            pass
    
    root = tk.Tk()
    
    # Force window to front and focus
    root.lift()
    root.attributes('-topmost', True)
    root.after_idle(lambda: root.attributes('-topmost', False))
    
    # Make it look more native on macOS
    try:
        # Try to set macOS appearance
        root.tk.call('tk', 'scaling', 2.0)  # Retina display support
    except:
        pass
    
    app = JournalApp(root)
    
    # Force focus after app is created
    root.after(100, lambda: root.focus_force())
    
    root.mainloop()

if __name__ == "__main__":
    main()