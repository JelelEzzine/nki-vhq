(function(){
  var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var nk=document.querySelector(".nk"); if(nk) nk.classList.add("js");
  var cv=document.getElementById("cosmos");
  if(cv&&cv.getContext){
    var cx=cv.getContext("2d"),W,H,dpr,stars=[],shoot=null;
    function seed(){dpr=Math.min(window.devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0);
      var n=Math.round(W*H/6500);stars=[];for(var i=0;i<n;i++){stars.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.4+0.2,a:Math.random()*0.6+0.2,p:Math.random()*6.28});}}
    function neb(){var g=cx.createLinearGradient(W*0.55,0,W,H);g.addColorStop(0,"rgba(120,150,230,0)");g.addColorStop(.5,"rgba(150,170,240,0.05)");g.addColorStop(1,"rgba(120,150,230,0)");
      cx.save();cx.translate(W*0.72,H*0.32);cx.rotate(-0.9);cx.fillStyle=g;cx.fillRect(-W,-90,2*W,180);cx.restore();
      var r=cx.createRadialGradient(W*0.2,H*0.1,0,W*0.2,H*0.1,W*0.5);r.addColorStop(0,"rgba(230,184,78,0.06)");r.addColorStop(1,"rgba(230,184,78,0)");cx.fillStyle=r;cx.fillRect(0,0,W,H);}
    function frame(t){cx.clearRect(0,0,W,H);neb();
      for(var i=0;i<stars.length;i++){var s=stars[i];var a=reduce?s.a:s.a+Math.sin(t*0.001+s.p)*0.28;cx.globalAlpha=Math.max(0.04,Math.min(0.95,a));cx.beginPath();cx.arc(s.x,s.y,s.r,0,6.283);cx.fillStyle=s.r>1.05?"#F7DC93":"#dbe6ff";cx.fill();}
      cx.globalAlpha=1;
      if(!reduce){
        if(!shoot&&Math.random()<0.004){shoot={x:Math.random()*W*0.6,y:Math.random()*H*0.4,len:0,life:0};}
        if(shoot){shoot.life++;shoot.x+=6;shoot.y+=2.2;shoot.len=Math.min(shoot.len+7,150);
          var gx=cx.createLinearGradient(shoot.x-shoot.len,shoot.y-shoot.len*0.37,shoot.x,shoot.y);gx.addColorStop(0,"rgba(247,220,147,0)");gx.addColorStop(1,"rgba(247,220,147,0.9)");
          cx.strokeStyle=gx;cx.lineWidth=1.6;cx.beginPath();cx.moveTo(shoot.x-shoot.len,shoot.y-shoot.len*0.37);cx.lineTo(shoot.x,shoot.y);cx.stroke();
          if(shoot.life>60||shoot.x>W)shoot=null;}
        requestAnimationFrame(frame);
      }}
    window.addEventListener("resize",seed);seed();if(reduce){frame(0);}else{requestAnimationFrame(frame);}
  }
  document.querySelectorAll(".h1load").forEach(function(el,i){el.style.opacity="0";el.style.transform="translateY(16px)";
    if(reduce){el.style.opacity="1";el.style.transform="none";return;}
    setTimeout(function(){el.style.transition="opacity 1s ease,transform 1s ease";el.style.opacity="1";el.style.transform="none";},160+i*130);});
  if("IntersectionObserver" in window && !reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);}});},{rootMargin:"0px 0px -8% 0px",threshold:0.12});
    document.querySelectorAll(".reveal").forEach(function(el){io.observe(el);});
  }else{document.querySelectorAll(".reveal").forEach(function(el){el.classList.add("in");});}
  document.querySelectorAll(".cite button").forEach(function(b){b.addEventListener("click",function(){
    var t=b.parentNode.querySelector(".ctext").textContent;
    var done=function(){var o=b.textContent;b.textContent="Copied";setTimeout(function(){b.textContent=o;},1400);};
    if(navigator.clipboard){navigator.clipboard.writeText(t).then(done,function(){});}
  });});
})();
