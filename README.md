# 提示词空间 · Prompt Space

仿 motionsites.ai 深色 UI 的纯静态提示词画廊：867 条目录，打开链接即可浏览、搜索、复制提示词，动态背景可下载原视频。无后端、无构建步骤。

## 数据构成

| 分组 | 条数 |
|---|---|
| 网站 | 372 |
| 应用 | 43 |
| 区块 | 141 |
| 动态背景 | 311 |
| **合计** | **867** |

- 带提示词正文 721 条（494 条本地提示词包 + 62 条 MotionSite 免费区补充 + 165 条易来动态背景的原视频链接）
- 带动态预览视频 677 条（motionsites.ai 464 + 补充包 3 + motionsite.ai 背景 45 + 易来背景 165）
- 可下载原视频 210 条（易来背景 165 + motionsite.ai 背景 45）；其余 101 条背景本身无视频（易来包缺失 34、motionsite.ai 只有封面 67），保持静态封面、无下载按钮

数据来源：ui.yilai-ai.com 目录、用户本地 494 条提示词包、MotionSite 免费区 62 条补充包、motionsite.ai 动态背景 112 条、motionsites.ai 动态封面直链、易来动态背景原视频包（165 条）。

## 文件

- `index.html` — 页面本体（CSS/JS 内联）
- `data.json` — 867 条目录（标题、分类、封面、预览/原视频链接），约 0.33MB
- `prompts.json` — 721 条提示词正文，约 6.4MB，打开详情时才懒加载
- `verify.py` — 数据完整性自检脚本

总体积约 6.7MB（不含视频）。

## 本地打开

在目录里起一个静态服务器（直接双击 index.html 时浏览器会拦 data.json 读取）：

```bash
python3 -m http.server 8000
# 打开 http://127.0.0.1:8000
```

## GitHub Pages 部署

1. 把本目录文件推到仓库根目录（或 `docs/`）。
2. 仓库 Settings → Pages → Source 选对应分支与目录，保存。
3. 等一两分钟，访问 `https://<用户名>.github.io/<仓库名>/`。

## Release 附件命名规则（易来背景视频）

165 条易来背景的预览版与原视频不进仓库，作为 GitHub Release 附件托管，`data.json` 里已按下面模式写死链接：

- 原视频：`https://github.com/Jrximey/prompt-space/releases/download/videos-v1/<条目ID>.mp4`
- 720p 预览：`https://github.com/Jrximey/prompt-space/releases/download/videos-v1/preview-<条目ID>.mp4`

上传时须建 tag 为 `videos-v1` 的 Release，附件文件名与上面逐字一致（条目ID 即 data.json 里的 id，如 `background-091-soft-horizon.mp4` 与 `preview-background-091-soft-horizon.mp4`）。Release 未上传前，这 165 条的预览播放与原视频下载会 404，其余功能不受影响。

motionsite.ai 背景 45 条原视频与 467 条动态预览为原站直链，无需托管。

## 自检

```bash
python3 verify.py
```

核对总数、四组计数、正文/预览/原视频条数与 Release 链接模式，全部通过才打印 OK。
