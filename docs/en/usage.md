# Usage

Open `index.html` in a browser. No server is required.

## 1. Set the icons

The right name is fixed as 春之助. The left name starts as メェ助. Editing the left name changes the label under the bubble and the prefix used when pasting lines. An empty left field returns to メェ助. The left name cannot be 春之助. Characters past 12 are cut off.

Press "画像を選ぶ" for each speaker. The picture is cropped to a circle with a thin gold edge. The name sits under the icon.

The picture and the names stay in this browser. If the browser cannot store them, they still work until you close the page. With no picture, the circle shows the first character of the name. The defaults are 春 and メ.

## 2. Enter one line at a time

"セリフを追加" adds a row. Choose the speaker and type up to 80 characters, including newlines. Newlines inside the text stay in the bubble. The count is at the top right of the row.

"上へ" and "下へ" change the order. "削除" removes that row. An empty row is not drawn.

## 3. Paste several lines

Start each line with the speaker. A full-width or half-width colon both work.

```text
春之助：今日は、朝の散歩で気づいたことを書きます。
川沿いを歩いて、風が少し冷たいと感じました。

メェ助：どの道を歩いたの？
```

After a name line, lines that do not start with a name are kept as continuations of that speech, with newlines. Blank lines stay as blank lines. If two names appear on one collapsed line, the speech still splits at each `名前：`. Soft breaks from editors such as note are normalized to normal newlines.

After a left rename, start that speaker's line with the new name. 「春之助：」 is always recognized. 「メェ助：」 is recognized only while the left field is メェ助.

"末尾に追加" appends the lines. If the editor still shows only the first-visit sample lines, the sample is replaced instead of kept in front. "この内容に置き換える" asks first, then keeps only the pasted lines.

Only lines before the first name are skipped. Characters past 80 are cut off.

If you paste several lines that include a name prefix into one dialogue box, they move to the bulk box.

## 4. Preview, then save

Under "書き出し", choose:

- one image per line, or one image for the whole conversation
- a transparent background, or pale green

The preview is scaled to the screen. The saved PNG is 800 pixels wide.

"PNGを保存" saves that image. "すべて保存" saves the per-line images from top to bottom. If the browser stops the series, use the button on each image.

## 5. The next visit

Icons, lines, and the export choices stay in the browser. They do not follow you to another browser, and they disappear if you clear the site data.
