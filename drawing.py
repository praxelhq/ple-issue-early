"""Render an optional, bounded crop from a raster drawing for the next model turn."""
import base64
import io

from PIL import Image


def render(raw, crop):
    try:
        image = Image.open(io.BytesIO(raw))
    except Image.DecompressionBombError as exc:
        raise ValueError("The source is too large to decode safely.") from exc
    with image as source:
        w, h = source.size
        if w*h > 38_000_000:
            raise ValueError("The source exceeds 38 million pixels. Split the sheet first.")
        if crop is not None:
            if (not isinstance(crop, list) or len(crop) != 4 or
                    not all(type(x) is int for x in crop)):
                raise ValueError("Use four integer coordinates on a 0 to 1000 scale.")
            l, t, r, b = crop
            if not (0 <= l < r <= 1000 and 0 <= t < b <= 1000):
                raise ValueError("The crop must have positive width and height and fit inside the sheet.")
            pixels = (l*w//1000, t*h//1000, (r*w+999)//1000, (b*h+999)//1000)
            source = source.crop(pixels)
        source.thumbnail((1600,1600), Image.Resampling.LANCZOS)
        rgba = source.convert("RGBA")
        page = Image.new("RGB", rgba.size, "white")
        page.paste(rgba, mask=rgba.getchannel("A"))
        buf = io.BytesIO()
        page.save(buf, format="JPEG", quality=88, optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii"), (w, h)
