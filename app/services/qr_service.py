import os
import qrcode


class QRService:

    @staticmethod
    def generate(filename: str, data: str):

        folder = "static/uploads/qrcodes"

        os.makedirs(folder, exist_ok=True)

        filepath = os.path.join(folder, f"{filename}.png")

        img = qrcode.make(data)
        img.save(filepath)

        return f"{filename}.png"
