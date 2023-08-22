Перекрашиваем в тон страницы
```html
<style>
:root {
  --accent-color: rgb(26, 86, 215);
}
.qod { position: relative; border-color: var(--accent-color); }
.qod .button { padding: 0.5em 0.7em; line-height: 1.1; }
.qod a.button_clean_blue { background-color: var(--accent-color); }
.qod a.button_clean_grey { color: var(--accent-color); border-color: var(--accent-color); }
.qod::after {
  content: "";
  position: absolute; inset: 0;
  background: var(--accent-color);
  mix-blend-mode: hue;
  pointer-events: none;
}
</style>
```