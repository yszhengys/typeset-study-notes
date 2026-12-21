# 白底黑字讲义排版 · typeset-study-notes

一个面向中文理工科课程的 Agent Skill。把笔记、截图、Markdown 或粘贴的文本转写成可搜索的 A4 PDF，保留原文的推导、记号和代码。适合纸质打印和在平板上批注。

[查看两页 PDF 样张](docs/sample.pdf) · [查看示例源码](assets/sample.tex) · [阅读排版细则](references/typesetting.md)

## 使用

让支持 Agent Skills 的助手加载本仓库根目录的 [SKILL.md](SKILL.md)，同时保留所有子目录。也可以将仓库克隆到助手的个人技能目录中。

~~~sh
git clone https://github.com/yszhengys/typeset-study-notes.git
~~~

上传材料后，可以直接发送下面这句话。

> 用 $typeset-study-notes 把这份笔记完整转写为 PDF。保留编号和全部推导，程序与输入输出分开加框。

助手负责识别材料和组织分页。随附的脚本编译助手整理好的 XeLaTeX 源码，并导出逐页预览、提取文本和编译日志，方便校对。脚本本身不做 OCR。

## 版式

- 采用 A4 竖版单栏、白底黑字、宋体正文与黑体标题，含连续页码与分级书签。
- 使用数学字体排版公式，支持等号对齐的多步推导、上下标、反应方程式和矩阵。
- 表格使用细横线。树状图具有连续的分支线，程序和输入输出使用带细边框的等宽字体。
- 编译时检查缺字、溢出和分页。使用 PyMuPDF 时还会检查页幅、文本边界和书签目标。

## 本地试排

需要 Python 3.9 或更高版本、含 XeLaTeX 的 TeX 发行版、Noto Serif CJK SC、Noto Sans CJK SC、Noto Sans Mono CJK SC 和 Latin Modern Math。另需 PyMuPDF 或 Poppler 生成预览。字体由本机提供。不同字体版本可能影响换行。

在仓库根目录试排[两页样张](assets/sample.tex)，查看数列公式、树图、表格及 C 语言示例。

~~~sh
python3 scripts/build.py assets/sample.tex -o demo/notes.pdf
~~~

预览位于 demo/notes-review。建立新文稿时使用下面的命令。

~~~sh
python3 scripts/build.py --init work
~~~

在 work/main.tex 中替换占位文字，按照[排版细则](references/typesetting.md)划分页面。只编译已经审阅过的源文件。

~~~sh
python3 scripts/build.py work/main.tex -o work/lecture.pdf
~~~

已有输出或非空预览目录会受到保护。重新编译时请使用新的输出文件名，显式指定预览目录时也请选择空目录。交付前请逐页核对，特别留意公式符号、表格对应关系和代码缩进。

## 主要文件

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 触发条件、转写流程与验收规则 |
| [layout.tex](assets/layout.tex) | 字体、页边距、标题、页眉页脚与排版命令 |
| [main.tex](assets/main.tex) | 新讲义的入口文件 |
| [sample.tex](assets/sample.tex) | 可独立编译的示例正文 |
| [build.py](scripts/build.py) | 编译、检查与导出预览 |
| [typesetting.md](references/typesetting.md) | 各类内容的排版方法 |
