Вместо картинок букв A / Q, которые нужно перекрашивать фильтром можно использовать вот такое

```css
.faq__question::before, .faq__answer::before {
  --color: orangered;

  font-family: 'HSE Sans';
  font-weight: 800;
  font-size: 3.2rem;
  line-height: 0.8;
  letter-spacing: -1em;
  color: white;
  text-shadow: 0 0 1.5px var(--color);
}

.faq__answer::before {
  content: 'A';
  margin-left: -33px;
}

.faq__question::before {
  content: 'Q';
}

@media (max-width:767px) {
  .faq {padding-left: 2em;}
}
```

Сответственно вместо `orangered` подставляем нужный цвет.

Стандартные цвета для ссылок внутри текста:
```css
.faq__answer {
  --color: #007ac5;
  --color-hover: #d2270b;

  a, a:visited {
    color: var(--color);
    border-bottom-color: rgb(from var(--color) r g b / 30%);
  }
  a:hover {
    color: #d2270b;
    border-bottom-color: rgb(from var(--color-hover) r g b / 30%);
  }
}
```