Добавить в стили:
```css
h3.section__title {
	margin-top: 3em;
	text-align: left;
}

h3.section__title::after,
.decorate::after {
	content: "";
	width: 10%;
	height: 5px;
	background: #1d5cd7;
	position: absolute;
}

h3.section__title::after {
	left: 0;
	top: -50%;
}
```