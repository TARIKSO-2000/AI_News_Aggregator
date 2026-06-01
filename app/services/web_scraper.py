import trafilatura


def extract_article_content(url: str) -> str | None:
    downloaded_page = trafilatura.fetch_url(url)

    if downloaded_page is None:
        return None

    return trafilatura.extract(
        downloaded_page,
        include_comments=False,
        include_tables=False,
    )