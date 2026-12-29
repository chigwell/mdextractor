import re


def extract_md_blocks(text: str) -> list:
    """
    Extracts fenced code blocks from markdown text.

    Args:
        text (str): The markdown text from which to extract code blocks.

    Returns:
        list: Code blocks with outer newlines removed. Spaces and tabs on
            code lines are preserved, including the first line's indentation.
    """
    pattern = r"```(?:(\w+)(?=[ \t\r\n]))?(.*?)```"
    blocks = []
    for language, block in re.findall(pattern, text, re.DOTALL):
        if language and "\n" not in block and "\r" not in block:
            # Only the first separator belongs to the inline language tag.
            blocks.append(block[1:])
        else:
            # Drop fence padding before newlines to preserve code indentation.
            blocks.append(block.strip(" \t").strip("\r\n"))
    return blocks
