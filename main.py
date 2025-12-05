import os
import shutil
import time

import cv2

# low -> high intensity
ASCII_CHARS = " .:-=+*#%@$&"


def map_intensity_to_char(intensity):
    step = 256 / len(ASCII_CHARS)
    index = int(intensity / step)

    if index >= len(ASCII_CHARS):
        index = len(ASCII_CHARS) - 1

    return ASCII_CHARS[index]


def frame_to_ascii(frame, width, height):
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    resized_frame = cv2.resize(gray_frame, (width, height - 2))

    ascii_image = ""
    for row in resized_frame:
        line = "".join([map_intensity_to_char(pixel) for pixel in row])
        ascii_image += line + "\n"

    return ascii_image


def get_terminal_size():
    columns, rows = shutil.get_terminal_size(fallback=(100, 50))
    return columns, rows


def main():
    cap = cv2.VideoCapture(0)
    v_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    v_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    if not cap.isOpened():
        print("Error: Could not open video stream or file.")
        return

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                print("Error: Can't receive frame (stream end?). Exiting...")
                break

            t_width, t_height = get_terminal_size()
            ascii_output = frame_to_ascii(frame, t_width, t_height)
            os.system("cls" if os.name == "nt" else "clear")
            print(ascii_output)
            print(f"Frame size: {t_width}x{t_height}, Video size: {v_width}x{v_height}")
            time.sleep(0.03)  # 30fps

    except KeyboardInterrupt:
        print("\nExiting application...")
    finally:
        cap.release()


if __name__ == "__main__":
    main()
