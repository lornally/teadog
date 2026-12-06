// icon 关键词标准: 数据在 Data.swift (由 部署/build.py 生成).

import Foundation

/// 按图标名取 SVG。传关键词请先查 `keywords`。
public func icon(for name: String) -> String? {
    icons[name]
}

/// 图标 SVG 编成的 asset catalog (由 部署/build.py 导出)。
/// app 侧: `Image("脑图", bundle: CatAssets.bundle)`.
public enum CatAssets {
    public static let bundle = Bundle.module
}
