import tkinter as tk
from tkinter import ttk
import os

class PathBar(ttk.Frame):
    def __init__(self, master, nav_manager, **kwargs):
        super().__init__(master, **kwargs)
        self.nav_manager = nav_manager
        self.setup_ui()
        
    def setup_ui(self):
        self.path_var = tk.StringVar()
        self.path_entry = ttk.Entry(self, textvariable=self.path_var)
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.path_entry.bind('<Return>', self.on_path_enter)
        
        self.go_button = ttk.Button(self, text="Go", command=self.on_go_click)
        self.go_button.pack(side=tk.LEFT, padx=(5, 0))
        
    def update_path(self, path):
        self.path_var.set(path)
        
    def on_path_enter(self, event):
        self.navigate_to_path()
        
    def on_go_click(self):
        self.navigate_to_path()
        
    def navigate_to_path(self):
        path = self.path_var.get()
        if os.path.exists(path):
            self.nav_manager.navigate_to(path)