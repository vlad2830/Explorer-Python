import os
import shutil

class FileOperations:
    @staticmethod
    def copy_file(src, dst):
        """Копирование файла или папки"""
        try:
            if os.path.isdir(src):
                shutil.copytree(src, dst)
            else:
                shutil.copy2(src, dst)
            return True
        except Exception as e:
            raise Exception(f"Copy error: {str(e)}")
    
    @staticmethod
    def delete(path):
        """Удаление файла или папки"""
        try:
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
            return True
        except Exception as e:
            raise Exception(f"Delete error: {str(e)}")
    
    # Другие операции: rename, create_folder и т.д.