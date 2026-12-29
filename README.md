<h1 align="center">
<picture>
  <source media="(max-width: 540px)" srcset="./.github/media/cover-small.png">
  <img width="100%" src="./.github/media/cover.png" alt="Frontend Forest · HuberyYang Studio">
</picture>
</h1>

<p align="center">Find frontend libraries, documentation and tools by the task you have in mind.</p>

<p align="center"><strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>　　<strong><a href="https://forest.huberyyang.site/">Browse</a></strong> · <a href="src/data/resource-categories.ts">Catalog</a> · <a href="https://github.com/HuberyYang-Studio/frontend-forest/issues">Feedback</a></p>

<p align="center"><a href="./package.json"><img alt="Vue · 3" src="https://img.shields.io/badge/Vue-3-485366?style=flat"></a> <a href="src/data/resource-categories.ts"><img alt="Catalog · 16 groups" src="https://img.shields.io/badge/Catalog-16%20groups-485366?style=flat"></a> <a href="./package.json"><img alt="Vite · build" src="https://img.shields.io/badge/Vite-build-485366?style=flat"></a> <a href="./LICENSE"><img alt="License · MIT" src="https://img.shields.io/badge/License-MIT-c89627?style=flat"></a></p>

## Picking a chart library

Open [Frontend Forest](https://forest.huberyyang.site/) and choose **可视化** (visualization). Look for **Apache ECharts** and **Chart.js**. Open both project sites and compare how each draws the same bar chart.

Keep the data fixed. Change one requirement at a time, such as resizing the container or showing a tooltip. The difference is easier to see with a real chart.

## Explore the catalog

| Task                  | Category               |
| --------------------- | ---------------------- |
| Build a settings page | 组件库 · 表单          |
| Animate a transition  | 动画 · CSS             |
| Prepare a release     | 构建 · 测试 · 代码质量 |

The catalog is in Chinese. [Categories](src/data/resource-categories.ts) define the groups. Each group has a separate list, such as [visualization](src/data/resource-categories/visualization.ts).

## Report a broken link

Include the category, card title, old URL and a replacement if you know one in an [issue](https://github.com/HuberyYang-Studio/frontend-forest/issues). Check the destination’s terms before using a library or asset.

## Local development

Use pnpm 12.29.0. Start Vite directly to keep it from opening a browser window.

```sh
pnpm install --frozen-lockfile
pnpm exec vite
```

Run `pnpm lint` and `pnpm test` after editing the catalog. `pnpm build` checks the Vue types, builds the site and verifies the PWA assets.

---

[**HuberyYang Studio**](https://github.com/HuberyYang-Studio) · [MIT](./LICENSE) · [Hubery Yang](https://github.com/Hub-yang)
