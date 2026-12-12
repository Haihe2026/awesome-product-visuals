# Product Motion by Teruns

Turn one product photo and three short lines into an eight-second launch clip. The free editor renders a silent 720p video and a PNG cover in your browser. No account or image upload is needed.

[![A green bottle in the Nightfall launch template](nightfall.png)](https://teruns.com/motion?case=nightfall&utm_source=github&utm_medium=readme&utm_campaign=motion&utm_content=nightfall)

[Open the editor](https://teruns.com/motion?case=nightfall&utm_source=github&utm_medium=readme&utm_campaign=motion&utm_content=nightfall) · [Watch the exported MP4](teruns-motion.mp4) · [中文说明](README.zh-CN.md)

## Try a layout

| Format | Example brief | Start here |
| --- | --- | --- |
| 16:9 landscape | Introduce an everyday product, zoom into the finish, close with the collection name. | [Nightfall](https://teruns.com/motion?case=nightfall&utm_source=github&utm_medium=readme&utm_campaign=motion&utm_content=landscape) |
| 9:16 vertical | Turn a hiking accessory into a short story for a mobile launch. | [Field Notes](https://teruns.com/motion?case=reel&utm_source=github&utm_medium=readme&utm_campaign=motion&utm_content=reel) |
| 1:1 square | Pair one line about form with a clean product crop. | [Still](https://teruns.com/motion?case=square&utm_source=github&utm_medium=readme&utm_campaign=motion&utm_content=square) |

All three use the free Nightfall design. Replace the sample with a photo you have permission to use. Review the center crop before exporting. Keep the editor visible until Save appears. The browser chooses MP4 or WebM based on recording support.

## Install as an agent skill

```sh
npx skills add Haihe2026/awesome-product-visuals --skill product-motion
```

Try this request in Codex or Claude Code.

> Use Product Motion to turn my bottle photo into a vertical launch video. My brand is Field Notes. Keep the copy under six words per screen. Give me an editable local file.

You can also download this repository and open [editor.html](skills/product-motion/editor.html) locally in a current desktop browser. The [included script](skills/product-motion/prepare.py) can put your photo and copy into a separate HTML file. It uses Python 3 and the standard library. No dependencies, API keys or tracking code are required for local editing.

## More tools

[Studio edition](https://teruns.com/checkout?ref=product-motion&plan=motion_studio_v1&utm_source=github&utm_medium=readme&utm_campaign=motion&utm_content=studio) includes six designs and Full HD export. One payment through Stripe or PayPal. The free editor stays usable offline.

[Check a listing photo](https://teruns.com/skills/listing-image-audit?utm_source=github&utm_medium=readme&utm_campaign=motion&utm_content=audit) · [Explore listing skills](https://github.com/Haihe2026/teruns-ai-skills)
