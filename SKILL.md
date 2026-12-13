---
name: seo-prelaunch-check
description: 检查上线前的网页、本地 HTML 或预览地址是否符合 Google SEO 原则，诊断抓取、索引、页面内容和搜索展示问题，并区分预览与正式环境。
---

# SEO 上线前自查

先记录页面用途、预计正式地址和预期收录状态。优先从任务或页面判断目标用户想完成什么。遇到预览站的 noindex、登录限制或测试域名时，单独记录正式环境上线后要复核的项。用户明确希望保密或排除收录的页面，按其预期检查。

## 收集证据

- 对本地 HTML，从技能目录执行 `python3 scripts/inspect_html.py <文件路径>`，提取静态标题、H1、描述、robots、canonical 和 hreflang。输入使用页面声明的编码时，可加 `--encoding 编码名`，默认 UTF-8。输出保留重复标签与空值，便于定位模板问题。
- 对可访问的网址，检查请求 URL、跳转链、最终状态和响应头，包括 X-Robots-Tag。读取对应源站的 robots.txt，核对 Googlebot 实际命中的规则。robots.txt 限制抓取；需要排除索引时，Google 必须能读取 noindex 指令。网络失败或限流时记录状态和待核事项。[抓取与索引](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- 同时看原始 HTML 和渲染后的主要内容。检查用户能否看到、使用页面承诺的功能，重要入口是否有可抓取的链接。浏览器渲染结果只代表该浏览器；有站点权限时可在 Search Console 检查 Google 获取的页面。检查本地文件时，将线上响应、robots.txt 和实际索引状态标为待核。[JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

## 解释发现

1. **搜索意图与内容。** 用一句话写出用户要完成的任务，对照页面给出具体证据。例如模板页应让人看到模板并找到使用入口。若可查看目标地区的搜索结果，可据此判断常见页面类型。词数少、不同页面使用相似术语，都需要结合用途评估。[实用内容指南](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
2. **正式网址与发现路径。** 核对 canonical 解析后的完整网址和目标页面，判断是否符合重复页合并意图。核对重要页面是否有相关页面链接指入，并按站点情况检查 sitemap。多语言页面核对 hreflang 地址与回链。区分声明的 canonical 和 Google 实际选择的 canonical。[规范网址](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [语言版本](https://developers.google.com/search/docs/specialty/international/localized-versions)
3. **标题与摘要。** 查看 title 和可见主标题能否准确区分本页，摘要中的功能与数字能否在正文找到依据。长度、关键词精确匹配和 H1 数量可辅助发现模板异常，判断时写明实际影响。[标题指南](https://developers.google.com/search/docs/appearance/title-link) · [摘要指南](https://developers.google.com/search/docs/appearance/snippet)
4. **呈现质量。** 在手机宽度试用主要功能。若有结构化数据，核对类型、必需属性及其与可见内容的一致性。实验室性能数据用于定位慢资源；上线后有真实用户样本时复查 LCP、INP、CLS。[结构化数据](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · [Core Web Vitals](https://web.dev/articles/vitals)

## 交付与复查

给出最影响用户目标的一项发现。每个问题写明检查环境、观察到的证据、可能影响、建议改法和验证方法。优先列出与预期收录状态冲突、核心内容无法获取或正式网址配置错误的问题；另列内容改进和证据不足的事项。

修订后在相同条件下复测。正式发布后以最终网址检查索引与 Google 选择的 canonical，再按网页和查询观察 Search Console 的展示、点击及站内目标完成情况。[网址检查](https://support.google.com/webmasters/answer/9012289) · [搜索效果](https://support.google.com/webmasters/answer/7576553)
