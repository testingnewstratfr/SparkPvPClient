from PIL import Image, ImageDraw, ImageFont

SIZE = 64
BG_COLOR = (0, 0, 0, 255)        # solid black background
TEXT_COLOR = (255, 0, 0, 255)    # red text

# Try to load a nicer font; fallback if unavailable
try:
    font = ImageFont.truetype("arial.ttf", 64)
except:
    font = ImageFont.load_default()

for i in range(1, 21):
    img = Image.new("RGBA", (SIZE, SIZE), BG_COLOR)
    draw = ImageDraw.Draw(img)

    text = str(i)

    # NEW: get text bounding box
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Center the text
    x = (SIZE - text_width) // 2
    y = (SIZE - text_height) // 2

    draw.text((x, y), text, fill=TEXT_COLOR, font=font)

    img.save(f"empty.png")
    img = Image.new("RGBA", (SIZE, SIZE), BG_COLOR)
    draw = ImageDraw.Draw(img)

    text = str("")

    # NEW: get text bounding box
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Center the text
    x = (SIZE - text_width) // 2
    y = (SIZE - text_height) // 2

    draw.text((x, y), text, fill=TEXT_COLOR, font=font)

    img.save(f"empty.png")
print("Generated h1.png through h20.png with black backgrounds.")
