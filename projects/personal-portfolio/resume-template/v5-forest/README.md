# 纸质简历 · V5 墨绿柔和相框（视觉基线）

**状态：OWNER_SELECTED_VISUAL_TEMPLATE · 2026-11-24**

负责人选择 V3 墨绿磨砂风格；V5 仅优化照片边缘过渡。此模板与 3D 小岛作品集的 Resume 版本号独立，不代表简历内容定稿、网站施工或正式投递授权。

## 视觉冻结项

- A4 单页 210 × 297 mm；暖白纸面 #fffefa；左栏宽 53 mm、高 281 mm，左上各留 8 mm；右栏起点 68 mm、宽 131 mm。
- 深墨绿 #183930 磨砂纹理、香槟金辅助线、灰绿照片背景。主标题森林绿 #213d31；正文深灰 #252b30。
- 证件照 29 × 40.6 mm；取消粗金框，改为 .9 pt 深绿细边和 1 mm 灰绿到深绿渐变过渡。保留原始人物像素，不用 AI 重绘五官。
- 中文标题 Noto Serif CJK SC，正文 Noto Sans CJK SC，英文标签 Lato；保留 V5 字号、字重、间距、双栏结构和文字格式。
- 后续内容迭代优先只编辑 HTML 正文，不随意改 CSS，不引入品牌 logo、装饰卡片、技能进度条或大面积亮色。

## 文件与本地使用

- `resume.html`：原 V5 样式与模块结构，正文替换为匿名占位内容。
- `build.py`：复现 V5 的磨砂底图、使用本地照片并导出真实文本 PDF。
- `requirements.txt`：Python 依赖；系统须自行安装 Noto Serif CJK SC、Noto Sans CJK SC、Lato 字体以及 WeasyPrint 所需系统库。不附带字体文件。

在本目录执行：

```bash
python -m pip install -r requirements.txt
python build.py
# 需要真实照片时，仅提供已经完成灰绿换底的本地照片
python build.py --photo /path/to/local-portrait.png --output local-resume.pdf
```

实际个人简历建议从匿名模板复制到本地私有工作目录后再填真实内容，避免把真实姓名、联系方式、证件照、申请材料和个人简历成品提交到 GitHub。默认占位图不是真实人物。无照片参数时复用本地已有 portrait_green.png，否则创建匿名占位。

## 验收

本地使用原 V5 CSS、匿名正文和此生成脚本渲染成功；PyMuPDF 检查 1 页 A4（595.2756 × 841.8898 pt），可提取文本，视觉检查未见遮挡。生成的 matte_green.jpg 与原 V5 纹理 SHA-256 均为 833ac57c6321f6a62c09097081fed2c07b067cdcdb92c49546ae1b829b6f6597。不同系统字体与渲染库可能影响版面和图片编码，不能假设跨环境像素一致。每次替换内容后实际渲染检查是否截断、页数、照片比例与文字可复制性。

内容尚待负责人确认；本模板未部署至作品集网站。
