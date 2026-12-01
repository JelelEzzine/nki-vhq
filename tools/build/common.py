# Shared site elements for the NKI site (light theme, golden cosmos)
BASE="https://jelelezzine.github.io/nki-vhq/"
WP4_DOI="10.13140/RG.2.2.14233.66407"
WP3_DOI="10.13140/RG.2.2.12542.83524"
WP4_RG="https://www.researchgate.net/publication/418491414_The_Khaldunian_Civilization_Health_KCH_Index_Theory_Specification_and_Validation_of_a_Post-GDP_Measure_of_Civilizational_Health"
ORCID="https://orcid.org/0000-0002-0273-0811"

def sitebar(root, current):
    """root: relative path to site root ('', '../', '../../'); current: key of the active page"""
    items=[("home",root,"Neo-Khaldunian Institute"),("kch",root+"kch/","KCH Index"),
           ("world",root+"kch/world/","World KCH 2025"),("obs",root+"observatory/","Observatory")]
    links="".join(f'<a href="{h}"{" aria-current=\"page\"" if k==current else ""}>{t}</a>' for k,h,t in items)
    return f'<div class="sitebar" role="navigation" aria-label="Site"><div class="sb-in">{links}</div></div>'

SITEBAR_CSS="""
.sitebar{position:sticky;top:0;z-index:50;background:rgba(251,247,236,.93);backdrop-filter:blur(8px);border-bottom:1px solid #e6dcc3}
.sitebar .sb-in{max-width:1120px;margin:0 auto;padding:9px 18px;display:flex;flex-wrap:wrap;gap:4px 20px;font:600 11.5px/1.4 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase}
.sitebar a{color:#7a5a12;text-decoration:none;padding:3px 0;border-bottom:2px solid transparent}
.sitebar a:first-child{margin-right:auto;color:#1b2340}
.sitebar a:hover{border-bottom-color:#c99a2e}
.sitebar a[aria-current]{color:#1b2340;border-bottom-color:#c99a2e}
@media(max-width:560px){.sitebar .sb-in{gap:2px 12px;font-size:10.5px;letter-spacing:.06em}.sitebar a:first-child{flex-basis:100%}}
html.embed .sitebar{display:none}
"""

# golden starfield with shooting stars, light background
COSMOS_JS="""
(function(){var cv=document.getElementById("cosmos");if(!cv)return;var cx=cv.getContext("2d"),W,H,dpr,stars=[],shoot=null;
var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
function seed(){dpr=Math.min(window.devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0);
var n=Math.round(W*H/7000);stars=[];for(var i=0;i<n;i++)stars.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.5+0.35,a:Math.random()*0.45+0.25,p:Math.random()*6.28});}
function frame(t){cx.clearRect(0,0,W,H);
for(var i=0;i<stars.length;i++){var s=stars[i],a=reduce?s.a:s.a+Math.sin(t*0.001+s.p)*0.22;cx.globalAlpha=Math.max(0.08,Math.min(0.85,a));cx.beginPath();cx.arc(s.x,s.y,s.r,0,6.283);cx.fillStyle=s.r>1.15?"#C99A2E":"#E0B95A";cx.fill();}
cx.globalAlpha=1;
if(!reduce){if(!shoot&&Math.random()<0.005)shoot={x:Math.random()*W*0.6,y:Math.random()*H*0.4,len:0,life:0};
if(shoot){shoot.life++;shoot.x+=6;shoot.y+=2.2;shoot.len=Math.min(shoot.len+7,160);
var g=cx.createLinearGradient(shoot.x-shoot.len,shoot.y-shoot.len*0.37,shoot.x,shoot.y);g.addColorStop(0,"rgba(201,154,46,0)");g.addColorStop(1,"rgba(201,154,46,0.95)");
cx.strokeStyle=g;cx.lineWidth=1.8;cx.beginPath();cx.moveTo(shoot.x-shoot.len,shoot.y-shoot.len*0.37);cx.lineTo(shoot.x,shoot.y);cx.stroke();
if(shoot.life>60||shoot.x>W)shoot=null;}requestAnimationFrame(frame);}}
addEventListener("resize",seed);seed();if(reduce)frame(0);else requestAnimationFrame(frame);})();
"""
COSMOS_CSS="#cosmos{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}"
