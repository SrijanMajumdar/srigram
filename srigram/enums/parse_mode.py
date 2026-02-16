from enum import Enum

class ParseMode(str, Enum):
    MARKDOWN = "Markdown"
    HTML = "HTML"
    MARKDOWNV2 = "MarkdownV2"
