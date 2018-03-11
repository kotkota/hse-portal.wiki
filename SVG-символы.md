Метод определить в одном SVG несколько иконок и использовать их по мере необходимости или использовать одну иконку в нескольких местах не повторяясь.

Собираем все иконки в одном месте. Каждую внутри `<symbol>…</symbol>` с опреледенным `id`

Сам блок скрываем `display: none;`

```
<svg style="display: none;" xmlns="http://www.w3.org/2000/svg">
	<symbol id="lvl-red" viewbox="0 0 12 12">
		<circle cx="6" cy="6" fill="#b22222" r="6"></circle>
	</symbol>
	<symbol id="lvl-orange" viewbox="0 0 12 12">
		<circle cx="6" cy="6" fill="#ff8c00" r="6"></circle>
	</symbol>
	<symbol id="lvl-yellow" viewbox="0 0 12 12">
		<circle cx="6" cy="6" fill="#ffd900" r="6"></circle>
	</symbol>
	<symbol id="lvl-green" viewbox="0 0 12 12">
		<circle cx="6" cy="6" fill="#32cd32" r="6"></circle>
	</symbol>
</svg>
```

Далее, где нужно подгружаем нужный символ по `id` следующим образом

```
<svg class="lvl-icon">
	<use xlink:href="#lvl-red"></use>
</svg>
```