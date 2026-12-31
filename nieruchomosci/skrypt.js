(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),spok=matchMedia('(prefers-reduced-motion:reduce)');
let stop=spok.matches;const V=$$('.film video'),wid=new Map;
const graj=()=>{const limit=innerWidth<761?1:2,wybrane=new Set([...wid].filter(([,r])=>r>=.15).sort((a,b)=>b[1]-a[1]).slice(0,limit).map(([v])=>v));V.forEach(v=>{if(stop||document.hidden||!wybrane.has(v))return v.pause();if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('gra')).catch(()=>{})})};
const io=new IntersectionObserver(E=>{E.forEach(e=>wid.set(e.target,e.isIntersecting?e.intersectionRatio:0));graj()},{threshold:[0,.15,.5,.85]});V.forEach(v=>io.observe(v));document.addEventListener('visibilitychange',graj);

const bs=$('.filmy-stop'),opis=()=>bs.textContent=stop?'Włącz filmy':'Zatrzymaj filmy';opis();bs.onclick=()=>{stop=!stop;opis();graj()};
// powiekszenie
const lb=$('.lb'),gb=$$('[data-foto]');let gi=0;
const foto=i=>{gi=(i+gb.length)%gb.length;const b=gb[gi],im=$('img',lb);im.src=b.dataset.foto;im.alt=b.dataset.t;$('p',lb).textContent=b.dataset.t+', '+(gi+1)+' z '+gb.length};
lb.onclick=e=>{const o=e.target.dataset.o;if(e.target==lb||o==='0')lb.close();else if(o)foto(gi+Number(o))};
lb.onkeydown=e=>{if(e.key=='ArrowRight')foto(gi+1);if(e.key=='ArrowLeft')foto(gi-1)};
// beben galerii 3D
const gs=$('.ga-s'),be=$('.ga-b');let kat=0,cel=0,ruch=0,px=0,cg=false,wg=false,pauza=0;
let ostKat=1e9;const kb=()=>{if(Math.abs(kat-ostKat)<.04)return;ostKat=kat;be.style.setProperty('--o',kat+'deg');gb.forEach((b,i)=>{const f=Math.cos((kat+i*45)*Math.PI/180);b.style.setProperty('--j',(.42+.58*cl((f+.3)/1.3)).toFixed(3));b.style.setProperty('--e',f>.93?1:0);b.style.pointerEvents=f>.25?'':'none'})};
const na=i=>{let d=(-i*45-cel)%360;if(d>180)d-=360;if(d<-180)d+=360;cel+=d;pauza=performance.now()+4000};
gs.onpointerdown=e=>{cg=true;ruch=0;px=e.clientX};
addEventListener('pointermove',e=>{if(!cg)return;const d=e.clientX-px;px=e.clientX;ruch+=Math.abs(d);cel+=d*.32;pauza=performance.now()+2500});
['pointerup','pointercancel'].forEach(n=>addEventListener(n,()=>{if(!cg)return;cg=false;if(ruch>6)cel=Math.round(cel/45)*45}));
$$('[data-kr]').forEach(b=>b.onclick=()=>{cel=Math.round(cel/45)*45+45*Number(b.dataset.kr);pauza=performance.now()+4000});
new IntersectionObserver(([e])=>wg=e.isIntersecting).observe(gs);kb();
const kr=()=>{if(wg&&!document.hidden){if(!stop&&!cg&&performance.now()>pauza&&!lb.open)cel-=.09;kat+=(cel-kat)*(spok.matches?1:.12);kb()}requestAnimationFrame(kr)};kr();
gb.forEach((b,i)=>{b.onclick=()=>{if(ruch>6)return;foto(i);lb.showModal()};b.onfocus=()=>{if(b.matches(':focus-visible'))na(i)}});
// naglowek
const pas=$('.pasek'),sek=$$('main>[data-ton],footer');
// hero 3D
const nh=$('.nh'),tel=$('.nh .t3-o'),fo=$$('.nh .t3-f'),ek=$('.nh .t3-e');let mx=0,my=0,sx=0,sy=0,sp=-1;
const P=[[-.96,-.62,-40,26,-6],[.96,-.7,-70,-24,5],[-1,.5,40,22,5],[.98,.56,40,-22,-5],[-.62,-.02,70,24,3],[.7,.0,60,-24,-4]];
let nhW=0,nhH=1,telH=0,scW=0,scH=0,fw=0,fh=0;const mierz=()=>{nhW=nh.offsetTop;nhH=Math.max(1,nh.offsetHeight-innerHeight);telH=tel.offsetHeight;const sc=tel.parentNode;scW=sc.clientWidth;scH=sc.clientHeight;fw=fo[0].offsetWidth;fh=fo[0].offsetHeight};mierz();addEventListener('resize',()=>{mierz();if(spok.matches)rys()},{passive:true});
const rys=()=>{const p=spok.matches?0:cl((scrollY-nhW)/nhH);sx+=(mx-sx)*.08;sy+=(my-sy)*.08;if(sp<0)sp=p;sp+=(p-sp)*.16;const h=telH,X=Math.min(h*.62,Math.max(0,scW/2-fw*.62)),Y=Math.max(0,scH/2-fh*.56);
let bl=0;fo.forEach((f,i)=>{const a=cl((sp-.05-i*.075)/.3),q=a*a*(3-2*a),[x,y,z,ry,rz]=P[i],t=performance.now()/1e3+i*1.7,b=spok.matches?0:Math.sin(t*.8)*8*(1-q),luk=Math.sin(q*Math.PI)*140;
f.style.transform='translate3d('+x*X*(1-q)+'px,'+(y*Y*(1-q)+b)+'px,'+(z*(1-q)+luk+q*20)+'px) rotateY('+(ry*(1-q)+sx*6)+'deg) rotateZ('+rz*(1-q)+'deg) scale('+(1-q*.25)+')';f.style.opacity=1-cl((q-.86)/.14);bl=Math.max(bl,q>.86&&q<1?Math.sin((q-.86)/.14*Math.PI)*.22:0)});ek.style.setProperty('--bl',bl.toFixed(3));
tel.style.transform='rotateY('+(-22+sp*30+sx*9)+'deg) rotateX('+(7-sp*5-sy*6)+'deg) scale('+(.9+sp*.16)+')'};
addEventListener('pointermove',e=>{if(e.pointerType=='mouse'){mx=e.clientX/innerWidth*2-1;my=e.clientY/innerHeight*2-1}},{passive:true});
let widz=true;new IntersectionObserver(([e])=>widz=e.isIntersecting).observe(nh);
const ton=()=>{const s=sek.find(s=>{const r=s.getBoundingClientRect();return r.top<=44&&r.bottom>44});if(s)pas.dataset.ton=s.dataset.ton};
const petla=()=>{if(widz&&!document.hidden)rys();requestAnimationFrame(petla)};rys();if(spok.matches)addEventListener('resize',rys);else petla();
addEventListener('scroll',ton,{passive:true});ton();
// karty filmow: przechyl
$$('.nf-w').forEach(w=>{w.onpointermove=e=>{if(e.pointerType!='mouse'||spok.matches)return;const r=w.getBoundingClientRect();w.style.setProperty('--ry',((e.clientX-r.left)/r.width-.5)*16+'deg');w.style.setProperty('--rx',(.5-(e.clientY-r.top)/r.height)*10+'deg')};w.onpointerleave=()=>{w.style.removeProperty('--ry');w.style.removeProperty('--rx')}});
const su=$('.su-o'),ri=$('.su-o input');ri.oninput=()=>su.style.setProperty('--s',ri.value+'%');
const me=$('.menu');$('.menu-otworz').onclick=()=>me.showModal();$('.menu-zamknij').onclick=()=>me.close();me.onclick=e=>{if(e.target==me||e.target.closest('a'))me.close()};
$$('[data-dzwiek]').forEach(b=>{const v=b.closest('article').querySelector('video');b.onclick=()=>{const wl=v.muted;V.forEach(x=>{if(x!==v)x.muted=true});$$('[data-dzwiek]').forEach(x=>{x.textContent='Włącz dźwięk';x.setAttribute('aria-pressed','false')});v.muted=!wl;if(wl){stop=false;opis();if(!v.src)v.src=v.dataset.src;v.currentTime=0;v.play().then(()=>v.classList.add('gra')).catch(()=>{});b.textContent='Wycisz';b.setAttribute('aria-pressed','true')}}});
const F=$('.form'),wyb=n=>{const r=F.querySelector('[name=pakiet][value="'+n+'"]');if(r)r.checked=true};$$('[data-pakiet]').forEach(a=>a.addEventListener('click',()=>wyb(a.dataset.pakiet)));
{const u=new URLSearchParams(location.search).get('pakiet');if(u)wyb(u)}
F.onsubmit=async e=>{e.preventDefault();const l=F.link.value.trim(),bl=$('#blad'),st=$('.form-s'),k=$('.form-k');bl.hidden=!!l;if(!l){F.link.setAttribute('aria-invalid','true');return F.link.focus()}F.link.removeAttribute('aria-invalid');
const m='Dzień dobry, interesuje mnie film ze zdjęć mieszkania.\nWybieram: '+F.pakiet.value+'\nOferta: '+l+(F.opis.value.trim()?'\nDo podkreślenia: '+F.opis.value.trim():'');
if(e.submitter&&e.submitter.value=='mail'){location.href='mailto:kontakt@halofilmpolska.pl?subject='+encodeURIComponent('Nieruchomości: '+F.pakiet.value)+'&body='+encodeURIComponent(m);st.textContent='Otwieramy Twój program pocztowy. Wiadomość czeka na wysłanie.';return}
const w=open('https://ig.me/m/halofilmpolska','_blank');if(w)w.opener=null;try{await navigator.clipboard.writeText(m);st.textContent='Wiadomość skopiowana. Wklej ją w rozmowie z @halofilmpolska.'}catch{st.textContent='Nie udało się skopiować. Zaznacz i skopiuj tekst poniżej:';k.hidden=false;k.value=m;k.select()}};
})();
// style wnetrz w suwaku przed/po
(()=>{const [a,b]=document.querySelectorAll('.su-o img'),B=[...document.querySelectorAll('.su-b button')],O={skandynawski:['przed','po','Pusty pokój z oknem i jasną podłogą','Ten sam pokój umeblowany w stylu skandynawskim'],klasyczny:['klasyczny-przed','klasyczny-po','Pusty pokój z listwami i kinkietami','Ten sam pokój jako klasyczny salon'],loft:['loft-przed','loft-po','Pusty pokój z białymi drzwiami','Ten sam pokój jako gabinet w stylu loft'],japandi:['japandi-przed','japandi-po','Pusty pokój z szafą i lustrem','Ten sam pokój jako sypialnia japandi']};let id=0;
B.forEach(k=>k.onclick=async()=>{const t=++id,[p,q,x,y]=O[k.dataset.styl];B.forEach(z=>z.setAttribute('aria-pressed',z===k));const u=[p,q].map(n=>'/nieruchomosci/'+n+'.webp');await Promise.all(u.map(s=>{const i=new Image;i.src=s;return i.decode().catch(()=>{})}));if(t!==id)return;a.src=u[0];a.alt=x;b.src=u[1];b.alt=y})})();
