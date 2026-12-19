# 在 GitHub PR 里展示界面修改前后对比

[English](README.md) · [打开网页版对比工具](https://teruns.com/before-after-studio?utm_source=github&utm_medium=pr_screenshots_zh&utm_campaign=before-after-studio&utm_content=before-after-studio) · [CSS 示例](demo.html)

**标题太长，右侧的导出按钮还能看全吗？** 两张截图都在 480 像素宽的窗口里拍摄。像这样的静态改动，两张图并排放在 PR 里，评审人就能随时对照。

| 修改前，按钮被裁掉 48 像素 | 修改后，按钮右侧留出 20 像素 |
| --- | --- |
| ![导出按钮右半边被裁掉](before.png) | ![长标题显示省略号，导出按钮完整可见](after.png) |

## 直接复制到 PR

保持两张截图的视口宽度、缩放和滚动位置相同，先遮住私密信息。在 PR 编辑器里上传两张图，将返回的图片地址替换到下方对应位置，按实际改动修改说明和图片描述。

```markdown
在 480 像素宽的窗口里，过长的报表标题会自动截断，导出按钮完整可见。

| 修改前 | 修改后 |
| --- | --- |
| ![导出按钮被裁掉](BEFORE_URL) | ![导出按钮完整显示](AFTER_URL) |
```

把 [demo.html](demo.html) 保存到本地，用浏览器打开，点击 **Before** 和 **After** 就能切换。这里用的是虚构报表，按钮只作演示。下面的 CSS 允许弹性布局里的标题缩短，页面仍保留完整文字。

```css
.title {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis; /* 原标题已经设置 white-space: nowrap */
}
```

## 给 README 做一张 4 秒动图

![滑动分界线，展示导出按钮如何恢复完整](review.gif)

把 [before.png](before.png) 和 [after.png](after.png) 放在同一个目录。安装 FFmpeg 后，在该目录执行下面的命令。也可以换成两张同尺寸的截图。已有同名 `review.gif` 时命令会停止，保留原文件。

```sh
ffmpeg -n -loop 1 -framerate 15 -i before.png -loop 1 -framerate 15 -i after.png -filter_complex "[0:v]format=gbrp[x];[1:v]format=gbrp[y];[x][y]xfade=transition=wipeleft:duration=0.8:offset=1.2,trim=duration=4,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=none" -loop 0 review.gif
```

动图演示改动前后的差别，实际交互建议用录屏。示例共 60 帧，每秒 15 帧，循环一次 4 秒。同目录的 README 里可直接写 `![导出按钮修复效果](review.gif)`。

## 在浏览器里导出 PNG 或 MP4

[![用 Before & After Studio 并排导出的 PNG，完整保留两张截图](export.png)](export.png)

1. [打开 Before & After Studio](https://teruns.com/before-after-studio?utm_source=github&utm_medium=pr_screenshots_zh&utm_campaign=before-after-studio&utm_content=before-after-studio)，依次选入修改前后的截图，替换内置示例。所选文件保留在浏览器内。
2. 选 **Side by side** 和 **16:9**，展开 **Adjust individual images**，勾选 **Show whole image**。默认裁切会挡住本例中按钮的一部分。
3. 检查两侧边缘，保存 PNG。要导出 8 秒 720p 无声视频，可以切到 **Slider** 预览滑动效果。

本目录中的 Markdown、命令、CSS 和虚构示例文件均可用于自己的项目和教程，无需署名或回链。
