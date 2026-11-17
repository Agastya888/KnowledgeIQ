import re

'''re.sub() performs pattern-based replacement.
r" {2,}" matches two or more consecutive spaces.
" " replaces them with one space.'''

def clean_text(text: str) -> str:
    """
    Clean extracted document text.
    """

    # Remove null characters
    text = text.replace("\x00", "")

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Replace tabs with spaces
    text = text.replace("\t", " ")

    # Remove excessive spaces within lines
    text = re.sub(r" {2,}", " ", text)

    # Remove spaces at the beginning and end of lines
    lines = [line.strip() for line in text.split("\n")]

    # Remove excessive empty lines while preserving paragraphs
    cleaned_lines = []

    for line in lines:
        if line:
            cleaned_lines.append(line)
        elif cleaned_lines and cleaned_lines[-1] != "":
            cleaned_lines.append("")

    return "\n".join(cleaned_lines).strip()