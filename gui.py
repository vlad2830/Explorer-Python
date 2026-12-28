import tkinter as tk
from tkinter import ttk
from file_tree import FileTree
from path_bar import PathBar
from navigation import NavigationManager
import sys

class FileExplorerApp:
    def __init__(self, root):
        self.root = root
        self.nav_manager = NavigationManager()
        
        # Настраиваем основное окно
        self.root.withdraw()  # Скрываем окно до полной инициализации
        self.setup_ui()
        self.root.deiconify()  # Показываем окно после инициализации
        
    def setup_ui(self):
        # Основная структура интерфейса
        self.create_menu()
        self.create_toolbar()
        self.create_main_panels()
        
        # Инициализация начальной директории
        self.nav_manager.navigate_to(self.nav_manager.current_path)
        
        # Настройка закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_exit)
        
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Exit", command=self.on_exit)
        
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Copy")
        edit_menu.add_command(label="Paste")
        edit_menu.add_command(label="Delete")
        
    def on_exit(self):
        self.root.destroy()  # Явно уничтожаем окно
        
    def create_toolbar(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(toolbar, text="Back", command=self.nav_manager.go_back).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Forward", command=self.nav_manager.go_forward).pack(side=tk.LEFT, padx=2)
        
    def create_main_panels(self):
        # Path bar
        self.path_bar = PathBar(self.root, self.nav_manager)
        self.path_bar.pack(fill=tk.X, padx=5, pady=(0, 5))
        
        # File tree
        self.file_tree = FileTree(self.root, self.nav_manager)
        self.file_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Регистрируем компоненты как наблюдатели
        self.nav_manager.add_observer(self.path_bar)
        self.nav_manager.add_observer(self.file_tree)