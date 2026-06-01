import html
import re


def clean_text(text: str | None) -> str | None:
    if text is None:
        return None

    text = html.unescape(text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()