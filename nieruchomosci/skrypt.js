(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),spok=matchMedia('(prefers-reduced-motion:reduce)');
let stop=spok.matches;const V=$$('.film video'),wid=new Set;
const graj=v=>{if(stop||!wid.has(v))return v.pause();if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('gra')).catch(()=>{})};
const io=new IntersectionObserver(E=>E.forEach(e=>{e.isIntersecting?wid.add(e.target):wid.delete(e.target);graj(e.target)}),{threshold:.15});V.forEach(v=>io.observe(v));

const bs=$('.filmy-stop'),opis=()=>bs.textContent=stop?'Włącz filmy':'Zatrzymaj filmy';opis();bs.onclick=()=>{stop=!stop;opis();V.forEach(graj)};
// powiekszenie
const lb=$('.lb'),gb=$$('[data-foto]');let gi=0;
const foto=i=>{gi=(i+gb.length)%gb.length;const b=gb[gi],im=$('img',lb);im.src=b.dataset.foto;im.alt=b.dataset.t;$('p',lb).textContent=b.dataset.t+', '+(gi+1)+' z '+gb.length};
lb.onclick=e=>{const o=e.target.dataset.o;if(e.target==lb||o==='0')lb.close();else if(o)foto(gi+Number(o))};
lb.onkeydown=e=>{if(e.key=='ArrowRight')foto(gi+1);if(e.key=='ArrowLeft')foto(gi-1)};
// beben galerii 3D
const gs=$('.ga-s'),be=$('.ga-b');let kat=0,cel=0,ruch=0,px=0,cg=false,wg=false,pauza=0;
const kb=()=>{be.style.setProperty('--o',kat+'deg');gb.forEach((b,i)=>{const f=Math.cos((kat+i*45)*Math.PI/180);b.style.setProperty('--j',(.42+.58*cl((f+.3)/1.3)).toFixed(3));b.style.setProperty('--e',f>.93?1:0);b.style.pointerEvents=f>.25?'':'none'})};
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
const rys=()=>{const p=spok.matches?0:cl(-nh.getBoundingClientRect().top/(nh.offsetHeight-innerHeight));sx+=(mx-sx)*.08;sy+=(my-sy)*.08;if(sp<0)sp=p;sp+=(p-sp)*.16;const h=tel.offsetHeight,sc=tel.parentNode,fw=fo[0].offsetWidth,fh=fo[0].offsetHeight,X=Math.min(h*.62,Math.max(0,sc.clientWidth/2-fw*.62)),Y=Math.max(0,sc.clientHeight/2-fh*.56);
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
const dl=$('.dl'),dv=$('.dl video');$$('[data-film]').forEach(b=>b.onclick=()=>{dv.src=b.dataset.film;dl.showModal();dv.play().catch(()=>{})});$('.dl button').onclick=()=>dl.close();dl.onclick=e=>{if(e.target==dl)dl.close()};dl.onclose=()=>{dv.pause();dv.removeAttribute('src');dv.load()};
const F=$('.form'),wyb=n=>{const r=F.querySelector('[name=pakiet][value="'+n+'"]');if(r)r.checked=true};$$('[data-pakiet]').forEach(a=>a.addEventListener('click',()=>wyb(a.dataset.pakiet)));
{const u=new URLSearchParams(location.search).get('pakiet');if(u)wyb(u)}
F.onsubmit=async e=>{e.preventDefault();const l=F.link.value.trim(),bl=$('#blad'),st=$('.form-s'),k=$('.form-k');bl.hidden=!!l;if(!l){F.link.setAttribute('aria-invalid','true');return F.link.focus()}F.link.removeAttribute('aria-invalid');
const m='Dzień dobry, interesuje mnie film ze zdjęć mieszkania.\nPakiet: '+F.pakiet.value+'\nOferta: '+l+(F.opis.value.trim()?'\nDo podkreślenia: '+F.opis.value.trim():'');
if(e.submitter&&e.submitter.value=='mail'){location.href='mailto:kontakt@halofilmpolska.pl?subject='+encodeURIComponent('Nieruchomości, pakiet '+F.pakiet.value)+'&body='+encodeURIComponent(m);st.textContent='Otwieramy Twój program pocztowy. Wiadomość czeka na wysłanie.';return}
const w=open('https://ig.me/m/halofilmpolska','_blank');if(w)w.opener=null;try{await navigator.clipboard.writeText(m);st.textContent='Wiadomość skopiowana. Wklej ją w rozmowie z @halofilmpolska.'}catch{st.textContent='Nie udało się skopiować. Zaznacz i skopiuj tekst poniżej:';k.hidden=false;k.value=m;k.select()}};
})();