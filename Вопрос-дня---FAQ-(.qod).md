Перекрашиваем в тон страницы
```css
.qod {
    filter: hue-rotate(210deg) saturate(0.5);
}
.qod a:not(.button) {
    filter: hue-rotate(-210deg) saturate(1.5);
}
```