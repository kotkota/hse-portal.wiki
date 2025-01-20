```html
<p class="foldable_control">Текст по которому будем кликать</p>

<div class="foldable">
	<p>Свернутый текст, который будет разворачиваться-сворачиваться по клику</p>
</div>
```


Скрыть кнопку «Развернуть всё»
```html
<style>
	.all_foldable_control {display: none;}
</style>
```

Инициализация на всякий случай
```js
als.foldable.init();
```