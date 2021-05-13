Весь набор с именами иконок https://nbs-it.github.io/ionicons-v2.0.1/
или [тут](https://unpkg.com/ionicons@2.0.1/cheatsheet.html)

Стили для списков
```html
<style>
	@import url(https://code.ionicframework.com/ionicons/2.0.1/css/ionicons.min.css);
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

### Пример

![Пример](https://hse.ru/mirror/pubs/share/214895891)

[Источник](https://cs.hse.ru/dpo/)