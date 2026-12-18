(function(){
var G=window.GAUG||{latest:"",versions:[],general:[],pages:{},logo:""};
var root=document.body.dataset.root||"/";
var gver=document.body.dataset.ver||G.latest;
function ah(s){return s?root+s+"/":root}
var hdr=document.getElementById("hdr");
if(hdr){
 var opts=G.versions.map(function(v){return '<option value="'+v.id+'"'+(v.id===gver?" selected":"")+'>Gaug '+v.id+(v.id===G.latest?" (latest)":"")+'</option>'}).join("");
 hdr.innerHTML='<a class="brand" href="'+root+'">'+(G.logo||"")+'Gaug</a><select id="ver" aria-label="Documentation version">'+opts+'</select><input id="q" type="search" placeholder="Search the docs" aria-label="Search the docs" autocomplete="off"><button id="th" type="button">Theme</button>';
}
var nav=document.getElementById("nav");
if(nav){
 var h='<div class="grp">General</div>';
 G.general.forEach(function(p){h+='<a href="'+ah(p[0])+'">'+p[1]+'</a>'});
 h+='<div class="grp">Gaug '+gver+'</div>';
 (G.pages[gver]||[]).forEach(function(p){h+='<a href="'+root+gver+"/"+(p[0]?p[0]+"/":"")+'">'+p[1]+'</a>'});
 nav.innerHTML=h;
 var here=location.pathname.replace(/\/+$/,"");
 nav.querySelectorAll("a").forEach(function(a){if(new URL(a.getAttribute("href"),location.href).pathname.replace(/\/+$/,"")===here)a.setAttribute("aria-current","page")});
}
var KW="var|const|func|class|extends|override|global|private|cmethod|if|elseif|else|switch|case|default|while|for|in|return|break|continue|get|from|as|export|attempt|except|success|finally|defer|with|async|await|yield|until|pull|all|type|new|modify|implements|requirement|deprecated|this|super|true|false|null|and|or|not";
var RX=new RegExp("(#.*)|(\"(?:[^\"\\\\]|\\\\.)*\"|'[^']*')|\\b("+KW+")\\b|(\\b0[xbo][\\da-fA-F]+\\b|\\b\\d[\\d.]*\\b)","g");
function esc(t){return t.replace(/&/g,"&amp;").replace(/</g,"&lt;")}
document.querySelectorAll("pre code").forEach(function(c){
 c.innerHTML=esc(c.textContent).replace(RX,function(m,a,b,k,n){return a?'<span class="c">'+a+"</span>":b?'<span class="s">'+b+"</span>":k?'<span class="k">'+k+"</span>":'<span class="n">'+n+"</span>"});
 var b=document.createElement("button");b.type="button";b.textContent="Copy";
 b.onclick=function(){var t=c.textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="Copied"},function(){b.textContent="Press Ctrl+C"});setTimeout(function(){b.textContent="Copy"},1500)};
 c.parentNode.appendChild(b)});
var r=document.documentElement;
document.getElementById("th").onclick=function(){var d=r.dataset.theme?r.dataset.theme==="dark":matchMedia("(prefers-color-scheme:dark)").matches,v=d?"light":"dark";r.dataset.theme=v;try{localStorage.setItem("gaug-theme",v)}catch(e){}};
var q=document.getElementById("q"),idx=null;
function filter(){var v=q.value.trim().toLowerCase();document.querySelectorAll("#nav a").forEach(function(a){var e=idx.filter(function(p){return p.u.replace(/^\//,"")===a.getAttribute("href").replace(/^(\.\.?\/)+/,"").replace(/^\/+/,"")})[0];a.hidden=!!v&&!!e&&e.x.indexOf(v)<0})}
q.addEventListener("input",function(){if(idx)return filter();fetch((document.body.dataset.root||"/")+"search.json").then(function(x){return x.json()}).then(function(j){idx=j;filter()}).catch(function(){})});
q.addEventListener("keydown",function(e){if(e.key==="Enter"){var a=document.querySelector("#nav a:not([hidden])");if(a)location.href=a.href}});
})();
(function(){var v=document.getElementById("ver");if(!v)return;v.addEventListener("change",function(){var d=document.body.dataset,s=d.ver?d.slug:"";location.href=(document.body.dataset.root||"/")+v.value+"/"+(s?s+"/":"")})})();
