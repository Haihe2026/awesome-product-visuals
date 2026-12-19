# Before and after screenshots for a pull request

[简体中文](README.zh-CN.md) · [Open the browser editor](https://teruns.com/before-after-studio?utm_source=github&utm_medium=pr_screenshots&utm_campaign=before-after-studio&utm_content=before-after-studio) · [CSS demo](demo.html)

**Can you still see the export button when the title gets long?** The same 480 px viewport shows the bug and the fix. For a static change like this, start with a pair of stills. Reviewers can look at both for as long as they like.

| Before · 48 px clipped | After · 20 px to spare |
| --- | --- |
| ![The right side of Export CSV is cut off](before.png) | ![The long title ends in an ellipsis and the full button fits](after.png) |

## Copy this into your PR

Capture both states at the same width, zoom and scroll position. Hide private details. Upload the two images in the PR editor and replace the placeholder URLs with the returned image URLs. Adapt the caption and alt text to your change.

```markdown
At 480 px, the report title now truncates before it can push Export CSV out of view.

| Before | After |
| --- | --- |
| ![Export CSV is clipped](BEFORE_URL) | ![The entire button is visible](AFTER_URL) |
```

To reproduce the example, save [demo.html](demo.html) locally and open it in a browser. Toggle **Before** and **After**. The report is fictional and the button is a visual example. The fix lets the flex item shrink while keeping the full title in the document.

```css
.title {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis; /* the title already uses white-space: nowrap */
}
```

## Make a 4-second GIF for a README

![A wipe reveals the full Export CSV button](review.gif)

Save [before.png](before.png) and [after.png](after.png) in the same folder. Run this from that folder with FFmpeg installed. Use two equal-sized images when swapping in your own. The command leaves any existing `review.gif` untouched.

```sh
ffmpeg -n -loop 1 -framerate 15 -i before.png -loop 1 -framerate 15 -i after.png -filter_complex "[0:v]format=gbrp[x];[1:v]format=gbrp[y];[x][y]xfade=transition=wipeleft:duration=0.8:offset=1.2,trim=duration=4,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=none" -loop 0 review.gif
```

The wipe is an illustration of the change. Use a screen recording to show actual interaction. For the sample, 60 frames at 15 fps give a four-second loop. Link the result from a README in the same directory with `![Export button fix](review.gif)`.

## Make a PNG or MP4 without FFmpeg

[![Side-by-side PNG exported from Before & After Studio with both screenshots in full](export.png)](export.png)

1. [Open Before & After Studio](https://teruns.com/before-after-studio?utm_source=github&utm_medium=pr_screenshots&utm_campaign=before-after-studio&utm_content=before-after-studio). Replace the built-in example with your two screenshots in order. Your files stay in your browser.
2. Pick **Side by side** and **16:9**. Expand **Adjust individual images** and check **Show whole image**. The default crop hides part of the button in this example.
3. Check both edges, then save the PNG. For an 8-second silent 720p video, switch to **Slider** and preview the wipe.

Feel free to reuse the Markdown, command, CSS and fictional demo files in this folder in your projects and tutorials. No credit or link required.
