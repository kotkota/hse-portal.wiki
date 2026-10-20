## Верстка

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

## .foldable с затенением

Стили

```html
<style>
.foldable__alt + .foldable_control::before {
    content: '';
    position: absolute;
    width: 100%;
    height: 200px;
    background-image: linear-gradient(to top, white, rgba(255,255,255,0));
    bottom: 30px;
}
.foldable__alt {
    border-top: none;
}
.foldable__alt + .foldable_control {
    opacity: 1;
    transition: all .3s ease-in;
}
.foldable__alt + .foldable_control.unfolded {
    opacity: 0;
    height: 0;
}
.foldable__alt + .foldable_control i {
    margin-left: 5px;
}
.foldable__alt :first-child,
.foldable__alt + .foldable_control {
    margin-top: 0;
}
</style>
```

Верстка

```html
<div class="foldable foldable__alt">
…сворачивающийся контент…
</div>

<h5 class="foldable_control">Развернуть</h5>
```