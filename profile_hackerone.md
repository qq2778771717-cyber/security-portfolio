# HackerOne / Bugcrowd Profile 草稿（初级版，如实填写）

> 原则：只写你**真做过**的。H1 审核会看历史提交，吹牛会被封号。
> 方括号 **[ ]** 里的内容你自己替换，其余可整段复制。

---

## 1. Name / Handle

- Name: **[你的名字或昵称，建议用拼音或英文名]**
- Username: **[如 yuhp-sec / sec-lab-01]**
- Location: China
- Website: `https://qq2778771717-cyber.github.io/security-portfolio/`

---

## 2. Bio（160 字符内，H1 有字数限制）

**版本 A（最稳，无任何夸大）**

```
Security enthusiast focused on web application testing and Android.
Learning in public: CTF writeups, PortSwigger labs, HTB machines.
Currently hunting on VDP programs. All testing within program scope.
```

**版本 B（有靶场战绩后升级）**

```
Web & Android security researcher. 50+ PortSwigger labs, 15 HTB machines,
3 CTF top-100 finishes. Interested in access control, SSRF, and mobile API flaws.
Disclosed [N] valid reports on VDP programs.
```

**版本 C（偏 Android/ADB 方向，你的兴趣点）**

```
Interested in Android security: adb-based testing, traffic interception,
APK analysis with jadx. Also doing web app testing (OWASP Top 10, Burp).
Learning through authorized labs and VDP programs only.
```

---

## 3. Skills / Tags（勾选真实会的）

**Web**
- [x] Burp Suite
- [x] OWASP Top 10
- [ ] SQL injection (manual)
- [ ] XSS (manual)
- [ ] IDOR / Broken Access Control
- [ ] SSRF
- [ ] File upload bypass

**Android**
- [x] adb / logcat
- [x] APK 反编译（jadx）
- [ ] 抓包与证书绕过（mitmproxy / frida）
- [ ] 静态分析

**Infra**
- [x] Linux 基础
- [x] Nmap
- [ ] 内网渗透
- [ ] 云安全

**Code**
- [x] Python（脚本/爬虫级别）
- [ ] Go / Java

> 只勾你真独立做过的。面试或复核时会问细节。

---

## 4. 首封给 program 的留言（Report 里用，不要群发）

```
Hi team,

I'm a security researcher doing authorized testing on your VDP scope.
I found [一句话描述问题] on [endpoint/asset].

Impact: [谁能利用、能拿到什么]
Steps to reproduce: [3-5 步，截图附上]
Suggested fix: [一条具体建议]

I have not accessed, modified, or stored any real user data beyond what was
needed to confirm the issue, and I did not test outside the program scope.

Happy to provide more details if needed.
```

---

## 5. 常见被拒原因（提前避开）

1. 测试了 scope 外的资产 → 直接封号
2. 只交了扫描器输出（无手工验证）→ 判 informational
3. 撞了别人的重复报告 → 无奖金（新项目前 24 小时抢首杀更值）
4. 用自动化工具高频扫 → 被 WAF 封 IP，还可能被投诉
5. 报告里没写影响 → 审核不给分

---

## 6. 前三个月目标（写给自己看的）

- [ ] 注册 H1 + Bugcrowd，完成实名（W-8BEN）
- [ ] 挑 3 个有 VDP 的项目，读完 scope 再动手
- [ ] 交 10 条报告（哪怕都是 informational，也要拿到"有效"评级）
- [ ] 拿到第一个 valid → 再升级 Bio 版本 B
