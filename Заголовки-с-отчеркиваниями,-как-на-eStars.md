Добавить в стили:
```css
/* отчеркивания у заголовков */

.builder-section h2.builder-section__title {margin-top: 3em; text-align: left;}
.content__inner > h2.builder-section__title {margin-top: 2em;}
.background-window .builder-section h2.builder-section__title {margin-top: 1.5em;}

h2.builder-section__title::after, .decorate::after {
content: ""; width: 5vw; min-width: 2em; height: 5px;
background: #1d7704; position: absolute; 
}

h2.builder-section__title::after {left: 0; top: -0.6em;}

@media (min-width: 768px) {
	.content__inner > h2.builder-section__title::after {margin-left: 62px; top: 0;}
}

@media (min-width: 996px) {
	.content__inner > h2.builder-section__title::after {margin-left: 22%;}
}

```