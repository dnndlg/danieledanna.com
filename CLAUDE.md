# danieledanna.com

Static one-page site served by GitHub Pages from the root of `main`. Everything is in `index.html`; no build step.
Daniele asks for changes in Italian; the site text is in English.

- Style to keep: Futura Light, handwritten logo, white pages, black video section.
- Sizes: all set once in the `:root` block (`--text`, `--title`, `--side`, `--bar`). Don't add fixed sizes per device.
- Photos: the `photos` array: `[name, width/height, group, description]`. Groups: Sea, Night, People, Details. A `{q}` entry is a sentence.
  Each photo needs `img/NAME.jpg` (long side 1920, quality 82) and `img/NAME-s.jpg` (900, quality 78), sRGB, no EXIF/GPS data.
  The gallery computes full rows by itself.
- `marinella` is on purpose a square crop in the gallery and the full photo in the viewer.
- Videos: the `videos` array: `[YouTube id, cover, title, place]`, cover in `img/v-COVER.jpg` (16:9).
- `photos.html`, `video.html`, `about.html`, `contact.html` only redirect the old addresses.
- The repository is public: no private data, no original files.
- Check at 360, 393, 820, 1280, 1440 and 1920 px wide before pushing.
