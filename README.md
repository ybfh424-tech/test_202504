# 网络信息获取示例

本项目演示如何：

1. 在 `network_client.py` 中封装网络访问。
2. 在 `main.py` 中调用该封装访问 `www.baidu.com`。
3. 输出页面的关键信息（状态码、内容类型、页面长度、内容预览）。

## 文件说明

- `network_client.py`：提供 `fetch_page(url, timeout)`，返回网页信息对象。
- `main.py`：主程序入口，调用 `fetch_page` 并打印结果。
- `python1.py`：历史示例文件（打印 hello）。

## 运行方式

```bash
python3 main.py
```

## 预期输出

请求成功时会显示：

- 访问地址
- 最终地址（重定向后）
- 状态码
- 内容类型
- 页面字符数
- 页面前 500 个字符

请求失败时会显示：

- 访问地址
- 失败原因（例如 403 或隧道连接错误）

## API 说明

### `fetch_page(url: str, timeout: int = 10) -> FetchResult`

- `url`：目标网址。
- `timeout`：请求超时时间（秒），默认 10。
- 返回 `FetchResult`，字段包括：
  - `final_url`：最终访问地址。
  - `status_code`：HTTP 状态码。
  - `content_type`：响应内容类型。
  - `text`：网页正文文本。

## 说明

在某些受限网络环境（代理或出口策略）下，访问 `www.baidu.com` 可能失败。程序会捕获异常并输出错误信息后退出。
