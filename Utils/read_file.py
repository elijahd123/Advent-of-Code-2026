class TextFile:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def get_lines(self):
        with open(self.file_path, "r") as file:
            lines = file.readlines()

        lines = list(map(lambda x: x.strip(), lines))
        return lines