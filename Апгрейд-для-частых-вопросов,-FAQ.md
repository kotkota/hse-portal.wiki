Вместо картинок букв A / Q, которые нужно перекрашивать фильтром можно использовать вот такое

```css
.faq__question::before, .faq__answer::before {
  font-family: 'HSE Sans';
  font-weight: 800;
  font-size: 3.2rem;
  line-height: 0.8;
  letter-spacing: -1em;
  color: white;
  text-shadow: 0 0 1.5px orangered;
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
  a, a:visited {
    color: #007ac5;
    border-bottom-color: rgba(0, 122, 197, 0.3);
  }
  a:hover {
    color: #d2270b;
    border-bottom-color: rgba(210, 39, 11, 0.3);
  }
}
```