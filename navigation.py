import os
from file_item import FileItem

class NavigationManager:
    def __init__(self):
        self.current_path = os.path.expanduser("~")
        self.current_items = {}
        self.history = []
        self.history_position = -1
        self.observers = []
        
    def add_observer(self, observer):
        self.observers.append(observer)
        
    def notify_observers(self):
        for observer in self.observers:
            if hasattr(observer, 'update_items'):
                observer.update_items(self.current_items)
            if hasattr(observer, 'update_path'):
                observer.update_path(self.current_path)
                
    def navigate_to(self, path):
        if os.path.exists(path):
            self.current_path = path
            self.scan_directory()
            self.history = self.history[:self.history_position + 1]
            self.history.append(path)
            self.history_position = len(self.history) - 1
            self.notify_observers()
            
    def scan_directory(self):
        self.current_items.clear()
        try:
            for item in os.listdir(self.current_path):
                full_path = os.path.join(self.current_path, item)
                self.current_items[item] = FileItem(full_path)
        except PermissionError:
            pass  # Пропускаем папки, к которым нет доступа
            
    def get_current_items(self):
        return self.current_items
        
    def can_go_back(self):
        return self.history_position > 0
        
    def can_go_forward(self):
        return self.history_position < len(self.history) - 1
        
    def go_back(self):
        if self.can_go_back():
            self.history_position -= 1
            self.navigate_to(self.history[self.history_position])
            
    def go_forward(self):
        if self.can_go_forward():
            self.history_position += 1
            self.navigate_to(self.history[self.history_position])