/* Neo-Khaldunian Institute · theme switch (dark is the default; the choice is kept in this browser only). */
(function(){
  var d=document.documentElement, K="nki-theme";
  function frames(t){var f=document.querySelectorAll("iframe");for(var i=0;i<f.length;i++){try{f[i].contentDocument.documentElement.setAttribute("data-theme",t)}catch(e){}}}
  function label(t){var b=document.querySelectorAll(".ps-theme");for(var i=0;i<b.length;i++){
    var dark=t!=="light";b[i].setAttribute("aria-pressed",dark?"false":"true");
    b[i].setAttribute("aria-label",b[i].getAttribute(dark?"data-to-light":"data-to-dark"));b[i].title=b[i].getAttribute("aria-label")}}
  function set(t,save){d.setAttribute("data-theme",t);if(save){try{localStorage.setItem(K,t)}catch(e){}}frames(t);label(t)}
  document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".ps-theme");if(!b)return;
    set(d.getAttribute("data-theme")==="light"?"dark":"light",true)});
  window.addEventListener("storage",function(e){if(e.key===K)set(e.newValue==="light"?"light":"dark",false)});
  document.addEventListener("keydown",function(e){if(e.key==="Escape"){var m=document.querySelectorAll(".ps-menu[open]");for(var i=0;i<m.length;i++)m[i].removeAttribute("open")}});
  document.addEventListener("click",function(e){var m=document.querySelectorAll(".ps-menu[open]");for(var i=0;i<m.length;i++)if(!m[i].contains(e.target))m[i].removeAttribute("open")});
  label(d.getAttribute("data-theme")||"dark");
})();
