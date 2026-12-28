import tkinter as tk
from tkinter import ttk
from file_item import FileItem

class FileTree(ttk.Treeview):
    def __init__(self, master, nav_manager, **kwargs):
        super().__init__(master, **kwargs)
        self.nav_manager = nav_manager
        self.setup_tree()
        self.bind_events()
    
    def setup_tree(self):
        self.configure(columns=("size", "type", "modified"), show="headings")
        self.heading("#0", text="Name")
        self.heading("size", text="Size")
        self.heading("type", text="Type")
        self.heading("modified", text="Modified")
        
        self.column("#0", width=300)
        self.column("size", width=100)
        self.column("type", width=100)
        self.column("modified", width=150)
    
    def bind_events(self):
        self.bind("<Double-1>", self.on_double_click)
        self.bind("<Button-3>", self.on_right_click)
    
    def on_double_click(self, event):
        item = self.focus()
        if item:
            file_item = self.nav_manager.get_current_items()[item]
            if file_item.is_dir:
                self.nav_manager.navigate_to(file_item.path)
    
    def on_right_click(self, event):
        # Показать контекстное меню
        pass
    
    def update_items(self, items):
        self.delete(*self.get_children())
        for item in items.values():
            self.insert("", "end", text=item.name, values=(
                self.format_size(item.size),
                item.file_type,
                item.modified.strftime("%Y-%m-%d %H:%M")
            ), tags=("dir" if item.is_dir else "file"))
        
        self.tag_configure("dir", foreground="blue")
        self.tag_configure("file", foreground="black")
    
    @staticmethod
    def format_size(size):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"