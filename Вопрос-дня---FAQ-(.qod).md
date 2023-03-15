Перекрашиваем в тон страницы
```html
<style>
:root {
  --accent-rgb: 26, 86, 215;
}

.qod { position: relative; border-color: rgb(var(--accent-rgb)); }
.qod .button { padding: 0.5em 0.7em; line-height: 1.1; }
.qod a.button_clean_blue { background-color: rgb(var(--accent-rgb)); }
.qod a.button_clean_grey { color: rgb(var(--accent-rgb)); border-color: rgb(var(--accent-rgb)); }
.qod::after {
  content: "";
  position: absolute; inset: 0;
  background: rgb(var(--accent-rgb));
  mix-blend-mode: hue;
  pointer-events: none;
}
</style>
```