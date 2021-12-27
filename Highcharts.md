```html
<script>
/* Перересовка графиков при переключении таба */
ChartsReflow = function() {Highcharts.charts.forEach(function(e){e.reflow()})};
$('.switcher_modules__item').on('click', ChartsReflow)
</script>
```