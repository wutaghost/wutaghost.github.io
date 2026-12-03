# wutaghost 字标探索 · 第二轮

打开 index.html 比较四版；也可在 Vite 开发服务器访问 /design/wordmark-study/index.html。
选择仅改变本页预览，下载链接给出对应 SVG。主站仅在首页大标题采用 A 版，其余文字保持原字体。正式资产位于 src/assets/wutaghost.svg。

- A 墨色幽灵：幽灵替代 o。
- B g 的化身：幽灵成为 g 的上部，保留下部回环。
- C 纸片来客：倾斜的轮廓幽灵融入墨迹连字。
- D 软线桌宠：自绘几何字母与轮廓幽灵。

A/B/C 的基础轮廓来自 Instrument Serif（SIL Open Font License 1.1），并定制了字形；D 为自绘笔画。交付物是转曲字标，不是修改后的字体文件。设计采用矢量路径制作，未使用图片生成模型。

generate.py 需要 fonttools、brotli；build-preview.py 仅用 Python 标准库。
运行 generate.py 后运行 build-preview.py 重建预览。PNG 由比较版 SVG 经 sharp 渲染。
