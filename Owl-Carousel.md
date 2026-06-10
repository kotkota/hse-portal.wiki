```js
$('.owl-carousel').owlCarousel().trigger('destroy.owl.carousel'); //destroy
$('.owl-carousel').owlCarousel({…options…}); //init
```

```html
<script>
var owl;
$(function () {
  $('#7b49094e-5701-4c91-a5b4-e62b3f636b97, #a59701e7-2a1b-4e05-834a-fd7dfa86bcaf').owlCarousel().trigger('destroy.owl.carousel');
  owl = $('#7b49094e-5701-4c91-a5b4-e62b3f636b97, #a59701e7-2a1b-4e05-834a-fd7dfa86bcaf').owlCarousel(
  {
    loop:true,
    margin:24,
    nav:true,
    padding:10,
    responsive:{
      0:{
        items:1
      },
      768:{
        items:2
      },
      996:{
        items:3
      },
      1280:{
        items:4
      }
    }
  })  
});
</script>
```

Справка https://owlcarousel2.github.io/OwlCarousel2/docs/api-options.html

Фильтр https://huynhhuynh.github.io/owlcarousel2-filter/
