# Characters used to create the portrait
ASCII_CHARS = "@%#*+=-:. "

def create_ascii_art(image_path, width=100):

    # Open the girl's photograph
    image = Image.open(image_path)

    # Convert to grayscale
    image = image.convert("L")

    # Resize image
    original_width, original_height = image.size

    height = int(
        (original_height / original_width) * width * 0.45
    )

    image = image.resize((width, height))

    # Convert pixels into characters
    pixels = image.getdata()

    characters = ""

    for pixel in pixels:
        index = pixel * (len(ASCII_CHARS) - 1) // 255
        characters += ASCII_CHARS[index]

    # Create rows
    lines = [
        characters[i:i + width]
        for i in range(0, len(characters), width)
    ]

    return "\n".join(lines)


# Clear terminal
    os.system("cls" if os.name == "nt" else "clear")

print("=" * 65)
print("          PYTHON GIRL ASCII ART GENERATOR")
print("=" * 65)

try:

    art = create_ascii_art("girl.jpg", width=100)

    print(art)

    print("\n" + "=" * 65)
    print("          GIRL PORTRAIT CREATED!")
    print("=" * 65)

except FileNotFoundError:

    print("ERROR: Please put girl.jpg in this folder.")

except Exception as error:

    print("Error:", error)