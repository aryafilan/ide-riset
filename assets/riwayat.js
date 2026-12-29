"use strict";
(() => {
  const REPO="https://github.com/aryafilan/ide-riset/blob/main/";
  const KIND={buka:"Gagasan Dibuka",temuan:"Hasil Baru",telaah:"Lolos Telaah",koreksi:"Koreksi",literatur:"Literatur",uji:"Percobaan",tampil:"Tampil di Situs"};
  const KATEX="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/";
  const $=id=>document.getElementById(id);
  const search=$("tl-search"),idea=$("tl-idea"),kind=$("tl-kind"),order=$("tl-order"),box=$("timeline"),count=$("tl-count"),focus=$("tl-focus");
  let ideas=new Map(),entries=[],katex=null;
  const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text)n.textContent=text;if(cls)n.className=cls;return n;};
  const link=(label,href,out)=>{const a=el("a",label,"page-link");a.href=href;if(out){a.target="_blank";a.rel="noopener noreferrer";}return a;};
  // Hanya *miring* dan $rumus$ yang dikenali; semua teks masuk sebagai textContent.
  function rich(node,text) {
    text.split(/(\$[^$]+\$|\*[^*]+\*)/).forEach(part=>{
      if(/^\*[^*]+\*$/.test(part))node.append(el("em",part.slice(1,-1)));
      else if(part)node.append(document.createTextNode(part));
    });
    return node;
  }
  function typeset() {
    const add=(tag,attrs)=>new Promise((ok,fail)=>{const n=document.createElement(tag);Object.assign(n,attrs);n.onload=ok;n.onerror=fail;document.head.append(n);});
    katex=katex||add("link",{rel:"stylesheet",href:KATEX+"katex.min.css"}).then(()=>add("script",{src:KATEX+"katex.min.js"})).then(()=>add("script",{src:KATEX+"contrib/auto-render.min.js"})).catch(()=>null);
    katex.then(()=>{if(window.renderMathInElement)window.renderMathInElement(box,{delimiters:[{left:"$",right:"$",display:false}],throwOnError:false});});
  }
  const norm=s=>s.toLocaleLowerCase("id").normalize("NFKD").replace(/[\u0300-\u036f]/g,"").replace(/[^\p{L}\p{N}]+/gu," ").trim();
  const day=iso=>new Date(iso+"T12:00:00Z").toLocaleDateString("id-ID",{weekday:"long",day:"numeric",month:"long",year:"numeric",timeZone:"UTC"});
  const clock=at=>at.slice(11).replace(":",".");
  const agenda=i=>{const id=i.published.replace(/-A\d+$/,"");return "./#"+(id.startsWith("RS-")?"ide/":"")+id;};
  function item(e) {
    const li=el("li",null,"tl-item");li.dataset.kind=e.kind;
    const time=el("time",clock(e.at));time.dateTime=e.at+"+07:00";
    const body=el("div");
    body.append(rich(el("h3"),e.title),rich(el("p"),e.text));
    const meta=el("div",null,"tl-meta");
    meta.append(el("span",KIND[e.kind],"tl-kind"));
    if(e.stage)meta.append(el("span",e.stage));
    if(idea.value==="all"){
      const b=el("button",ideas.get(e.idea).title);b.type="button";b.title="Tampilkan riwayat gagasan ini saja";
      b.addEventListener("click",()=>{pick(e.idea);window.scrollTo({top:0});idea.focus({preventScroll:true});});
      meta.append(b);
    }
    body.append(meta);li.append(time,body);return li;
  }
  function showFocus() {
    const i=ideas.get(idea.value);focus.hidden=!i;focus.replaceChildren();
    if(!i)return;
    const own=entries.filter(e=>e.idea===i.id),days=new Set(own.map(e=>e.at.slice(0,10))).size;
    const links=el("div",null,"tl-links");
    if(i.published)links.append(link("Baca uraiannya di agenda →",agenda(i)));
    links.append(link("Catatan kerja lengkap ↗",REPO+i.note,true));
    focus.append(el("h2",i.title),el("p",own.length+" catatan dalam "+days+" hari. "+(i.published?"Sudah tampil di agenda.":"Masih diuji dan belum tampil di agenda.")),links);
  }
  function render() {
    const terms=norm(search.value).split(" ").filter(Boolean);
    const shown=entries.filter(e=>(idea.value==="all"||e.idea===idea.value)&&(kind.value==="all"||e.kind===kind.value)&&terms.every(t=>e.hay.includes(t)));
    if(order.value==="new")shown.reverse();
    const groups=new Map();
    shown.forEach(e=>{const k=e.at.slice(0,10);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(e);});
    box.replaceChildren(...[...groups].map(([k,list])=>{
      const s=el("section",null,"tl-day"),h=el("h2",day(k)),ol=el("ol",null,"tl-list");
      h.append(el("span",list.length+" catatan"));list.forEach(e=>ol.append(item(e)));s.append(h,ol);return s;
    }));
    if(!shown.length)box.append(el("p","Tidak ada catatan yang cocok. Coba kata lain atau hapus filter.","notice"));
    count.textContent=shown.length+" dari "+entries.length+" catatan · waktu dalam WIB";
    $("reset").classList.toggle("is-idle",!(terms.length||idea.value!=="all"||kind.value!=="all"));
    showFocus();typeset();
  }
  function pick(id) {
    idea.value=ideas.has(id)?id:"all";
    const hash=idea.value==="all"?"":"#"+idea.value;
    if(location.hash!==hash)history.replaceState(null,"",location.pathname+location.search+hash);
    render();
  }
  idea.addEventListener("change",()=>pick(idea.value));
  search.addEventListener("input",render);kind.addEventListener("change",render);order.addEventListener("change",render);
  $("reset").addEventListener("click",()=>{search.value="";kind.value="all";pick("all");});
  window.addEventListener("hashchange",()=>{if(location.hash!=="#main")pick(location.hash.slice(1));});
  fetch("riwayat.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw new Error("HTTP "+r.status);return r.json();}).then(d=>{
    ideas=new Map(d.ideas.map(i=>[i.id,i]));
    entries=d.entries.map(e=>({...e,hay:norm([e.title,e.text,KIND[e.kind],ideas.get(e.idea).title,ideas.get(e.idea).published||""].join(" "))}));
    d.ideas.forEach(i=>{const o=el("option",i.title);o.value=i.id;idea.append(o);});
    Object.entries(KIND).forEach(([k,v])=>{const o=el("option",v);o.value=k;kind.append(o);});
    $("tl-stat").textContent=d.ideas.length+" gagasan";
    pick(location.hash.slice(1));
  }).catch(()=>{count.textContent="Riwayat gagal dimuat. Coba muat ulang halaman.";});
})();
