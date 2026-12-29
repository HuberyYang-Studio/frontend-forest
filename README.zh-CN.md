<h1 align="center">
<picture>
  <source media="(max-width: 540px)" srcset="./.github/media/cover-small.png">
  <img width="100%" src="./.github/media/cover.png" alt="Frontend Forest · HuberyYang Studio">
</picture>
</h1>

<p align="center">按开发任务查找前端文档、组件库和工具。</p>

<p align="center"><a href="./README.md">English</a> · <strong>简体中文</strong>　　<strong><a href="https://forest.huberyyang.site/">浏览</a></strong> · <a href="src/data/resource-categories.ts">目录</a> · <a href="https://github.com/HuberyYang-Studio/frontend-forest/issues">反馈</a></p>

<p align="center"><a href="./package.json"><img alt="Vue · 3" src="https://img.shields.io/badge/Vue-3-485366?style=flat"></a> <a href="src/data/resource-categories.ts"><img alt="Catalog · 16 groups" src="https://img.shields.io/badge/Catalog-16%20groups-485366?style=flat"></a> <a href="./package.json"><img alt="Vite · build" src="https://img.shields.io/badge/Vite-build-485366?style=flat"></a> <a href="./LICENSE"><img alt="License · MIT" src="https://img.shields.io/badge/License-MIT-c89627?style=flat"></a></p>

## 做一张图表，从哪里开始？

打开[前端森林](https://forest.huberyyang.site/)，选择「可视化」，找到 Apache ECharts 和 Chart.js。分别打开两份文档，看看画同一张柱状图各要写几行代码。

用同一组数据，试着改变容器宽度，再加上悬停提示。带着这两个要求回头看示例，容易看出哪个库更适合手头的页面。

## 继续找资源

| 想做的事     | 去哪个分类           |
| ------------ | -------------------- |
| 搭建设置页   | 组件库、表单         |
| 实现过渡效果 | 动画、CSS            |
| 准备发布     | 构建、测试、代码质量 |

[分类目录](src/data/resource-categories.ts)定义了站点的分类和顺序。每类资源单独维护，例如[可视化清单](src/data/resource-categories/visualization.ts)。

## 反馈失效链接

请在 [Issue](https://github.com/HuberyYang-Studio/frontend-forest/issues) 中写明分类、卡片标题和旧地址。如果找到了新的官方入口，也请一并贴出。第三方库和素材各有使用条款，使用前请查看原站说明。

## 本地开发

使用 pnpm 12.29.0。直接启动 Vite 可以避免自动打开浏览器。

```sh
pnpm install --frozen-lockfile
pnpm exec vite
```

修改清单后运行 `pnpm lint` 和 `pnpm test`。`pnpm build` 依次检查 Vue 类型、构建站点并校验安装资源。

---

[**HuberyYang Studio**](https://github.com/HuberyYang-Studio) · [MIT](./LICENSE) · [Hubery Yang](https://github.com/Hub-yang)
