# Teruns 免费商品图与视频工具

| 想做什么 | 打开案例 |
| --- | --- |
| 两张图展示修图或换包装效果 | [滑动揭示](https://teruns.com/before-after?case=wipe&utm_source=github&utm_medium=readme_zh&utm_campaign=compare&utm_content=wipe) · [并排对比](https://teruns.com/before-after?case=paired&utm_source=github&utm_medium=readme_zh&utm_campaign=compare&utm_content=paired) · [竖版视频](https://teruns.com/before-after?case=vertical&utm_source=github&utm_medium=readme_zh&utm_campaign=compare&utm_content=vertical) · [实际样片](before-after.mp4) |
| 一张图导出三种尺寸或自定义尺寸 | [方形主图](https://teruns.com/photo-resizer?case=cover&utm_source=github&utm_medium=readme_zh&utm_campaign=resizer&utm_content=cover) · [竖版帖子](https://teruns.com/photo-resizer?case=feed&utm_source=github&utm_medium=readme_zh&utm_campaign=resizer&utm_content=feed) · [故事封面](https://teruns.com/photo-resizer?case=story&utm_source=github&utm_medium=readme_zh&utm_campaign=resizer&utm_content=story) |

三个工具都能免登录、本地导出。[下载全部离线编辑器](https://github.com/Haihe2026/awesome-product-visuals/archive/refs/heads/main.zip) 后打开对应的 editor.html。对比案例使用 Teruns 原图和 AI 生成的白底图。并排布局依据 Skillry 的 MIT 授权改编，详见[声明](THIRD-PARTY-NOTICES.md)。

![水瓶对比](paired.png)

```sh
npx skills add Haihe2026/awesome-product-visuals --skill before-after-video
npx skills add Haihe2026/awesome-product-visuals --skill product-photo-resizer
```

## 商品发布动效

一张商品图配三句文案，制作 8 秒无声短片。免费版可以导出 720p 视频和 PNG 封面，照片保留在浏览器本地。

[横屏产品发布](https://teruns.com/motion?case=nightfall&utm_source=github&utm_medium=readme_zh&utm_campaign=motion&utm_content=landscape) · [竖屏短视频](https://teruns.com/motion?case=reel&utm_source=github&utm_medium=readme_zh&utm_campaign=motion&utm_content=reel) · [方形展示](https://teruns.com/motion?case=square&utm_source=github&utm_medium=readme_zh&utm_campaign=motion&utm_content=square) · [下载实际导出的样片](teruns-motion.mp4)

在支持 skills CLI 的环境中运行 `npx skills add Haihe2026/awesome-product-visuals --skill product-motion`，随后可以请助手「用我的水瓶照片做一条竖版新品短片，给我一个可修改的本地文件」。也可以下载本仓库，直接打开 skills/product-motion/editor.html。

选图后检查主体居中和文字，点击 Export video 并保持当前窗口可见。浏览器支持的录制编码会决定输出 MP4 或 WebM。免费模板为 Nightfall，三种画幅均可使用。需要更多设计和 1080p 可选 [Studio](https://teruns.com/checkout?ref=product-motion&plan=motion_studio_v1&utm_source=github&utm_medium=readme_zh&utm_campaign=motion&utm_content=studio)，通过 Stripe 或 PayPal 一次性美元付款。
