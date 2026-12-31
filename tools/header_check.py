#!/usr/bin/env python3
"""
header_check.py — 检查站点响应头的安全配置。

用途：只检查你「自己拥有」或「获得书面授权」的站点。
它不发攻击载荷，只发一个普通 GET 请求。

用法：
    python3 header_check.py https://your-site.com

输出：缺失的安全头、存在但不合规的头、以及简单建议。
"""

import sys
import urllib.request
import urllib.error
from urllib.parse import urlparse

UA = "Mozilla/5.0 (security-header-check; authorized-use-only)"

# 头名: (建议值说明, 判定函数)
CHECKS = {
    "strict-transport-security": ("HSTS，强制 HTTPS", lambda v: "max-age=" in v.lower()),
    "content-security-policy":   ("CSP，缓解 XSS", lambda v: len(v) > 10),
    "x-content-type-options":    ("应为 nosniff", lambda v: v.strip().lower() == "nosniff"),
    "x-frame-options":           ("防点击劫持，DENY 或 SAMEORIGIN", lambda v: v.strip().upper() in ("DENY", "SAMEORIGIN")),
    "referrer-policy":           ("控制 Referer 泄露", lambda v: len(v) > 3),
    "permissions-policy":        ("限制浏览器特性", lambda v: len(v) > 3),
}

LEAKY = ["server", "x-powered-by", "x-aspnet-version", "x-generator"]


def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, dict(r.headers)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1

    url = sys.argv[1]
    if not urlparse(url).scheme:
        url = "https://" + url

    print(f"目标: {url}\n")

    try:
        status, headers = fetch(url)
    except urllib.error.HTTPError as e:
        status, headers = e.code, dict(e.headers)
    except Exception as e:
        print(f"请求失败: {type(e).__name__}: {e}")
        return 2

    low = {k.lower(): v for k, v in headers.items()}
    print(f"HTTP {status}\n")

    print("== 安全头检查 ==")
    missing, weak = [], []
    for name, (desc, ok) in CHECKS.items():
        v = low.get(name)
        if v is None:
            print(f"  [缺失] {name:28s} {desc}")
            missing.append(name)
        elif ok(v):
            print(f"  [通过] {name:28s} {v[:70]}")
        else:
            print(f"  [不合规] {name:26s} {v[:70]}")
            weak.append(name)

    print("\n== 信息泄露 ==")
    leaked = []
    for name in LEAKY:
        if name in low:
            print(f"  [暴露] {name}: {low[name][:70]}")
            leaked.append(name)
    if not leaked:
        print("  未发现常见版本泄露头")

    score = len(CHECKS) - len(missing) - len(weak)
    print(f"\n== 评分 == {score}/{len(CHECKS)}")

    if missing or weak:
        print("\n== 建议 ==")
        if "strict-transport-security" in missing:
            print("  - 加 Strict-Transport-Security: max-age=31536000; includeSubDomains")
        if "content-security-policy" in missing:
            print("  - 从 Content-Security-Policy: default-src 'self' 起步，按需放开")
        if "x-content-type-options" in missing:
            print("  - 加 X-Content-Type-Options: nosniff")
        if "x-frame-options" in missing:
            print("  - 加 X-Frame-Options: DENY（或用 CSP frame-ancestors）")
        if leaked:
            print("  - 关闭 Server / X-Powered-By 等版本信息回显")
    return 0


if __name__ == "__main__":
    sys.exit(main())
