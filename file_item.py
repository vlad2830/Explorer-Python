import os
import datetime

class FileItem:
    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)
        self.is_dir = os.path.isdir(path)
        self.size = self._get_size()
        self.modified = self._get_modified_time()
        self.file_type = self._get_file_type()
    
    def _get_size(self):
        if self.is_dir:
            return self._get_folder_size(self.path)
        return os.path.getsize(self.path)
    
    def _get_folder_size(self, folder_path):
        total_size = 0
        for dirpath, _, filenames in os.walk(folder_path):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                total_size += os.path.getsize(fp)
        return total_size
    
    def _get_modified_time(self):
        mtime = os.path.getmtime(self.path)
        return datetime.datetime.fromtimestamp(mtime)
    
    def _get_file_type(self):
        if self.is_dir:
            return "Folder"
        _, ext = os.path.splitext(self.name)
        return ext[1:].upper() + " File" if ext else "File"