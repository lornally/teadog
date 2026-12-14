"""图标版权/来源检查.

拒绝: CC 许可证元数据、Iconfont 标记、未登记的第三方标记、外链图片.
IconPark (Apache-2.0) 的图标在 _允许IconPark 中登记; 见 THIRD_PARTY_NOTICES.md.
由 build.py 调用, 失败即停止生成.
"""

import os
import re
import sys

import yaml


_根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_仓库根 = os.path.dirname(_根)

# 已登记为 IconPark (Apache-2.0) 的图标; 新增/删除要同步 THIRD_PARTY_NOTICES.md
_允许IconPark = {"上升", "分叉", "ing", "no83", "no84"}

_禁用 = [
    ("CC 许可证元数据", re.compile(r"cc:license|creativecommons\.org/licenses", re.I)),
    ("SVG metadata", re.compile(r"<metadata\b", re.I)),
    ("Iconfont p-id", re.compile(r"\bp-id\s*=", re.I)),
    ("Iconfont 时间戳", re.compile(r'\bt\s*=\s*["\']\d{10,}', re.I)),
    ("外链图片/引用", re.compile(r"<image\b|xlink:href\s*=\s*[\"']https?:|href\s*=\s*[\"']https?:", re.I)),
]
_swindex = re.compile(r"\bdata-swindex\s*=", re.I)


def 检查文本(文本, 位置, 图标名=None):
    错误 = []
    名 = f"{位置}/{图标名}" if 图标名 else 位置
    for 标签, 模式 in _禁用:
        if 模式.search(文本):
            错误.append(f"{名}: {标签}")
    if _swindex.search(文本) and 图标名 not in _允许IconPark:
        错误.append(f"{名}: data-swindex (未登记的第三方图标)")
    return 错误


def 检查主题(主题表, 文件名):
    错误 = []
    for 图标名, svg in 主题表.items():
        错误 += 检查文本(svg, 文件名, 图标名)
    return 错误


def 检查文件(路径):
    try:
        文本 = open(路径, encoding="utf-8", errors="ignore").read()
    except OSError:
        return []
    return 检查文本(文本, os.path.relpath(路径, _根))


def 检查全部():
    错误 = []
    for 必需 in ("LICENSE", "THIRD_PARTY_NOTICES.md", "LICENSES/Apache-2.0.txt"):
        if not os.path.exists(os.path.join(_仓库根, 必需)):
            错误.append(f"缺少 {必需}")
    声明 = os.path.join(_仓库根, "THIRD_PARTY_NOTICES.md")
    if os.path.exists(声明) and _允许IconPark:
        文本 = open(声明, encoding="utf-8").read()
        if "IconPark" not in 文本 or "Apache" not in 文本:
            错误.append("THIRD_PARTY_NOTICES.md 缺少 IconPark / Apache-2.0 声明")

    for 文件名 in sorted(os.listdir(_根)):
        if 文件名.endswith(".yaml") and 文件名 != "key.yaml":
            路径 = os.path.join(_根, 文件名)
            主题表 = yaml.safe_load(open(路径, encoding="utf-8"))
            错误 += 检查主题(主题表, 文件名)

    日志目录 = os.path.join(_根, "样例代码和设计log")
    for 目录, _, 文件们 in os.walk(日志目录):
        for 文件名 in 文件们:
            if 文件名.endswith((".svg", ".html")):
                错误 += 检查文件(os.path.join(目录, 文件名))
    return 错误


def main():
    错误 = 检查全部()
    if 错误:
        print("图标版权检查失败:", file=sys.stderr)
        for 项 in 错误:
            print(f"  - {项}", file=sys.stderr)
        return 1
    print("图标版权检查通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
