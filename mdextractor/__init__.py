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
        if language:
            # Only one separator belongs to a tag followed by inline code.
            header = block.lstrip(" \t")
            block = header if header.startswith(("\r", "\n")) else block[1:]
            # A closing fence has its own indentation only on a separate line.
            content = block.rstrip(" \t")
            if content.endswith(("\r", "\n")):
                block = content
        else:
            # Retain the existing handling of untagged inline fences.
            block = block.strip(" \t")
        blocks.append(block.strip("\r\n"))
    return blocks
