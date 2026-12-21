# 版式和转写细则

## 页面

版心为 A4 竖版单栏，左右各 18.5 mm，上 20.7 mm，下 18 mm。页眉高 15 pt，页眉与正文相隔 10 pt，页脚基线距正文下沿 25 pt。纯白底和纯黑字，使用 0.42 pt 页眉横线。首页无页眉，页码从 01 开始居中显示。

使用模板自带的页眉、字号和间距。仅在工作副本调整参数。每页按如下结构书写。

~~~tex
\input{layout.tex}
\hypersetup{pdftitle={原文标题}}
\course{页眉左侧的课程名或文档短标题}
\begin{document}
\normalpage{}
\fronttitle{课程名称或范围}{原文标题}
\chaptertitle{1. 原文一级标题}
\sectiontitle{1.1 原文二级标题}
\plain{正文。}
\finishpage
\normalpage{本页所属章节}
\exampletitle{例题标题}
\plain{原文。}
\finishpage
\end{document}
~~~

- 原文只有一个标题时用 \fronttitle{}{标题}。没有标题时不虚构，首页使用 \thispagestyle{opening}。首页短标题和主标题分别为 13.2、20.4 pt，标题下方为 0.7 pt 横线。后续左页眉标课程，右页眉标章节。
- \headA、\headB、\headC、\headD 为 15.5、13.4、11.9、11.1 pt 黑体加粗。前三种标题如需书签，使用 \chaptertitle、\sectiontitle、\exampletitle。含公式的标题可用 \marknote{1}{纯文本标题} 配合 \headB{含公式标题}。章、节、例题的层级分别为 0、1、2。保留原编号。
- 每个 \normalpage 或 \startpage 必须对应一个 \finishpage。优先移动整段，使标题与正文、短例题与解答、表格与说明同页。长材料按节分批撰写，再依次合并。
- 精细控制使用 \startpage{右页眉}{正文字号}{基线间距}{段间距}{公式间距}{标题前距}。默认后五项为 {10.8}{17.8}{3.3}{5}{10}。紧凑首页可用 {10.4}{16.5}{2.6}{4}{8.5}，密集表格页可用 {10.45}{16.7}{2.7}{4.5}{8}。控制正文在 10.35 至 11.2 pt。检查 PAGEHEIGHT 的 spare 数值和实际预览，防止留白过多或压缩过度。
- \plain{正文} 不缩进。用 \pointrow、\subrow、\detailrow 分别排圆点、短横线、小方点。用 \numrow{1}{正文} 保留步骤。多位编号可用 \itemrow{0}{2.1}{{\HB 12.}}{正文}。用 {\HB 关键词} 加粗术语。

## 公式和图表

- 原文即使缺少数学分隔符，也要识别可确定的式子。短式用 \( ... \)，长式用 \mathrow{...}，多步推导用 \mblock{a&=b\\&=c}。分式、范数、矩阵、极限和积分使用对应的数学结构。变量斜体，标准函数和单位正体。长式在关系符处按逻辑分行。
- 化学式用 \(\mathrm{SO}_4^{2-}\) 形式。离子电荷、相态、反应条件、电子排布及上下箭头要对应原稿。物理量与单位之间使用薄空格，例如 \(6.71\,\mathrm{g}\cdot\mathrm{cm}^{-3}\)。按原文恢复多行反应机理和闭合循环。
- 用 \starttable{9.8}{14.2}{4.5} 开表，\finishtable 结束。每行的 \cell{宽度系数}{对齐及字重}{内容} 宽度之和为 1。表头加粗，短文本、数值和公式居中，长文本左对齐。顶线、表头下线、行间线、底线分别用 \ttop、\tmid、\tsep、\tbottom。不要加底色和竖线。宽表按列拆分并保留相同的行名和行序，跨页重复表头。
- 树图按层级使用 \topen{10.05}{15.5}{6}、\treeLine{连线}{内容} 与 \tclose。祖先层需要延续时用 \treeV，不延续时用 \treeBlank。当前层有后续兄弟时用 \treeT，末项用 \treeL。图太宽时缩短行宽并续行，保留节点、条件和走向。
- 其他图示优先保留可读的矢量结构，必要时按原图重新绘制。彩色图转换为黑白时用线型、标签和纹理保持区分。

## 代码

- 普通文段中的特殊字符应转义。行内代码用 \texttt{...}，例如 \texttt{n \% 10}。代码块原样放在单独一行的 \begin{codebox} 与 \end{codebox} 之间，内部不转义。若源代码含结束标记，改用独立的逐字文件及 \VerbatimInput。
- 代码和输入输出分别设白底、0.5 pt 直角黑框、7 pt 内边距、9.8 pt 等宽字体、14 pt 行距。保留空行、缩进、大小写、直引号及注释。代码行过长先调整代码字号，再考虑仅在显示层折行。长程序在逻辑边界分框，禁止执行或擅改。

## 运行条件

使用常规的 XeLaTeX 环境，包括 fontspec、amsmath、unicode-math、geometry、array、fancyhdr、graphicx、fancyvrb、hyperref。模板直接使用 Noto Serif CJK SC、Noto Sans CJK SC、Noto Sans Mono CJK SC 和 Latin Modern Math。若需替换字体，在本次工作副本同步修改常规和粗体名称，并以中英文、数学符号和代码注释验证字形。

文本提取工具可能省略行首空格。核对代码缩进时以页面预览为准，也可使用 `pdftotext -layout` 辅助比对。

预览首选 PyMuPDF。缺少该库时，脚本调用 Poppler 的 pdfinfo、pdftoppm 和 pdftotext，此时需人工复核页边距和书签。若出现越界，检查 review 目录的 build.log、draft.pdf 和页面预览。文件名中的斜线换成安全的短横线。仅编译经审阅的本地文稿，不在模板中引入网络请求或执行来稿提供的外部命令。
