# SEO Prelaunch Check

面向准备上线的网页，检查搜索意图、抓取和索引设置、搜索结果标题、站内链接和渲染后的主要内容。适用于文章、产品页、工具页和模板页。

## 使用

将这个仓库克隆到项目的 `.agents/skills/seo-prelaunch-check`，或直接让支持 Agent Skills 的助手读取 [SKILL.md](SKILL.md)。例如：

> 用 $seo-prelaunch-check 检查 dist/template.html。正式地址是 https://example.com/templates/portal ，希望用户搜到模板后能打开预览。

也可以用 Python 3 单独提取本地 HTML 的 SEO 标签：

```sh
python3 scripts/inspect_html.py dist/template.html
```

命令将原始标签证据输出为 JSON，可离线运行。正式地址的响应头、抓取限制、渲染结果和上线后的搜索表现，按技能说明另行核实。
