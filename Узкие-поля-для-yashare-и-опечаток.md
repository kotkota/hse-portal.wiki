Добавляем в Блоки → Встраиваемый код
```html
<script>
$(function () {
	$('.content__inner noindex').wrap('<div class="promo-section--shrink promo-section--share"></div>');
	$('.ya-share2').prependTo('.promo-section--share')
});
</script>
<style>
.ya-share2 { margin-top: 0; margin-bottom: 2em;}
</style>
```