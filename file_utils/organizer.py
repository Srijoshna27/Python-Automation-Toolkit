import os
import shutil


class FileOrganizer:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def organize_by_extension(self):

        if not os.path.exists(self.folder_path):
            return "Folder not found"

        for file in os.listdir(self.folder_path):

            file_path = os.path.join(self.folder_path, file)

            if os.path.isfile(file_path):

                ext = file.split(".")[-1]

                ext_folder = os.path.join(
                    self.folder_path,
                    ext
                )

                os.makedirs(
                    ext_folder,
                    exist_ok=True
                )

                shutil.move(
                    file_path,
                    os.path.join(ext_folder, file)
                )

        return "Files organized successfully"