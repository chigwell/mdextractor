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
    # Only consume horizontal padding next to the fences. A language tag
    # must not consume the newline and indentation of the first code line.
    pattern = r"```(?:\w+(?=\s))?(.*?)```"
    compiled_pattern = re.compile(pattern, re.DOTALL)
    matches = compiled_pattern.findall(text)
    return [block.strip(" \t").strip("\r\n") for block in matches]
