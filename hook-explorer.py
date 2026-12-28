from PyInstaller.utils.hooks import collect_data_files, collect_submodules

hiddenimports = [
    'tkinter',
    'tkinter.ttk',
    'tkinter.messagebox',
    'os',
    'sys',
    'datetime'
]

# Собираем все локальные модули
datas = collect_data_files('.')