Перекрашиваем в тон страницы
```html
<style>
:root {
  --accent-rgb: 26, 86, 215;
}

.qod { border-color: rgb(var(--accent-rgb)); position: relative; }
.qod a.button_clean_blue { background-color: rgb(var(--accent-rgb)); }
.qod a.button_clean_grey { color: rgb(var(--accent-rgb)); border-color: rgb(var(--accent-rgb)); }
.qod::after {
  content: "";
  position: absolute; inset: -3px;
  background: rgb(var(--accent-rgb));
  mix-blend-mode: hue;
  pointer-events: none;
}
</style>
```