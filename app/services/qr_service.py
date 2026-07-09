import os
import qrcode


class QRService:

    @staticmethod
    def generate(filename: str, data: str):

        os.makedirs(
            "static/uploads/qrcodes",
            exist_ok=True,
        )

        path = f"static/uploads/qrcodes/{filename}.png"

        img = qrcode.make(data)

        img.save(path)

        return f"{filename}.png"