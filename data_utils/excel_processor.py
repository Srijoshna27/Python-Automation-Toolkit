import pandas as pd

class ExcelProcessor:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_excel(self):
        self.df = pd.read_excel(self.file_path)
        return self.df

    def get_summary(self):
        return self.df.describe()

    def save_excel(self, output_file):
        self.df.to_excel(
            output_file,
            index=False
        )
        return f"Saved to {output_file}"