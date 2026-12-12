import re, sys, glob
API = re.search(r'URL_API = "([^"]+)"', open('index.html', encoding='utf8').read()).group(1)

CSS_OLD = """.painel{position:absolute;top:10px;right:10px;z-index:1000;background:#fff;padding:10px 12px;border-radius:8px;
 box-shadow:0 2px 8px rgba(0,0,0,.35);font-size:13px;line-height:1.7;max-width:260px;max-height:92vh;overflow:auto}"""
CSS_NEW = """.painel{position:absolute;top:10px;right:10px;z-index:1000;background:#fff;padding:8px 10px;border-radius:10px;
 box-shadow:0 2px 8px rgba(0,0,0,.35);font-size:14px;line-height:1.4;width:270px;max-width:calc(100vw - 70px);max-height:88vh;overflow:auto}
.painel .topo{display:flex;align-items:center;justify-content:space-between;gap:8px}
.painel .topo b{font-size:16px}
.painel .topo button{border:0;background:#eef2f7;border-radius:8px;font-size:15px;padding:6px 10px}
.painel.min #p_corpo{display:none}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 4px}
.chip{display:flex;align-items:center;gap:6px;border:2px solid #cfd8dc;background:#fff;border-radius:18px;padding:6px 10px;font-size:14px;color:#333}
.chip i{display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid #555}
.chip i.bo{border-radius:50%}
.chip.on{border-color:#0C447C;background:#e8f1fb;font-weight:bold}
.chip.filtro{border-style:dashed}
.chip.filtro.on{border-style:solid;background:#0C447C;color:#fff}
.pinfo{font-size:13px;color:#444;margin:6px 0}
.pinfo a{color:#0C447C;font-weight:bold}
#p_lista{max-height:40vh;overflow:auto}
#p_lista div{display:flex;justify-content:space-between;align-items:center;gap:6px;border-bottom:1px solid #eee;padding:6px 2px;font-size:13px}
#p_lista button{border:0;background:#0C447C;color:#fff;border-radius:6px;padding:5px 9px;font-size:13px}
details.des summary{font-size:13px;color:#555;padding:6px 0;cursor:pointer}
.lpop a{display:inline-block;margin:4px 6px 0 0;font-weight:bold}"""

def novo_painel(nome, desenho):
    return f'''<div class="painel" id="painel">
<div class="topo"><b>{nome}</b><button onclick="pMin()" id="p_min" title="Mostrar ou esconder">▾ esconder</button></div>
<div id="p_corpo">
<div class="chips">
<button class="chip on" id="ch_q" onclick="chCamada('q')"><i style="background:#ffd400"></i><span id="n_q">…</span> quadras</button>
<button class="chip on" id="ch_l" onclick="chCamada('l')"><i style="background:#39f"></i><span id="n_l">…</span> lotes</button>
<button class="chip on" id="ch_c" onclick="chCamada('c')"><i class="bo" style="background:#fff"></i><span id="n_c">…</span> matrículas</button>
<button class="chip filtro" id="ch_f" onclick="chFiltro('f')"><i class="bo" style="background:#0f0"></i><span id="n_f">…</span> com foto</button>
<button class="chip filtro" id="ch_s" onclick="chFiltro('s')"><i style="background:#b00020"></i><span id="n_s">…</span> quadras sem lote</button>
</div>
<div id="p_info" class="pinfo">Toque em "com foto" ou "sem lote" para ver só esses no mapa.</div>
<div id="p_lista"></div>
<details class="des"><summary>Desenhar quadra ou lote</summary>
{desenho}
</details>
</div></div>
'''

JS_NOVO = r'''var API="__API__";
var ESRI="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}";
var MT="https://api.maptiler.com/tiles/satellite-v2/{z}/{x}/{y}.jpg?key=ZRmaSl8EvXhbh52Ukh4L";
// 12/12: desenho em canvas (bem mais rápido no celular) e só UMA camada de satélite; a do Esri entra só se a do MapTiler falhar
var mapa=L.map("mapa",{preferCanvas:true});
var topo=L.tileLayer(MT,{maxZoom:22,maxNativeZoom:20,attribution:"MapTiler · Esri"}), reserva=false;
topo.on("tileerror",function(e){if(e.tile)e.tile.style.display="none";
  if(!reserva){reserva=true;
    L.tileLayer(ESRI,{maxZoom:22,maxNativeZoom:16}).addTo(mapa).bringToBack();
    var esri=L.tileLayer(ESRI,{maxZoom:22,maxNativeZoom:17});esri.on("tileerror",function(ev){if(ev.tile)ev.tile.style.display="none"});esri.addTo(mapa);topo.bringToFront();}});
topo.addTo(mapa);
function gm(ll){return "https://www.google.com/maps/search/?api=1&query="+ll.lat.toFixed(6)+","+ll.lng.toFixed(6)}
function esc(v){return String(v==null?"":v).replace(/[&<>"']/g,function(x){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[x]})}
var quadra=L.geoJSON(D.quadra,{style:function(f){return f.properties.semlote?{color:"#b00020",weight:3,fillOpacity:.3}:{color:"#ffd400",weight:2,fillOpacity:0}},
 onEachFeature:function(f,l){l.bindPopup("Quadra "+esc(f.properties.rot||"?")+(f.properties.semlote?" — <b>sem lote desenhado</b>":""))}}).addTo(mapa);
var semLote=L.geoJSON({type:"FeatureCollection",features:D.quadra.features.filter(function(f){return f.properties.semlote})},
 {style:{color:"#b00020",weight:4,fillColor:"#b00020",fillOpacity:.35},onEachFeature:function(f,l){l.bindPopup("Quadra "+esc(f.properties.rot||"?")+" — <b>sem lote desenhado</b>")}});
var lotes=L.geoJSON(D.lotes,{style:{color:"#39f",weight:1}}).addTo(mapa);
var cons=L.geoJSON(D.cons,{pointToLayer:function(f,ll){return L.circleMarker(ll,{radius:3,color:"#000",weight:1,fillColor:"#fff",fillOpacity:1}).bindPopup("<div class=lpop>Matrícula do cadastro (a confirmar)<br><a target=_blank rel=noopener href='"+gm(ll)+"'>📍 Google Maps</a></div>")}}).addTo(mapa);
var foto=L.layerGroup().addTo(mapa), FOTOS={};
function popFoto(p){return "<div class=lpop><b>Matrícula "+esc(p.m)+"</b>"+(p.quem?"<br>"+esc(p.quem):"")+(p.quando?" · "+esc(String(p.quando).slice(0,10).split("-").reverse().join("/")):"")+
  "<br>"+(p.foto?"<a target=_blank rel=noopener href='"+esc(p.foto)+"'>🏠 Foto da fachada</a>":"")+"<a target=_blank rel=noopener href='"+gm(L.latLng(p.lat,p.lng))+"'>📍 Google Maps</a></div>"}
function desenhaFotos(){foto.clearLayers();Object.keys(FOTOS).forEach(function(m){var p=FOTOS[m];
  p.mk=L.circleMarker([p.lat,p.lng],{radius:6,color:"#060",weight:2,fillColor:"#0f0",fillOpacity:1}).bindPopup(popFoto(p)).addTo(foto)});
  document.getElementById("n_f").textContent=Object.keys(FOTOS).length; if(filtro==="f")listaFotos();}
(D.foto&&D.foto.features||[]).forEach(function(f){var c=f.geometry.coordinates,m=String(f.properties.matricula||"");if(m)FOTOS[m]={m:m,lat:c[1],lng:c[0],quem:"base do mapa",quando:"",foto:""}});
var LIM=quadra.getBounds().pad(0.6);
mapa.fitBounds(quadra.getBounds(),{padding:[20,20]});
document.getElementById("n_q").textContent=D.quadra.features.length;
document.getElementById("n_s").textContent=semLote.getLayers().length;
document.getElementById("n_l").textContent=(D.lotes.features||[]).length;
document.getElementById("n_c").textContent=(D.cons.features||[]).length;
desenhaFotos();
var CAM={q:quadra,l:lotes,c:cons}, filtro="";
function chCamada(k){var b=document.getElementById("ch_"+k),cam=CAM[k],on=!b.classList.contains("on");b.classList.toggle("on",on);
  if(filtro&&k==="q")return; on?mapa.addLayer(cam):mapa.removeLayer(cam)}
function mostrarTudo(){filtro="";["f","s"].forEach(function(k){document.getElementById("ch_"+k).classList.remove("on")});
  mapa.removeLayer(semLote);["q","l","c"].forEach(function(k){document.getElementById("ch_"+k).classList.contains("on")?mapa.addLayer(CAM[k]):mapa.removeLayer(CAM[k])});
  mapa.addLayer(foto);document.getElementById("p_lista").innerHTML="";
  document.getElementById("p_info").innerHTML='Toque em "com foto" ou "sem lote" para ver só esses no mapa.'}
function chFiltro(k){if(filtro===k){mostrarTudo();return}mostrarTudo();filtro=k;document.getElementById("ch_"+k).classList.add("on");
  mapa.removeLayer(cons);
  if(k==="s"){mapa.removeLayer(quadra);mapa.removeLayer(foto);semLote.addTo(mapa);var n=semLote.getLayers().length;
    document.getElementById("p_info").innerHTML=n?"Só as <b>"+n+" quadras sem lote</b> (em vermelho). <a href='#' onclick='mostrarTudo();return false'>Mostrar tudo</a>":"Nenhuma quadra sem lote. <a href='#' onclick='mostrarTudo();return false'>Mostrar tudo</a>";
    if(n)mapa.fitBounds(semLote.getBounds(),{padding:[30,30]});
    document.getElementById("p_lista").innerHTML=semLote.getLayers().map(function(l,i){return "<div><span>Quadra "+esc(l.feature.properties.rot||"?")+"</span><button onclick='irQuadra("+i+")'>Ver</button></div>"}).join("")}
  else{mapa.addLayer(foto);listaFotos();var ms=Object.keys(FOTOS);if(ms.length)mapa.fitBounds(L.latLngBounds(ms.map(function(m){return[FOTOS[m].lat,FOTOS[m].lng]})),{padding:[30,30],maxZoom:18})}
  if(window.innerWidth<600)setTimeout(function(){document.getElementById("p_lista").scrollIntoView({block:"nearest"})},50)}
function listaFotos(){var ms=Object.keys(FOTOS).sort(function(a,b){return String(FOTOS[b].quando).localeCompare(String(FOTOS[a].quando))});
  document.getElementById("p_info").innerHTML=ms.length?"Só as <b>"+ms.length+" matrículas com foto da fachada</b> (verdes), as mais novas primeiro. <a href='#' onclick='mostrarTudo();return false'>Mostrar tudo</a>":"Ainda não há matrícula com foto aqui. <a href='#' onclick='mostrarTudo();return false'>Mostrar tudo</a>";
  document.getElementById("p_lista").innerHTML=ms.slice(0,400).map(function(m){return "<div><span>"+esc(m)+(FOTOS[m].foto?" 🏠":"")+"</span><button onclick=\"irFoto('"+esc(m)+"')\">Ver</button></div>"}).join("")}
function irQuadra(i){var l=semLote.getLayers()[i];if(!l)return;mapa.fitBounds(l.getBounds(),{maxZoom:19});l.openPopup();if(window.innerWidth<600)pMin(true)}
function irFoto(m){var p=FOTOS[m];if(!p||!p.mk)return;mapa.setView([p.lat,p.lng],19);p.mk.openPopup();if(window.innerWidth<600)pMin(true)}
function pMin(forcar){var p=document.getElementById("painel"),min=forcar===true?true:!p.classList.contains("min");p.classList.toggle("min",min);document.getElementById("p_min").textContent=min?"▸ legenda":"▾ esconder"}
if(window.innerWidth<600&&window.innerHeight<900){/* celular: começa aberto, mas fecha ao tocar no mapa */mapa.on("movestart",function(){if(!filtro)pMin(true)})}
// 12/12: matrículas com foto da fachada que a equipe mandou pelo painel aparecem na hora (abas LocalizacaoMatricula e BaseLocalizacao)
function coord(v){var s=String(v||"").replace(/\s+/g," "),m=s.match(/[@=](-?\d{1,2}\.\d{3,}),\s*(-?\d{1,3}\.\d{3,})/)||s.match(/(-?\d{1,2}[.,]\d{3,})\s*[,; ]\s*(-?\d{1,3}[.,]\d{3,})/);
  if(!m)return null;var lat=parseFloat(m[1].replace(",",".")),lng=parseFloat(m[2].replace(",","."));return isNaN(lat)||isNaN(lng)?null:[lat,lng]}
function juntaFotos(rl,rb){var achou=0;
  (rb||[]).slice(1).forEach(function(l){var m=String(l[0]||"").replace(/^'/,"").trim(),c=coord(l[1]),f=String(l[4]||"").trim();
    if(!/^\d{5,}$/.test(m)||!c||!/^https?:/i.test(f)||!LIM.contains(c))return;
    var q=String(l[3]||"");if(FOTOS[m]&&FOTOS[m].quando>q)return;FOTOS[m]={m:m,lat:c[0],lng:c[1],quem:String(l[2]||"").replace(/^(confirmada|campo)\s*/i,"confirmada por "),quando:q,foto:f};achou++});
  (rl||[]).slice(1).forEach(function(l){var m=String(l[0]||"").replace(/^'/,"").trim(),c=coord(l[1]),f=String(l[6]||"").trim();
    if(!/^\d{5,}$/.test(m)||!c||!/^https?:/i.test(f)||!LIM.contains(c))return;
    var q=String(l[2]||"");if(FOTOS[m]&&FOTOS[m].quando>q)return;FOTOS[m]={m:m,lat:c[0],lng:c[1],quem:"enviada por "+String(l[3]||""),quando:q,foto:f};achou++});
  return achou}
(function(){var chave="mapaFotos_"+location.pathname.split("/").pop();
  try{var c=JSON.parse(localStorage.getItem(chave)||"null");if(c&&c.rl){juntaFotos(c.rl,c.rb);desenhaFotos()}}catch(e){}
  var login=null;try{login=JSON.parse(localStorage.getItem("painelLogin")||"null")}catch(e){}
  if(!login||!login.usuario||navigator.onLine===false){document.getElementById("p_info").innerHTML+=login?"":" <br><span style='color:#b45309'>Entre no painel para ver as fotos mais novas.</span>";return}
  var pede=function(aba){return fetch(API,{method:"POST",headers:{"Content-Type":"text/plain"},body:JSON.stringify({acao:"listar",usuario:login.usuario,senha:login.senha,aba:aba})}).then(function(r){return r.json()}).then(function(r){return r&&r.dados?r.dados:null}).catch(function(){return null})};
  Promise.all([pede("LocalizacaoMatricula"),pede("BaseLocalizacao")]).then(function(x){if(!x[0]&&!x[1])return;juntaFotos(x[0],x[1]);desenhaFotos();
    try{var so=function(d,ic,ifo){return(d||[]).filter(function(l,i){return i===0||(String(l[ifo]||"").indexOf("http")===0&&coord(l[ic])&&LIM.contains(coord(l[ic])))})};
      localStorage.setItem(chave,JSON.stringify({em:new Date().toISOString(),rl:so(x[0],1,6),rb:so(x[1],1,4)}))}catch(e){}})})();
'''

JS_OLD_START = 'var U="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}";'
JS_OLD_END = 'liga("cq",quadra);liga("cl",lotes);liga("cc",cons);liga("cf",foto);\n'

for f in sorted(glob.glob('mapa-*.html')):
    t = open(f, encoding='utf8').read()
    assert t.count(CSS_OLD) == 1, f
    t = t.replace(CSS_OLD, CSS_NEW)
    a = t.index('<div class="painel">'); b = t.index('<script>/* @preserve', a)
    velho = t[a:b]
    nome = re.search(r'<b style="font-size:15px">([^<]+)</b>', velho).group(1)
    d0 = velho.index('<div style="margin:6px 0">'); d1 = velho.index('<div id="d_status"'); d2 = velho.index('</div>', d1) + 6
    desenho = velho[d0:d2]
    t = t[:a] + novo_painel(nome, desenho) + t[b:]
    s0 = t.index(JS_OLD_START); s1 = t.index(JS_OLD_END, s0) + len(JS_OLD_END)
    t = t[:s0] + JS_NOVO.replace('__API__', API) + t[s1:]
    t = t.replace("dStatus('Arquivo baixado. Me mande ele aqui no chat.');", "dStatus('Arquivo baixado. Me mande ele aqui no chat.');")
    open(f, 'w', encoding='utf8').write(t)
    print('ok', f, nome)
