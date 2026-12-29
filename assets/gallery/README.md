# Event gallery

Only add original or authorized photos. Prefer WebP or JPEG, optimized for display, with sensitive metadata removed. Suggested groups: `nasa/`, `hackmty/`, `asq/`, `professional/`. Create the category folder when the first photo is ready.

In Phase 4, the page will read `data/gallery.json`. For each photo, add an item with unique `id`, `category`, repository-relative `src`, `alt` and `caption` (Spanish and English), and optional confirmed `date` (ISO format). Example schema only; do not add fictitious entries:

```json
{"id":"unique-id","category":"nasa","src":"assets/gallery/nasa/photo.webp","alt":{"es":"","en":""},"caption":{"es":"","en":""},"date":null}
```

Empty groups remain hidden when the gallery is implemented. Do not commit a photo without approval for public use.
