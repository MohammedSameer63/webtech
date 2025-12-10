$(function(){
  // Print resume button
  $('#print-resume').on('click', function(){
    window.print();
  });

  // Smooth in-page navigation (if anchors present)
  $('a[href^="#"]').on('click', function(e){
    var target = $(this).attr('href');
    if(target.length>1 && $(target).length){
      e.preventDefault();
      $('html,body').animate({scrollTop: $(target).offset().top - 20}, 450);
    }
  });

  // Simple keyboard shortcut: 't' toggles dark-mode
  var dark = false;
  $(document).on('keydown', function(e){
    if(e.key === 't'){
      dark = !dark;
      if(dark) $('html').css('filter','invert(0.92) hue-rotate(180deg)');
      else $('html').css('filter','none');
    }
  });
});
