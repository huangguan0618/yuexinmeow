from PIL import Image, ImageSequence

SRC = "pd-image.gif"
OUT = "src/gif_frames.h"
SIZE = 64
STEP = 2


def rgb565(r, g, b):
    return ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)


def main():
    image = Image.open(SRC)
    frames = []

    for index, frame in enumerate(ImageSequence.Iterator(image)):
        if index % STEP != 0:
            continue
        canvas = frame.convert("RGBA")
        canvas.thumbnail((SIZE, SIZE), Image.Resampling.LANCZOS)
        out = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 255))
        x = (SIZE - canvas.width) // 2
        y = (SIZE - canvas.height) // 2
        out.alpha_composite(canvas, (x, y))
        frames.append(out.convert("RGB"))

    with open(OUT, "w", encoding="ascii") as f:
        f.write("#ifndef GIF_FRAMES_H\n#define GIF_FRAMES_H\n\n")
        f.write("#define GIF_FRAME_COUNT %d\n" % len(frames))
        f.write("#define GIF_FRAME_W %d\n" % SIZE)
        f.write("#define GIF_FRAME_H %d\n\n" % SIZE)
        f.write("static const unsigned short gif_frames[GIF_FRAME_COUNT][GIF_FRAME_W * GIF_FRAME_H] = {\n")

        for frame in frames:
            pixels = list(frame.getdata())
            f.write("  {\n")
            for i, (r, g, b) in enumerate(pixels):
                if i % 12 == 0:
                    f.write("    ")
                f.write("0x%04X" % rgb565(r, g, b))
                if i != len(pixels) - 1:
                    f.write(", ")
                if i % 12 == 11:
                    f.write("\n")
            f.write("\n  },\n")

        f.write("};\n\n#endif\n")


if __name__ == "__main__":
    main()
