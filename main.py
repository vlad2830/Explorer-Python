import tkinter as tk
from gui import FileExplorerApp

if __name__ == "__main__":
    # Базовая инициализация окна
    root = tk.Tk()
    root.title("File Explorer")
    root.geometry("800x600")
    
    # Создание приложения
    app = FileExplorerApp(root)
    
    # Запуск главного цикла
    root.mainloop()