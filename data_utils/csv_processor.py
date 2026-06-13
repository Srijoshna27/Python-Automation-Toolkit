import pandas as pd


class CSVProcessor:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_data(self):

        self.df = pd.read_csv(self.file_path)

        return self.df

    def clean_data(self):

        self.df.drop_duplicates(inplace=True)

        self.df.dropna(inplace=True)

        return self.df

    def save_data(self, output_file):

        self.df.to_csv(
            output_file,
            index=False
        )

        return f"Saved to {output_file}"