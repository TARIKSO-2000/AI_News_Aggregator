from datetime import datetime

import resend

from app.config import settings
from app.models.article import Article

IMPORTANCE_LABEL = {
    range(9, 11): "Breaking",
    range(7, 9): "Important",
    range(4, 7): "Noteworthy",
    range(0, 4): "Minor",
}


def get_importance_label(score: int) -> str:
    for r, label in IMPORTANCE_LABEL.items():
        if score in r:
            return label
    return "Minor"


def build_html(articles: list[Article]) -> str:
    date_str = datetime.now().strftime("%B %d, %Y")
    rows = ""

    for i, article in enumerate(articles, start=1):
        label = get_importance_label(article.score)
        rows += f"""
        <div style="margin-bottom:32px; border-left:4px solid #4f46e5; padding-left:16px;">
            <p style="margin:0; color:#6b7280; font-size:13px;">#{i} &bull; {label} &bull; {article.score}/10</p>
            <h2 style="margin:4px 0; font-size:18px;">{article.title}</h2>
            <p style="margin:8px 0; color:#374151;">{article.summary or ""}</p>
            <a href="{article.url}" style="color:#4f46e5; font-size:14px;">Read more →</a>
        </div>
        """

    return f"""
    <div style="font-family:sans-serif; max-width:640px; margin:auto; padding:24px; color:#111;">
        <h1 style="font-size:24px; margin-bottom:4px;">Your Weekly AI Digest</h1>
        <p style="color:#6b7280; margin-top:0;">{date_str}</p>
        <hr style="border:none; border-top:1px solid #e5e7eb; margin:24px 0;">
        {rows}
        <p style="color:#9ca3af; font-size:12px; margin-top:32px;">
            Powered by AI News Aggregator
        </p>
    </div>
    """


def send_digest(articles: list[Article]) -> None:
    resend.api_key = settings.resend_api_key

    html = build_html(articles)
    date_str = datetime.now().strftime("%B %d, %Y")

    resend.Emails.send({
        "from": "AI Digest <onboarding@resend.dev>",
        "to": settings.digest_email_to,
        "subject": f"Your Weekly AI Digest — {date_str}",
        "html": html,
    })

    print(f"Digest sent to {settings.digest_email_to}")
