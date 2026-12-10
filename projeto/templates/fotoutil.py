import base64


def foto_para_url(foto):
    if not foto:
        return None
    if foto.startswith(b"\x89PNG"):
        tipo = "png"
    elif foto.startswith(b"RIFF") and foto[8:12] == b"WEBP":
        tipo = "webp"
    else:
        tipo = "jpeg"
    return f"data:image/{tipo};base64," + base64.b64encode(foto).decode("ascii")