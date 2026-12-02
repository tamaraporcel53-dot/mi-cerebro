# 2026-12-02: el test capilar recomienda productos de toda la tienda (pedido de Juli y Ro según Tamy), no solo ampollas.
# Cada recomendación sale de lo que dice la descripción del fabricante de cada producto. Correr una sola vez.
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p = 'beautystore/index.html'
s = open(p, encoding='utf-8', newline='').read()


def r(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)


# 1) Opciones del test
i = s.index('<button type="button" data-r="argan">')
j = s.index('</div>', i)
s = s[:i] + '''<button type="button" data-r="seco"><i>🏜️</i>Seco y opaco, sin brillo</button>
          <button type="button" data-r="aspero"><i>🍂</i>Áspero, débil y sin vida</button>
          <button type="button" data-r="frizz"><i>🌪️</i>Con frizz, rebelde</button>
          <button type="button" data-r="puntas"><i>✂️</i>Con puntas abiertas</button>
          <button type="button" data-r="color"><i>🎨</i>Teñido o con decoloración</button>
          <button type="button" data-r="quebradizo"><i>💔</i>Quebradizo, se corta fácil</button>
          <button type="button" data-r="rulos"><i>🌀</i>Con rulos u ondas</button>
        ''' + s[j:]

# 2) Caja de resultado: lista de productos
r('''<span class="gota" id="r-gota"></span>
          <div class="txt">''', '''<div class="txt">''')
r('''<button type="button" class="btn btn-negro btn-sm" id="r-add">Agregar al pedido</button>''',
  '''<ul class="r-lista" id="r-lista"></ul>
          <button type="button" class="btn btn-negro btn-sm" id="r-add">Agregar todo al pedido</button>''')
r('.resultado .txt{flex:1;min-width:180px}', '''.resultado .txt{flex:1 1 100%}
.r-lista{list-style:none;margin:0;padding:0;width:100%;display:grid;gap:10px}
.r-lista li{display:flex;align-items:center;gap:12px;border-top:1px solid #ece6dc;padding-top:10px}
.r-lista img{width:48px;height:48px;object-fit:cover;border-radius:10px;flex:none;background:#f4f0ea}
.r-lista span{flex:1;font-size:14.5px;line-height:1.3}.r-lista small{display:block;color:var(--gris);font-size:13.5px}
.r-lista button{flex:none;min-height:40px;padding:0 14px;border-radius:999px;border:1.5px solid var(--negro);background:none;cursor:pointer;font-size:13.5px}''')

# 3) Guardar la foto de cada producto (para mostrarla en el resultado)
r('if(!p.agotado)CAT[p.nombre]={precio:p.precio,mayor:p.mayor}', 'if(!p.agotado)CAT[p.nombre]={precio:p.precio,mayor:p.mayor,foto:p.foto}')

# 4) Qué recomienda cada opción
i = s.index('  var AMPOLLAS={')
j = s.index('};', i) + 2
s = s[:i] + '''  var TEST={
    seco:{n:"Hidratación profunda",d:"Línea Argán y tratamientos que aportan hidratación, nutrición y brillo.",p:["Shampoo Mythical Argán 260 ml","Acondicionador Mythical Argán 260 ml","Máscara Mythical Argán 250 ml","Máscara Almendras 270 g","Tratamiento Acondicionador Equave 2 Phase 250 ml"]},
    aspero:{n:"Vitalidad y suavidad",d:"Línea Caviar, para cabellos débiles, opacos y ásperos.",p:["Máscara Caviar Hidro-Nutritiva 250 ml","Ampolla Caviar Hidro-Nutritiva 15 ml","Crema de Peinar Caviar Multi-Acción 230 ml","Ampolla Complejo Nutritivo Instantáneo 15 ml"]},
    frizz:{n:"Frizz bajo control",d:"Kill Frizz: hidrata, repara la cutícula y controla el frizz.",p:["Shampoo Kill Frizz 230 ml","Máscara Kill Frizz 250 ml","Spray Kill Frizz 120 ml","Sérum Lisso Look Lovely Color 100 ml"]},
    puntas:{n:"Puntas reparadas",d:"Repara las puntas dañadas y ayuda a cerrar la cutícula.",p:["Sérum Reparador de Puntas Semillas de Lino 30 ml","Ampolla Semillas de Lino 15 ml"]},
    color:{n:"Cuidado del color",d:"Colormaster: limpia respetando el color, sella la cutícula y ayuda a fijarlo.",p:["Shampoo Cremoso Neutro Colormaster 1000 ml","Acondicionador Cremoso Ácido Colormaster 1000 ml","Máscara Extra Ácida Colormaster 270 g","Ampolla Semillas de Lino 15 ml"]},
    quebradizo:{n:"Reparación con keratina",d:"Repara y fortalece la fibra capilar dañada y quebradiza.",p:["Shampoo Keratina 230 ml","Acondicionador Keratina 230 ml","Máscara Keratina 270 g","Ampolla Keratina 15 ml","Ampolla Complejo Nutritivo Instantáneo 15 ml"]},
    rulos:{n:"Rulos definidos",d:"Define y controla rulos, rizos y ondas, sin frizz.",p:["Crema de Peinar Caviar Rulos 230 ml"]}
  };''' + s[j:]

# 5) Lógica del test
i = s.index('  /* Test de ampollas */')
j = s.index('  cargarPlanilla();\n})();')
s = s[:i] + '''  /* Test capilar: recomienda productos de la planilla (los que no están, no se muestran) */
  var actual=null;
  function enTienda(nombre){var q=slug(nombre),ks=Object.keys(CAT);for(var i=0;i<ks.length;i++){if(slug(ks[i])===q)return ks[i]}return null}
  function recomendados(k){return TEST[k].p.map(enTienda).filter(Boolean)}
  function ocultarTest(){$$("#opc button").forEach(function(x){x.hidden=!recomendados(x.getAttribute("data-r")).length})}
  $("#opc").addEventListener("click",function(e){
    var b=e.target.closest("button");if(!b)return;
    $$("#opc button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});
    actual=b.getAttribute("data-r");var t=TEST[actual],ls=recomendados(actual),ul=$("#r-lista");
    $("#r-nombre").textContent=t.n;$("#r-desc").textContent=ls.length?t.d:"Escribinos por WhatsApp y te asesoramos.";
    ul.innerHTML="";
    ls.forEach(function(k){var li=document.createElement("li"),c=CAT[k];
      li.innerHTML='<img alt="" loading="lazy"><span></span><button type="button">Agregar</button>';
      var im=li.querySelector("img");if(c.foto)im.src=c.foto;else im.hidden=true;
      var sp=li.querySelector("span");sp.textContent=k;var sm=document.createElement("small");sm.textContent=c.precio!=null?plata(c.precio):"Consultá precio";sp.appendChild(sm);
      li.querySelector("button").addEventListener("click",function(){agregar(k);this.textContent="✓ Agregado"});
      ul.appendChild(li)});
    $("#r-add").hidden=ls.length<2;$("#r-add").textContent="Agregar todo al pedido";
    $("#resultado").hidden=false;
  });
  $("#r-add").addEventListener("click",function(){if(!actual)return;recomendados(actual).forEach(agregar);$$("#r-lista button").forEach(function(x){x.textContent="✓ Agregado"});this.textContent="✓ Agregados"});
''' + s[j:]

open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
