"""把 iOS 主题的 SVG 导出成 Swift 包的 asset catalog.

由 build.py 调用. 输出: swift/Sources/Cat/Resources/Assets.xcassets/
每个图标一个 <图标名>.imageset (SVG + Contents.json), Xcode 编译成矢量资源.
"""

import json
import os
import shutil


_根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_输出 = os.path.join(_根, "swift", "Sources", "Cat", "Resources", "Assets.xcassets")


def 写资源(图标表):
    if os.path.isdir(_输出):
        shutil.rmtree(_输出)
    os.makedirs(_输出)
    _写json(os.path.join(_输出, "Contents.json"), {
        "info": {"author": "xcode", "version": 1},
    })
    for 名, svg in 图标表.items():
        if "/" in 名 or 名 in (".", ".."):
            raise ValueError(f"图标名不能做目录名: {名!r}")
        目录 = os.path.join(_输出, f"{名}.imageset")
        os.makedirs(目录)
        with open(os.path.join(目录, f"{名}.svg"), "w", encoding="utf-8") as f:
            f.write(svg)
        _写json(os.path.join(目录, "Contents.json"), {
            "images": [{"filename": f"{名}.svg", "idiom": "universal"}],
            "info": {"author": "xcode", "version": 1},
            "properties": {"preserves-vector-representation": True},
        })
    print("wrote swift/Sources/Cat/Resources/Assets.xcassets", len(图标表), "icons")


def _写json(路径, 值):
    with open(路径, "w", encoding="utf-8") as f:
        json.dump(值, f, ensure_ascii=False, indent=2)
        f.write("\n")
