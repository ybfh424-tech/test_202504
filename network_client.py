"""网络访问功能封装模块。"""

from dataclasses import dataclass
from urllib.request import Request, urlopen


@dataclass
class FetchResult:
    """网页访问结果。"""

    final_url: str
    status_code: int
    content_type: str
    text: str


def fetch_page(url: str, timeout: int = 10) -> FetchResult:
    """访问指定 URL 并返回网页信息。"""
    request = Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/123.0.0.0 Safari/537.36"
            )
        },
    )

    with urlopen(request, timeout=timeout) as response:
        encoding = response.headers.get_content_charset() or "utf-8"
        text = response.read().decode(encoding, errors="replace")
        return FetchResult(
            final_url=response.geturl(),
            status_code=getattr(response, "status", 200),
            content_type=response.headers.get("Content-Type", ""),
            text=text,
        )
