"""主程序：通过网络访问功能获取并显示网页信息。"""

from urllib.error import URLError, HTTPError

from network_client import fetch_page


def main() -> None:
    url = "https://www.baidu.com"

    try:
        result = fetch_page(url)
    except (URLError, HTTPError) as err:
        print(f"访问地址: {url}")
        print(f"页面获取失败: {err}")
        return

    print(f"访问地址: {url}")
    print(f"最终地址: {result.final_url}")
    print(f"状态码: {result.status_code}")
    print(f"内容类型: {result.content_type}")
    print(f"页面字符数: {len(result.text)}")
    print("页面前 500 个字符如下：")
    print(result.text[:500])


if __name__ == "__main__":
    main()
