#Receive files from user
import os
class IngestionAgent:

    def save_file(self, file):

        path = f"data/uploads/{file.name}"

        with open(path, "wb") as f:
            f.write(file.getbuffer())

        return path