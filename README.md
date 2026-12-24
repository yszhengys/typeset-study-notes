**简体中文**　|　[English](README.en.md)

# 白底黑字 PDF 模板

`typeset-study-notes` 是一个可复用的 PDF 排版模板，面向支持 Agent Skills 的助手。新建 PDF 时默认使用同一套字体、页边距、标题和图表样式。文档写什么、如何组织，由你当次的请求决定。

[查看 PDF 样张](docs/sample.pdf) · [查看样张源码](assets/sample.tex) · [查看版式参数](references/typesetting.md)

## 同一套版式，三种用法

| 任务 | 示例请求 | 如何处理内容 |
| --- | --- | --- |
| 新建文档 | 写一份两页的活动方案，做成 PDF。 | 按要求创作，直接排版成稿。无需原稿，也没有固定的章节结构。 |
| 文字转写 | 把上面的回答原样导出为 PDF。 | 逐字保留正文、标点、编号、公式和代码，只还原排版标记。 |
| 图片转写 | 把这几张板书照片转写成 PDF。 | 尽可能逐字保留可辨内容，包括旁注、图示和上下标。仅在确实看不清的位置做标记。 |

要求「原题照录，另附详解」时，原题逐字保留，详解按要求撰写。指定横版、其他纸型、颜色或专用模板时，指定项优先，其他部分继续使用默认值。只需合并、拆分或新增书签时，保留原页面。

## 默认样式

- **页面**　A4 竖版单栏，白底黑字。左右边距各 18.5 mm，上边距 20.7 mm，下边距 18 mm。首页隐藏页眉，页码从 01 开始。
- **文字**　宋体正文，黑体标题。正文 10.8 pt，基线间距 17.8 pt。文字可检索，分级标题带书签。
- **数学与图表**　公式使用数学字体，长推导按关系符对齐。表格用细横线，图形以线型、标记和标签区分。
- **代码**　行内代码用等宽字体。代码块、输入和输出各用独立的白底黑框，保留缩进、空行和引号。

## 使用

让助手加载仓库根目录的 [SKILL.md](SKILL.md)，并保留各子目录。支持自动调用时，照常提出 PDF 请求即可。需要点名调用时可以这样写。

> 用 $typeset-study-notes 把这份材料做成 PDF。

如需本地使用，可将仓库克隆到助手的技能目录。

~~~sh
git clone https://github.com/yszhengys/typeset-study-notes.git
~~~

## 本地试排

准备 Python 3.9+、XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC、Noto Sans Mono CJK SC、Latin Modern Math，以及 PyMuPDF 或 Poppler。字体版本会影响换行。

在仓库根目录编译两页样张，或建立新文稿。

~~~sh
python3 scripts/build.py assets/sample.tex -o demo/sample.pdf
python3 scripts/build.py --init work
~~~

用自己的内容替换 `work/main.tex` 中的占位文字，仅编译已审阅的本地源码。

~~~sh
python3 scripts/build.py work/main.tex -o work/document.pdf
~~~

[编译脚本](scripts/build.py)负责生成 PDF、逐页预览、提取文本和日志。内容创作和图片识别由助手完成。交付前检查 `work/document-review/` 中的预览与日志，逐页核对字形、分页和书签。重新编译时请使用未占用的输出路径和空的预览目录。

特殊版式仅需调整工作副本。使用 `--page-mm 297 210` 核对横向 A4，使用 `--allow-color` 允许指定的彩色文字。这些选项只影响检查，版式由 TeX 源码决定。
