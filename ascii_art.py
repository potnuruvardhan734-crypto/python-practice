from PIL import Image
import html

img = Image.open("images.jpeg").convert("RGB")
width = 200
height = int(img.height / img.width * width * 0.6)
img = img.resize((width, height), Image.Resampling.LANCZOS)


chars = "@@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "

pixels = img.load()
result = ""

for y in range(height):
    for x in range(width):
        r, g, b = pixels[x, y]

        brightness = int(0.299*r + 0.587*g + 0.114*b)

        index = brightness * (len(chars) - 1) // 255
        char = chars[index]

        result += (
            f'<span style="color:rgb({r},{g},{b})">'
            f'{html.escape(char)}</span>'
        )

    result += "\n"

page = f"""
<html>
<head>
<style>
body {{
    background: black;
    margin: 10px;
}}
pre {{
    font-family: Consolas, monospace;
    font-size: 5px;
    line-height: 5px;
    letter-spacing: 0;
    white-space: pre;
}}
</style>
</head>
<body>
<pre>{result}</pre>
</body>
</html>
"""

with open("colored_ascii.html", "w", encoding="utf-8") as f:
    f.write(page)

print("High-detail coloured ASCII photo created!")
