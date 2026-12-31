#!/usr/bin/env bash
# 一键发布到 GitHub Pages
# 用法：./publish.sh <你的GitHub用户名>
set -e
U="${1:?用法: ./publish.sh <github用户名>}"
R="security-portfolio"

git add -A
git -c user.name="$U" -c user.email="$U@users.noreply.github.com" commit -m "update portfolio" || true
git branch -M main
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$U/$R.git"
git push -u origin main

echo ""
echo "✓ 已推送。接下来开 Pages（30 秒）："
echo "  https://github.com/$U/$R/settings/pages"
echo "  Source: Deploy from a branch → main → / (root) → Save"
echo "  1-2 分钟后访问：https://$U.github.io/$R/"
