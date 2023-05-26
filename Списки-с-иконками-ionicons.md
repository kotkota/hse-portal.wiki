Параграф с иконкой
```html
<p class="icon ion-arrow-right-b">Что-то с треугольным маркером слева</p>

<style>
@import url(https://cdnjs.cloudflare.com/ajax/libs/ionicons/2.0.1/css/ionicons.min.css);

.icon::before {
  font-size: 150%; color:#39B44A; 
  margin-right: 0.2em;
  display: inline-block;
  vertical-align: sub;
  line-height: 0.6;
}
</style>
```

***


Весь набор с именами иконок https://nbs-it.github.io/ionicons-v2.0.1/
или [тут](https://unpkg.com/ionicons@2.0.1/cheatsheet.html)

Стили для списков
```html
<style>
	@import url(https://cdnjs.cloudflare.com/ajax/libs/ionicons/2.0.1/css/ionicons.min.css);
	ul.icons > li.icon {padding-left: 2em;}
	ul > li.icon::before {float: left; font-size: 150%; color:#1d5cd7; margin-left: -1.25em;}
@media (max-width: 767px) {
	ul > li.icon::before { margin-left: 0; padding-right: .3em}
}
</style>
```

Оформление списка
```html
<ul class="icons">
	<li class="icon ion-ribbon-b">…</li>
	<li class="icon ion-ribbon-a">…</li>
	<li class="icon ion-trophy">…</li>
</ul>
```

#### Пример

![Пример](https://hse.ru/mirror/pubs/share/214895891)

[Источник](https://cs.hse.ru/dpo/)

---
## Альтернативный вариант с [более свежим набором иконок](https://ionic.io/ionicons) (v5)

Подключение библиотеки:
```html
<script type="module" src="https://unpkg.com/ionicons@5.5.2/dist/ionicons/ionicons.esm.js"></script>
<script nomodule src="https://unpkg.com/ionicons@5.5.2/dist/ionicons/ionicons.js"></script>
```

Стили для списков
```html
<style>
ul.ion-icons {
	padding-left: 1.8em;
}
li ion-icon {
	color: lightslategray;
	width: 1.5em;
	height: 1.5em;
	vertical-align: text-top;
	margin: -.1em 0.5em 0 -2em;
}
</style>
```

Оформление списка
```html
<ul class="ion-icons">
	<li><ion-icon name="checkmark-circle-sharp">&zwj;</ion-icon>…</li>
	<li><ion-icon name="checkmark-circle-sharp">&zwj;</ion-icon>…</li>
	<li><ion-icon name="checkmark-circle-sharp">&zwj;</ion-icon>…</li>
</ul>
```

Пример для соцсетей тут https://cs.hse.ru/socmedia
![](https://hse.ru/mirror/pubs/share/492408552)