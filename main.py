"""One-line expired-session notice: funny, painful, lands on the last words."""

import os

# Punchline lands on the last two words: the work is gone, memory is all that's left.
# "No goodbye, no autosave" is the sting: the system didn't even try to keep it.
LINE = (
    "Your session has expired. Your unsaved work has left the chat, "
    "no goodbye, no autosave. Please log in again and retype your "
    "masterpiece from memory."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # The gate reads /output/entry.txt; cover it even if MAKEFUN_OUTPUT_DIR differs.
    if out_dir != "/output":
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
