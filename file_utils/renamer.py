import os


class FileRenamer:

    def __init__(self, folder_path):
        self.folder_path = folder_path

    def bulk_rename(self, prefix):

        files = os.listdir(self.folder_path)

        counter = 1

        for file in files:

            file_path = os.path.join(
                self.folder_path,
                file
            )

            if os.path.isfile(file_path):

                ext = file.split(".")[-1]

                new_name = f"{prefix}_{counter}.{ext}"

                os.rename(
                    file_path,
                    os.path.join(
                        self.folder_path,
                        new_name
                    )
                )

                counter += 1

        return "Files renamed successfully"