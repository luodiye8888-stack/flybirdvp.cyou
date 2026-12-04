# 飞鸟vpn 网络知识库

本项目为纯 HTML、CSS 与原生 JavaScript 静态网站，无需安装依赖或执行生产构建。部署包内文件可直接上传静态托管服务，部署根目录应包含 index.html。

## 页面与目录

- index.html：首页与知识导读。
- recommend.html：机场选择与合作推荐入口。
- articles/：资讯中心与30篇独立文章。
- downloads/：下载中心与9个独立平台、工具教程。
- wiki/：机场百科。
- network-test.html：网页可达性观察与DNS、TCP、UDP人工排查说明。
- faq.html、about.html、terms.html、privacy.html：问答与站点说明。
- sitemap.html、sitemap.xml、rss.xml、robots.txt、llms.txt、manifest.json：发现与订阅文件。
- assets/：本地样式、脚本与SVG资源。
- 404.html：未找到页面。静态托管服务应将其作为404响应，避免全站回退首页。
- article-directory.json：完整文章索引。

## 已配置

域名为 https://flybirdvp.cyou/ 。更换域名时须同步HTML Canonical、结构化数据、站点地图、RSS及llms文件。

合作链接为用户提供的FlyV注册链接，使用新窗口及 nofollow sponsored noopener 属性。本站名为飞鸟vpn，不将本站名称与合作服务身份混同。

下载按钮指向开发者发布页、官方文档或App Store，不托管或虚构安装包。教程界面是文字示意，非真实软件截图。客户端最低系统要求及配置字段需以各项目当前说明为准。

已根据用户提供的价格展示65GB年付¥99（折合¥8.25/月）及优选原价¥25、新人八折¥20；优选流量及有效期尚未提供，不预设月付。高级与企业为更高预算参考，非在售报价。15条内容为使用场景核对清单，不冒充用户评价。兼容性、专线、解锁与性能不作无依据保证。

## 检测工具限制

点击检测后向本站与Google公开端点发起普通网页请求。第三方可看到出口IP等连接元数据。网页无法自动鉴定运营商限速、SNI阻断、系统DNS污染、原始TCP握手和通用UDP收发，因此相关项目明确显示需要人工检查。脚本不收集WebRTC地址、不上传诊断报告。

## 验证

开发目录执行 `python audit_site.py` 可检查HTML标题、文章正文长度、内链、锚点、JSON-LD、编码及推广链接属性。JavaScript可用 `node --check assets/js/main.js` 与 `node --check assets/js/network-test.js` 检查语法。详情见 audit-report.json。

本次本地浏览器预览授权未获通过，未完成真实浏览器截图、移动端渲染及交互验证；静态检查不能替代这些检查。部署后应在手机与桌面浏览器复核菜单、搜索、FAQ与检测按钮。

Sitemap提交地址：https://flybirdvp.cyou/sitemap.xml 。文件可部署不等于已部署或已被搜索引擎收录。

## 本次品牌更新

首页Title：机场推荐与梯子选择指南｜Clash、小火箭教程 - 飞鸟VPN。页面采用浅紫渐变与细网格背景。第二张Logo原图因附件下载DNS失败尚未写入项目，现有favicon仍保留；此项需要原图本地文件后完成。
