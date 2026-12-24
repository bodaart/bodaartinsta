// 보다아트 트로트 옛날 이야기 #2 "전쟁 통에도, 노래는 흘렀어요" — 모션그래픽(AI 장면 없음). 엔진은 tr1.js 그대로, 장면만 바꿈.
// 누런 종이 위 옛 이야기(훅·1953 굳세어라 금순아·1950년대 말 SP→LP·1964 동백 아가씨) → 어두운 화면에서 앨범 매체(LP→카세트→CD→USB, 모두 그림) → 보다아트가 만든 트로트 음반 몽타주 → 끝 화면.
// 실존 가수 얼굴은 그리지 않는다(판 딱지·글자·실제 제작 사진만). 사진은 tr2/ (tr_prep2.py), 종이는 tr1 과 같은 것, 글꼴 Gowun Batang 은 gb/ (저장소엔 안 올림).
// 100 BPM: 박 0.6초, 마디 2.4초. 전체 26.4초(11마디).
const SAND='#D9C6B2', IVORY='#F7F2EB', ROSE='#C4877C', INK='#2A1D13', RED='#9B2F23', BROWN='#6A523B', FPS=30;
const GF='G,GL';
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
const pr=(t,a,b)=>cl((t-a)/(b-a),0,1);
const oe=p=>p>=1?1:1-Math.pow(2,-10*p);
const oc=p=>1-Math.pow(1-p,3);
const io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const ob=p=>{const c=1.5;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const BAR=2.4, B=0.6;
const S={A:2.4,B:7.2,C:12.0,V:16.8,M:19.2,E:21.6,END:26.4};
const IM={m1:[1200,900],m2:[1200,676],m3:[1200,676],m4:[1200,676]};
const NAVY=['#2E4466','#24375A'], WINE=['#8A3442','#6E2734'];
const DIR='tr6';
const hsh=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
function bg(k,sc,dx,dy,op){return `<img class="bg" src="${DIR}/${k}_bg.jpg" style="transform:translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px) scale(${sc.toFixed(3)});opacity:${op.toFixed(2)}">`}
function paper(t){return `<img class="bg" src="${DIR}/paper.jpg" style="transform:scale(${(1.04+t*0.003).toFixed(4)}) translate(${(-t*2).toFixed(1)}px,0)">`}
function card(k,x,y,w,ry,rx,s,op,gl){const [iw,ih]=IM[k], h=Math.round(w*ih/iw);
  const g=gl===undefined?'':`<div class="gl" style="transform:translateX(${((gl-0.5)*2*w*1.6).toFixed(0)}px)"></div>`;
  return `<div class="card" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:rotateY(${ry.toFixed(2)}deg) rotateX(${rx.toFixed(2)}deg) scale(${s.toFixed(3)});opacity:${op.toFixed(2)}"><img src="${DIR}/${k}.jpg">${g}</div>`}
// 키네틱 타이포(o.ff 로 글꼴: 기본 Pretendard, 옛 이야기는 Gowun Batang)
function kt(x,y,str,size,wt,color,t,t0,o={}){ if(t<t0) return ''; const p=oe(pr(t,t0,t0+(o.d||0.6)));
  const ls=(o.ls!==undefined?o.ls:-0.03)*size + (1-p)*size*0.12, dy=(1-p)*115, op=cl(p*3,0,1);
  const exitP=o.exit!==undefined&&t>o.exit?oc(pr(t,o.exit,o.exit+0.3)):0; const ey=-exitP*110, eop=1-exitP;
  return `<div class="mask" style="left:${x}px;top:${y}px;height:${Math.round(size*1.32)}px;line-height:${Math.round(size*1.32)}px;font-size:${size}px;font-weight:${wt};color:${color};opacity:${eop.toFixed(2)};width:${1080-x}px;${o.ff?`font-family:${o.ff};`:''}${o.anchor==='middle'?'width:1080px;left:0;text-align:center;':''}"><div style="transform:translateY(${(dy+ey).toFixed(1)}%);letter-spacing:${ls.toFixed(1)}px;opacity:${op.toFixed(2)}">${esc(str)}</div></div>`}
const _cv=document.createElement('canvas').getContext('2d');
function lw(ch,size,wt,ff){ _cv.font=`${wt} ${size}px ${ff||'P'}`; return _cv.measureText(ch).width+size*0.02; }
function kchars(x,y,str,size,wt,color,t,t0,o={}){ if(t<t0) return ''; let g='', cx=x; const gap=o.gap||0.055, ff=o.ff||'P';
  const exitP=o.exit!==undefined&&t>o.exit?oc(pr(t,o.exit,o.exit+0.3)):0;
  const chars=[...str]; const widths=chars.map(ch=>ch===' '?size*0.3:(/[A-Za-z0-9,.·]/.test(ch)?lw(ch,size,wt,ff):size*(o.cw||0.98)));
  const total=widths.reduce((a,b)=>a+b,0); if(o.anchor==='middle') cx=540-total/2;
  chars.forEach((ch,i)=>{ const p=oe(pr(t,t0+i*gap,t0+i*gap+0.55)); const dy=(1-p)*size*0.9 - exitP*size*0.8, rot=(1-p)*8*(i%2?1:-1), op=cl(p*2.5,0,1)*(1-exitP);
    g+=`<div style="left:${cx.toFixed(1)}px;top:${(size*0.25).toFixed(0)}px;font-size:${size}px;font-weight:${wt};font-family:${ff};color:${color};line-height:1;transform:translateY(${dy.toFixed(1)}px) rotate(${rot.toFixed(2)}deg);opacity:${op.toFixed(2)};letter-spacing:0">${esc(ch)}</div>`; cx+=widths[i]; });
  return `<div class="cmask" style="left:0;top:${y-size*0.25}px;width:1080px;height:${size*1.55}px">`+g+`</div>`}
function sweep(t,t0,d){ if(t<t0||t>t0+d) return ''; const p=io(pr(t,t0,t0+d)); return `<div class="sweep" style="transform:translateX(${(-500+p*2000).toFixed(0)}px) rotate(-20deg)"></div>`}
function flash(t,t0,a,col){ if(t<t0) return ''; const o=a*Math.max(0,1-(t-t0)/0.18); return o<=0?'':`<div class="flash" style="opacity:${o.toFixed(2)};${col?`background:${col}`:''}"></div>`}
function pill(x,y,str,t,t0,fill,color,ff){ if(t<t0) return ''; const p=ob(pr(t,t0,t0+0.5)); return `<div class="pill" style="left:${x}px;top:${y}px;background:${fill};color:${color};${ff?`font-family:${ff};`:''}transform:scale(${p.toFixed(3)});transform-origin:left center;opacity:${cl(p*2,0,1).toFixed(2)}">${esc(str)}</div>`}
function rule(x,y,w,t,t0,col){ if(t<t0) return ''; const p=oe(pr(t,t0,t0+0.6)); return `<div class="rule" style="left:${x}px;top:${y}px;width:${(w*p).toFixed(0)}px;${col?`background:${col}`:''}"></div>`}
function zoom(inner,s,ox,oy){return `<div style="left:0;top:0;width:1080px;height:1920px;transform:scale(${s.toFixed(4)});transform-origin:${ox}px ${oy}px">${inner}</div>`}
// 유성기판: 가운데 cx,cy 지름 D, 딱지 회전 rot(도), 딱지 글자 두 줄
function record(cx,cy,D,rot,l1,l2,op=1,col){ const L=D*0.36;
  return `<div class="rec" style="left:${(cx-D/2).toFixed(1)}px;top:${(cy-D/2).toFixed(1)}px;width:${D}px;height:${D}px;opacity:${op.toFixed(2)}"><div class="tracks"></div>
   <div class="lab" style="${col?`background:radial-gradient(circle,${col[0]} 0 62%,${col[1]} 63% 100%);`:''}left:${((D-L)/2).toFixed(1)}px;top:${((D-L)/2).toFixed(1)}px;width:${L.toFixed(1)}px;height:${L.toFixed(1)}px;transform:rotate(${rot.toFixed(2)}deg)">
    <div class="lring" style="left:${(L*0.06).toFixed(1)}px;top:${(L*0.06).toFixed(1)}px;width:${(L*0.88).toFixed(1)}px;height:${(L*0.88).toFixed(1)}px"></div>
    <div class="lt" style="top:${(L*0.17).toFixed(1)}px;font-size:${(L*(l1.length>4?0.13:0.16)).toFixed(1)}px">${esc(l1)}</div>
    <div class="lt" style="top:${(L*0.64).toFixed(1)}px;font-size:${(L*0.085).toFixed(1)}px;font-weight:400">${esc(l2)}</div>
    <div class="hole" style="left:${(L*0.46).toFixed(1)}px;top:${(L*0.46).toFixed(1)}px;width:${(L*0.08).toFixed(1)}px;height:${(L*0.08).toFixed(1)}px"></div></div>
   <div class="sheen"></div></div>`}
// 톤암: 받침 px,py, 길이 len, 각도 a(0=아래로 곧게, +면 끝이 왼쪽으로)
function arm(px,py,len,a){ return `<div style="left:${px}px;top:${py}px;width:0;height:0;transform:rotate(${a.toFixed(2)}deg)"><div class="armbar" style="left:-7px;top:0;width:14px;height:${len}px"></div><div class="armhead" style="left:-24px;top:${len-12}px;width:48px;height:84px"></div></div><div class="armbase" style="left:${px-48}px;top:${py-48}px;width:96px;height:96px"></div>`}
// 카세트테이프: 가운데 cx,cy, 너비 w, 릴 회전 rot
function cassette(cx,cy,w,rot,sc,tt,sc2){ const h=w*0.63, x=cx-w/2, y=cy-h/2, rw=w*0.155;
  const reel=(rx)=>`<div class="reel" style="left:${(rx-rw/2).toFixed(1)}px;top:${(h*0.405-rw/2).toFixed(1)}px;width:${rw.toFixed(1)}px;height:${rw.toFixed(1)}px;transform:rotate(${rot.toFixed(1)}deg)"></div><div class="hub" style="left:${(rx-rw*0.22).toFixed(1)}px;top:${(h*0.405-rw*0.22).toFixed(1)}px;width:${(rw*0.44).toFixed(1)}px;height:${(rw*0.44).toFixed(1)}px"></div>`;
  return `<div class="cas" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w}px;height:${h.toFixed(1)}px;transform:scale(${sc.toFixed(3)})">
   <div class="clab" style="left:${(w*0.06).toFixed(1)}px;top:${(h*0.07).toFixed(1)}px;width:${(w*0.88).toFixed(1)}px;height:${(h*0.6).toFixed(1)}px">
     <div class="cstripe" style="top:${(h*0.47).toFixed(1)}px;height:${(h*0.09).toFixed(1)}px;${sc2?`background:${sc2}`:''}"></div>
     <div style="left:${(w*0.04).toFixed(1)}px;top:${(h*0.035).toFixed(1)}px;font-size:${(h*0.13).toFixed(1)}px;font-weight:900;color:#2B2520;line-height:1">A</div>
     ${tt?`<div style="left:${(w*0.12).toFixed(1)}px;top:${(h*0.045).toFixed(1)}px;width:${(w*0.7).toFixed(1)}px;text-align:center;font-family:G,GL;font-weight:700;font-size:${(h*0.15).toFixed(1)}px;color:#2B2520;line-height:1.15;white-space:nowrap">${esc(tt)}</div><div style="left:${(w*0.14).toFixed(1)}px;top:${(h*0.235).toFixed(1)}px;width:${(w*0.62).toFixed(1)}px;height:2px;background:rgba(43,37,32,.35)"></div>`:`<div style="left:${(w*0.14).toFixed(1)}px;top:${(h*0.1).toFixed(1)}px;width:${(w*0.62).toFixed(1)}px;height:2px;background:rgba(43,37,32,.35)"></div><div style="left:${(w*0.14).toFixed(1)}px;top:${(h*0.18).toFixed(1)}px;width:${(w*0.62).toFixed(1)}px;height:2px;background:rgba(43,37,32,.35)"></div>`}</div>
   <div class="cwin" style="left:${(w*0.24).toFixed(1)}px;top:${(h*0.31).toFixed(1)}px;width:${(w*0.52).toFixed(1)}px;height:${(h*0.19).toFixed(1)}px"></div>
   ${reel(w*0.3)}${reel(w*0.7)}
   <div class="cbot" style="left:${(w*0.2).toFixed(1)}px;top:${(h*0.75).toFixed(1)}px;width:${(w*0.6).toFixed(1)}px;height:${(h*0.25).toFixed(1)}px"></div></div>`}
// 빨간 도장 글자: 크게 찍혔다가 자리 잡음
function stamp(x,y,str,size,t,t0,rot){ if(t<t0) return ''; const p=pr(t,t0,t0+0.2); const s=1.9-0.9*oc(p), op=cl(p*4,0,1)*0.92;
  return `<div class="stamp" style="left:${x}px;top:${y}px;font-size:${size}px;transform:rotate(${rot}deg) scale(${s.toFixed(3)});opacity:${op.toFixed(2)}">${esc(str)}</div>`}
function strike(x,y,w,t,t0,rot){ if(t<t0) return ''; const p=oc(pr(t,t0,t0+0.35)); return `<div class="strike" style="left:${x}px;top:${y}px;width:${w}px;transform:rotate(${rot}deg) scaleX(${p.toFixed(3)})"></div>`}
// 옛 필름 느낌: 세로 긁힘과 미세한 밝기 떨림
function film(t){ const f=Math.floor(t*FPS), k=Math.floor(f/3); let h='';
  if(hsh(k)>0.45) h+=`<div class="scr" style="left:${(hsh(k+7)*1080).toFixed(0)}px;opacity:${(0.4+hsh(k+3)*0.6).toFixed(2)}"></div>`;
  if(hsh(k+11)>0.8) h+=`<div class="scr" style="left:${(hsh(k+13)*1080).toFixed(0)}px;width:1px;opacity:.6"></div>`;
  h+=`<div style="left:0;top:0;width:1080px;height:1920px;background:#3a2410;opacity:${(0.015+hsh(f)*0.035).toFixed(3)}"></div>`;
  return h+`<div class="vigp"></div>`}
// 딱지 판이 굴러 들어온다: from → to(x), 도착하면 딱지가 똑바로 서고 이후 천천히 돈다
function rollIn(u,from,to,cy,D,l1,l2,col){ const e=oe(pr(u,0,0.95)); const x=from+(to-from)*e; const rot=-(x-to)/(D/2)*57.3 + Math.max(0,u-0.95)*28; return record(x,cy,D,rot,l1,l2,1,col); }
// CD(그림): 무지개빛이 도는 은색 원판 + 판면 글자(돌면 같이 돈다)
function cdisc(cx,cy,D,rot,op,l1,l2){ const txt=l1?`<div style="left:0;top:0;width:100%;height:100%;transform:rotate(${rot.toFixed(1)}deg)"><div style="left:0;top:${(D*0.12).toFixed(1)}px;width:100%;text-align:center;font-family:G,GL;font-weight:700;font-size:${(D*0.085).toFixed(1)}px;color:#2B2520;line-height:1.1;white-space:nowrap">${esc(l1)}</div><div style="left:0;top:${(D*0.76).toFixed(1)}px;width:100%;text-align:center;font-family:G,GL;font-weight:400;font-size:${(D*0.05).toFixed(1)}px;color:#4a3f36;white-space:nowrap">${esc(l2||'')}</div></div>`:'';
  return `<div style="left:${(cx-D/2).toFixed(1)}px;top:${(cy-D/2).toFixed(1)}px;width:${D}px;height:${D}px;border-radius:50%;opacity:${op.toFixed(2)};background:conic-gradient(from ${rot.toFixed(1)}deg,#dfe3ea,#b8c7d9,#f3e7d6,#c9b8e0,#d6e8e3,#e9d3c6,#dfe3ea);box-shadow:0 40px 90px rgba(45,22,0,.45)"><div style="left:${(D*0.33).toFixed(1)}px;top:${(D*0.33).toFixed(1)}px;width:${(D*0.34).toFixed(1)}px;height:${(D*0.34).toFixed(1)}px;border-radius:50%;background:radial-gradient(circle,#E9DFCB 0 30%,#cfd4da 31% 60%,rgba(255,255,255,.35) 61%)"></div><div style="left:0;top:0;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle,rgba(0,0,0,0) 0 96%,rgba(255,255,255,.5) 97%)"></div>${txt}</div>`}
function cdRoll(u,from,to,cy,D,l1,l2){ const e=oe(pr(u,0,0.95)); const x=from+(to-from)*e; const rot=-(x-to)/(D/2)*57.3+Math.max(0,u-0.95)*22; return cdisc(x,cy,D,rot,1,l1,l2); }
// 마이크(그림): 머리(망) + 은색 띠 + 검은 손잡이, 가운데 기준으로 rot 만큼 기울임
function mic(cx,cy,L,rot,op=1){ const hd=L*0.34, hw=L*0.13;
  return `<div style="left:${cx}px;top:${cy}px;width:0;height:0;transform:rotate(${rot.toFixed(2)}deg);opacity:${op.toFixed(2)}">
   <div style="left:${(-hw/2).toFixed(1)}px;top:${(-L*0.5+hd*0.86).toFixed(1)}px;width:${hw.toFixed(1)}px;height:${(L*0.66).toFixed(1)}px;border-radius:${(hw*0.3).toFixed(1)}px ${(hw*0.3).toFixed(1)}px ${(hw*0.5).toFixed(1)}px ${(hw*0.5).toFixed(1)}px;background:linear-gradient(90deg,#141317,#3b3a42 45%,#121115);box-shadow:0 40px 80px rgba(40,20,0,.45);clip-path:polygon(0 0,100% 0,82% 100%,18% 100%)"></div>
   <div style="left:${(-hw*0.62).toFixed(1)}px;top:${(-L*0.5+hd*0.8).toFixed(1)}px;width:${(hw*1.24).toFixed(1)}px;height:${(L*0.06).toFixed(1)}px;border-radius:6px;background:linear-gradient(90deg,#8d8c93,#eeeef2 45%,#8a8990)"></div>
   <div style="left:${(-hd/2).toFixed(1)}px;top:${(-L*0.5).toFixed(1)}px;width:${hd.toFixed(1)}px;height:${hd.toFixed(1)}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.55),rgba(255,255,255,0) 45%),repeating-linear-gradient(45deg,#9a9aa2 0 3px,#3c3c44 3px 7px),repeating-linear-gradient(-45deg,rgba(0,0,0,.25) 0 3px,rgba(0,0,0,0) 3px 7px);box-shadow:0 30px 60px rgba(40,20,0,.4),inset 0 -12px 24px rgba(0,0,0,.45)"></div></div>`}
// 소리 고리: 마이크 머리에서 퍼지는 원
function rings(cx,cy,t,t0,col){ let h=''; for(let k=0;k<3;k++){ const p=((t-t0)*0.9+k/3)%1; if(t<t0) break; const r=120+p*420; h+=`<div style="left:${(cx-r).toFixed(0)}px;top:${(cy-r).toFixed(0)}px;width:${(2*r).toFixed(0)}px;height:${(2*r).toFixed(0)}px;border-radius:50%;border:4px solid ${col};opacity:${((1-p)*0.55).toFixed(2)}"></div>`; } return h; }
// 노래방 화면(그림): 베이지 브라운관 + 파란 화면 + 가사 자리 막대(노란색으로 차오름, 글자 없음)
function crt(cx,cy,w,wipe,op=1){ const h=w*0.78, x=cx-w/2, y=cy-h/2, sx=w*0.09, sy=h*0.1, sw=w*0.82, shh=h*0.72;
  const bar=(yy,ww,p)=>`<div style="left:${((sw-ww)/2).toFixed(1)}px;top:${(shh*yy).toFixed(1)}px;width:${ww.toFixed(1)}px;height:${(shh*0.075).toFixed(1)}px;border-radius:8px;background:rgba(255,255,255,.88)"><div style="left:0;top:0;width:${(ww*p).toFixed(1)}px;height:100%;border-radius:8px;background:#F2C14E"></div></div>`;
  const p1=cl(wipe*2,0,1), p2=cl(wipe*2-1,0,1);
  return `<div style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w}px;height:${h.toFixed(1)}px;border-radius:28px;opacity:${op.toFixed(2)};background:linear-gradient(180deg,#E6DCC8,#C9BBA2);box-shadow:0 50px 100px rgba(45,22,0,.45)">
   <div style="left:${sx.toFixed(1)}px;top:${sy.toFixed(1)}px;width:${sw.toFixed(1)}px;height:${shh.toFixed(1)}px;border-radius:36px;overflow:hidden;background:radial-gradient(ellipse at 50% 40%,#3d6fb8,#1d3c78 70%,#132a58);box-shadow:inset 0 0 40px rgba(0,0,0,.6)">
    <div style="left:${(sw*0.06).toFixed(1)}px;top:${(shh*0.1).toFixed(1)}px;font-size:${(shh*0.09).toFixed(1)}px;font-weight:800;color:#F2C14E;letter-spacing:2px">♪ 노래방</div>
    ${bar(0.52,sw*0.72,p1)}${bar(0.68,sw*0.56,p2)}
    <div style="left:0;top:0;width:100%;height:100%;background:repeating-linear-gradient(180deg,rgba(255,255,255,.05) 0 2px,rgba(0,0,0,0) 2px 5px)"></div></div>
   <div style="left:${(w*0.78).toFixed(1)}px;top:${(h*0.86).toFixed(1)}px;width:${(w*0.035).toFixed(1)}px;height:${(w*0.035).toFixed(1)}px;border-radius:50%;background:#B8452F"></div>
   <div style="left:${(w*0.86).toFixed(1)}px;top:${(h*0.86).toFixed(1)}px;width:${(w*0.035).toFixed(1)}px;height:${(w*0.035).toFixed(1)}px;border-radius:50%;background:#7d7262"></div></div>`}
// 요즘 TV(그림): 얇은 검은 테 + 화면 숫자 + 받침
function tv(cx,cy,w,num,lab,op=1){ const h=w*0.6, x=cx-w/2, y=cy-h/2;
  return `<div style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w}px;height:${h.toFixed(1)}px;border-radius:14px;opacity:${op.toFixed(2)};background:#141317;box-shadow:0 50px 100px rgba(45,22,0,.45)">
   <div style="left:14px;top:14px;width:${(w-28)}px;height:${(h-28).toFixed(1)}px;border-radius:6px;overflow:hidden;background:radial-gradient(ellipse at 30% 30%,#8A3442,#2E1A2A 60%,#16131c)">
    <div style="left:0;top:${(h*0.17).toFixed(1)}px;width:100%;text-align:center;font-size:${(h*0.085).toFixed(1)}px;font-weight:700;color:rgba(247,242,235,.8)">${esc(lab)}</div>
    <div style="left:0;top:${(h*0.3).toFixed(1)}px;width:100%;text-align:center;font-size:${(h*0.36).toFixed(1)}px;font-weight:900;color:#D9C6B2;letter-spacing:-4px;line-height:1">${esc(num)}</div></div>
   <div style="left:${(w*0.44).toFixed(1)}px;top:${h.toFixed(1)}px;width:${(w*0.12).toFixed(1)}px;height:${(h*0.12).toFixed(1)}px;background:linear-gradient(180deg,#2a2930,#121115)"></div>
   <div style="left:${(w*0.32).toFixed(1)}px;top:${(h*1.11).toFixed(1)}px;width:${(w*0.36).toFixed(1)}px;height:${(h*0.035).toFixed(1)}px;border-radius:6px;background:#1c1b21"></div></div>`}
// 휴대폰(그림): 검은 테 + 앨범 그림 + 재생 막대
function phone(cx,cy,h,p,op=1){ const w=h*0.49, x=cx-w/2, y=cy-h/2;
  return `<div style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w.toFixed(1)}px;height:${h}px;border-radius:${(w*0.14).toFixed(1)}px;opacity:${op.toFixed(2)};background:#0f0e12;box-shadow:0 50px 100px rgba(0,0,0,.6);border:3px solid #3a3940">
   <div style="left:${(w*0.06).toFixed(1)}px;top:${(w*0.06).toFixed(1)}px;width:${(w*0.88-6).toFixed(1)}px;height:${(h-w*0.12-6).toFixed(1)}px;border-radius:${(w*0.1).toFixed(1)}px;background:linear-gradient(180deg,#231d24,#141217)">
    <div style="left:${(w*0.1).toFixed(1)}px;top:${(h*0.12).toFixed(1)}px;width:${(w*0.68-6).toFixed(1)}px;height:${(w*0.68-6).toFixed(1)}px;border-radius:12px;background:linear-gradient(135deg,#C4877C,#8A3442)"><div style="left:24%;top:24%;width:52%;height:52%;border-radius:50%;background:radial-gradient(circle,#231d24 0 12%,rgba(255,255,255,.25) 13% 16%,rgba(0,0,0,0) 17%)"></div></div>
    <div style="left:${(w*0.1).toFixed(1)}px;top:${(h*0.62).toFixed(1)}px;width:${(w*0.68-6).toFixed(1)}px;height:6px;border-radius:3px;background:rgba(255,255,255,.25)"><div style="left:0;top:0;width:${(p*100).toFixed(0)}%;height:6px;border-radius:3px;background:#D9C6B2"></div></div>
    <div style="left:${(w*0.44-3-w*0.06).toFixed(1)}px;top:${(h*0.7).toFixed(1)}px;width:0;height:0;border-left:${(w*0.12).toFixed(1)}px solid #F7F2EB;border-top:${(w*0.07).toFixed(1)}px solid transparent;border-bottom:${(w*0.07).toFixed(1)}px solid transparent"></div></div></div>`}
// 실물 앨범(그림): 네모 케이스 + 옆으로 살짝 나온 CD
function albumBox(cx,cy,w,p,op=1){ const out=w*0.28*oe(p);
  return `<div style="left:${(cx-w/2-out/2).toFixed(1)}px;top:${(cy-w/2).toFixed(1)}px;width:${w}px;height:${w}px;opacity:${op.toFixed(2)}">${cdisc(w/2+out,w/2,w*0.92,p*90,1)}
   <div style="left:0;top:0;width:${w}px;height:${w}px;border-radius:10px;background:linear-gradient(135deg,#EDE3D2,#D9C6B2);box-shadow:0 50px 100px rgba(0,0,0,.6)">
    <div style="left:${(w*0.08).toFixed(1)}px;top:${(w*0.08).toFixed(1)}px;width:${(w*0.84).toFixed(1)}px;height:${(w*0.84).toFixed(1)}px;border:3px solid rgba(138,52,66,.55);border-radius:6px"></div>
    <div style="left:0;top:${(w*0.36).toFixed(1)}px;width:100%;text-align:center;font-family:G,GL;font-weight:700;font-size:${(w*0.12).toFixed(1)}px;color:#8A3442;letter-spacing:6px">ALBUM</div>
    <div style="left:0;top:${(w*0.54).toFixed(1)}px;width:100%;text-align:center;font-size:${(w*0.05).toFixed(1)}px;font-weight:600;color:#6A523B;letter-spacing:4px">CD · USB</div></div></div>`}

function usbStick(cx,cy,w,op){ const h=w*0.32; return `<div style="left:${(cx-w/2).toFixed(1)}px;top:${(cy-h/2).toFixed(1)}px;width:${w}px;height:${h.toFixed(1)}px;opacity:${op.toFixed(2)}"><div style="left:${(w*0.28).toFixed(1)}px;top:0;width:${(w*0.72).toFixed(1)}px;height:${h.toFixed(1)}px;border-radius:${(h*0.18).toFixed(1)}px;background:linear-gradient(180deg,#3d3c44,#1c1b21);box-shadow:0 30px 70px rgba(0,0,0,.55)"><div style="left:${(w*0.1).toFixed(1)}px;top:${(h*0.32).toFixed(1)}px;width:${(w*0.48).toFixed(1)}px;height:${(h*0.36).toFixed(1)}px;border-radius:6px;background:${SAND};opacity:.85"></div></div><div style="left:0;top:${(h*0.2).toFixed(1)}px;width:${(w*0.3).toFixed(1)}px;height:${(h*0.6).toFixed(1)}px;border-radius:4px 0 0 4px;background:linear-gradient(180deg,#ececf0,#a6a8af)"><div style="left:${(w*0.06).toFixed(1)}px;top:${(h*0.16).toFixed(1)}px;width:${(w*0.05).toFixed(1)}px;height:${(h*0.12).toFixed(1)}px;background:#55565c"></div><div style="left:${(w*0.16).toFixed(1)}px;top:${(h*0.16).toFixed(1)}px;width:${(w*0.05).toFixed(1)}px;height:${(h*0.12).toFixed(1)}px;background:#55565c"></div></div></div>`}
// 박자에 맞춰 튀는 값: 정해진 순간마다 1 → 0 으로 줄어듦
function pulse(t,times,dec=0.14){ let v=0; for(const x of times){ if(t>=x) v=Math.max(v,Math.exp(-(t-x)/dec)); } return v; }
function beats(a,z,off){ const r=[]; for(let x=a+off;x<z-1e-6;x+=0.6) r.push(x); return r; }
// 북(그림): "쿵" 큰북 정면, "짝" 작은북
function kickDrum(cx,cy,D,p){ const s=1+0.08*p;
  return `<div style="left:${(cx-D/2).toFixed(1)}px;top:${(cy-D/2).toFixed(1)}px;width:${D}px;height:${D}px;border-radius:50%;transform:scale(${s.toFixed(3)});background:radial-gradient(circle,#F2E8D6 0 58%,#E3D6BF 59% 70%,#8A3442 71% 86%,#5e2430 87% 92%,#c9c9cf 93% 96%,#7a7a82 97%);box-shadow:0 40px 90px rgba(45,22,0,.4)">
   <div style="left:0;top:${(D*0.33).toFixed(1)}px;width:100%;text-align:center;font-family:G,GL;font-weight:700;font-size:${(D*0.26).toFixed(1)}px;color:#2B2520;line-height:1">쿵</div></div>`}
function snareDrum(cx,cy,D,p){ const s=1+0.12*p;
  return `<div style="left:${(cx-D/2).toFixed(1)}px;top:${(cy-D/2).toFixed(1)}px;width:${D}px;height:${D}px;border-radius:50%;transform:scale(${s.toFixed(3)});background:radial-gradient(circle,#FBF6EC 0 66%,#d9d9de 67% 78%,#9a9aa2 79% 86%,#e9e9ee 87% 93%,#6e6e76 94%);box-shadow:0 30px 70px rgba(45,22,0,.35)">
   <div style="left:0;top:${(D*0.3).toFixed(1)}px;width:100%;text-align:center;font-family:G,GL;font-weight:700;font-size:${(D*0.3).toFixed(1)}px;color:#9B2F23;line-height:1">짝</div></div>`}
// 건반(그림): 도4~시5 흰 건반 14개 + 검은 건반, 다섯 음(솔 라 시♭ 레 미♭ = 라 시 도 미 파)에 표시
const KEYS5=[{w:4,lab:'라'},{w:5,lab:'시'},{b:5.5,lab:'도'},{w:8,lab:'미'},{b:8.5,lab:'파'}];
function keyboard(cx,cy,W,act,op=1,labels=true){ const kw=W/14, H=kw*4.6, x0=cx-W/2, y0=cy-H/2; let h='';
  for(let i=0;i<14;i++){ const k=KEYS5.findIndex(o=>o.w===i), on=k>=0, a=on?(act[k]||0):0;
    h+=`<div style="left:${(i*kw).toFixed(1)}px;top:0;width:${(kw-3).toFixed(1)}px;height:${H.toFixed(1)}px;border-radius:0 0 10px 10px;background:${on?`rgba(${Math.round(242-50*a)},${Math.round(200-120*a)},${Math.round(150-100*a)},1)`:'#FBF7EF'};box-shadow:inset 0 -10px 0 rgba(0,0,0,.08)"></div>`; }
  const blk=[0.5,1.5,3.5,4.5,5.5,7.5,8.5,10.5,11.5,12.5];
  for(const b of blk){ const k=KEYS5.findIndex(o=>o.b===b), on=k>=0, a=on?(act[k]||0):0;
    h+=`<div style="left:${((b+0.5)*kw-kw*0.32).toFixed(1)}px;top:0;width:${(kw*0.64).toFixed(1)}px;height:${(H*0.6).toFixed(1)}px;border-radius:0 0 6px 6px;background:${on?`rgba(${Math.round(180+20*a)},${Math.round(60+40*(1-a))},${Math.round(50)},1)`:'#1d1b20'}"></div>`; }
  if(labels) KEYS5.forEach((o,k)=>{ const x=o.w!==undefined?(o.w+0.5)*kw:(o.b+0.5)*kw; const a=act[k]||0;
    h+=`<div style="left:${(x-60).toFixed(1)}px;top:${(o.b!==undefined?-kw*2.25:-kw*1.2).toFixed(1)}px;width:120px;text-align:center;font-family:G,GL;font-weight:700;font-size:${(kw*0.72).toFixed(1)}px;color:${a>0.3?'#9B2F23':'#6A523B'};transform:translateY(${(-a*10).toFixed(1)}px)">${o.lab}</div>`; });
  return `<div style="left:${x0.toFixed(1)}px;top:${y0.toFixed(1)}px;width:${W}px;height:${H.toFixed(1)}px;opacity:${op.toFixed(2)};filter:drop-shadow(0 30px 50px rgba(45,22,0,.35))">${h}</div>`}
// 꺾기 선(그림): 평평하게 가다 끝에서 미끄러져 꺾이는 소리 모양, 점이 따라감
function bendLine(cx,cy,W,p,col,op=1){ const H=W*0.42; const pts=[]; const N=60;
  for(let i=0;i<=N;i++){ const x=i/N; let y=0.55; if(x<0.18) y=0.85-0.3*(x/0.18)*(2-x/0.18); else if(x<0.62) y=0.55+0.015*Math.sin(x*60); else if(x<0.74) y=0.55+0.28*Math.sin((x-0.62)/0.12*Math.PI/2); else y=0.83-0.28*Math.min(1,(x-0.74)/0.12)+0.02*Math.sin(x*80)*(x>0.86?1:0);
    pts.push([x*W,y*H]); }
  const n=Math.max(1,Math.round(N*p)); const d=pts.slice(0,n+1).map((q,i)=>(i?'L':'M')+q[0].toFixed(1)+' '+q[1].toFixed(1)).join(' '); const e=pts[n];
  return `<svg width="${W}" height="${H.toFixed(0)}" style="left:${(cx-W/2).toFixed(1)}px;top:${(cy-H/2).toFixed(1)}px;opacity:${op.toFixed(2)};overflow:visible"><line x1="0" y1="${(0.55*H).toFixed(1)}" x2="${W}" y2="${(0.55*H).toFixed(1)}" stroke="${col}" stroke-opacity=".18" stroke-width="3" stroke-dasharray="10 12"/><path d="${d}" fill="none" stroke="${col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${e[0].toFixed(1)}" cy="${e[1].toFixed(1)}" r="20" fill="${col}"/></svg>`}

const KICKS_HOOK=[0.6,1.2,1.8], SNARES_HOOK=[0.9,1.5,2.1];
function scene(t){ let h='';
  if(t<S.A){ // 훅: 판이 돌고 양옆에 "쿵" "짝"이 박자마다 튐
    h+=paper(t);
    const e=oe(pr(t,0,0.5));
    h+=`<div style="left:0;top:0;width:1080px;height:1920px;transform:scale(${(0.9+0.1*e).toFixed(3)});transform-origin:540px 560px;opacity:${e.toFixed(2)}">${record(540,560,620,t*40,'트로트','옛날 이야기 · 여섯',1,WINE)}</div>`;
    const pk=pulse(t,KICKS_HOOK), ps=pulse(t,SNARES_HOOK);
    if(t>0.55) h+=`<div style="left:70px;top:${(860-pk*30).toFixed(0)}px;font-family:G,GL;font-weight:700;font-size:${(150+pk*40).toFixed(0)}px;color:#2B2520;opacity:${(0.35+0.65*pk).toFixed(2)}">쿵</div>`;
    if(t>0.85) h+=`<div style="left:800px;top:${(860-ps*30).toFixed(0)}px;font-family:G,GL;font-weight:700;font-size:${(150+ps*40).toFixed(0)}px;color:#9B2F23;opacity:${(0.35+0.65*ps).toFixed(2)}">짝</div>`;
    h+=kt(0,1140,'트로트 옛날 이야기  ·  여섯',36,600,BROWN,t,0.15,{anchor:'middle',ls:0.12,exit:2.05});
    h+=rule(470,1212,140,t,0.3,RED);
    h+=kchars(0,1270,'트로트는',110,700,INK,t,0.3,{anchor:'middle',ff:GF,exit:2.05});
    h+=kchars(0,1420,'어떻게 만들어질까',104,700,RED,t,0.65,{anchor:'middle',ff:GF,cw:1.0,exit:2.05});
    h+=kt(0,1660,'이름, 박자, 다섯 음, 그리고 꺾기',38,600,BROWN,t,1.25,{anchor:'middle',ls:0,exit:2.05});
    h+=film(t);
    h+=flash(t,0.06,0.45,'#FFF6E4');
    return h;
  }
  if(t<S.B){ const u=t-S.A; // 이름: 서양 춤곡 폭스 트로트
    h+=paper(t);
    h+=rollIn(u,-470,540,620,780,'폭스 트로트','서양 춤곡',NAVY);
    h+=kchars(90,1150,'폭스 트로트',130,700,INK,t,S.A+0.8,{ff:GF,exit:S.A+BAR+0.15});
    h+=kt(90,1350,'서양 춤곡에서 이름을 빌려 왔어요',40,400,BROWN,t,S.A+1.1,{ff:GF,ls:0,exit:S.A+BAR+0.15});
    h+=kt(90,1150,'닮은 건',84,700,INK,t,S.A+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'두 박자뿐',84,700,RED,t,S.A+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.A+BAR+0.8,RED);
    h+=kt(90,1445,'이름만 빌렸을 뿐, 그 밖엔 서로 다른 음악이에요',38,400,BROWN,t,S.A+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.A,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.C){ const u=t-S.B; // 박자: 쿵 짝 두 박자, 그래서 "뽕짝"
    h+=paper(t);
    const e=oe(pr(u,0,0.6));
    const pk=pulse(t,beats(S.B,S.C,0)), ps=pulse(t,beats(S.B,S.C,0.3));
    h+=`<div style="left:0;top:0;width:1080px;height:1920px;opacity:${e.toFixed(2)};transform:translateY(${((1-e)*80).toFixed(0)}px)">${kickDrum(400,640,560,pk)}${snareDrum(820,520,320,ps)}</div>`;
    h+=kchars(90,1150,'쿵 짝 쿵 짝',130,700,INK,t,S.B+0.8,{ff:GF,exit:S.B+BAR+0.15});
    h+=kt(90,1350,'두 박자로 걷듯이 이어지는 리듬',40,400,BROWN,t,S.B+1.1,{ff:GF,ls:0,exit:S.B+BAR+0.15});
    h+=kt(90,1150,'리듬 소리를 따서',84,700,INK,t,S.B+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'뽕짝이라고도 불렀어요',80,700,RED,t,S.B+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.B+BAR+0.8,RED);
    h+=kt(90,1445,'1960년대 말에 생긴, 조금 낮춰 부르는 말이에요',38,400,BROWN,t,S.B+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.B,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.V){ const u=t-S.C; // 다섯 음 → 꺾기
    h+=paper(t);
    if(u<BAR){ const e=oe(pr(u,0,0.6)); const act=[0,1,2,3,4].map(k=>pulse(t,[S.C+0.6+k*0.3,S.C+0.6+(k+5)*0.3,S.C+0.6+(9-k)*0.3],0.22));
      h+=`<div style="left:0;top:0;width:1080px;height:1920px;opacity:${e.toFixed(2)};transform:translateY(${((1-e)*80).toFixed(0)}px)">${keyboard(540,660,940,act)}</div>`; }
    else { const v=u-BAR; const o=oe(pr(v,0,0.4)); h+=bendLine(540,620,860,io(pr(v,0.2,2.2)),'#9B2F23',o);
      h+=`<div style="left:0;top:380px;width:1080px;text-align:center;font-family:G,GL;font-weight:700;font-size:40px;color:#6A523B;opacity:${o.toFixed(2)}">소리의 높낮이</div>`; }
    h+=kchars(90,1150,'라 시 도 미 파',120,700,INK,t,S.C+0.8,{ff:GF,exit:S.C+BAR+0.15});
    h+=kt(90,1350,'다섯 음으로 만드는 단조 가락, 밝은 곡은 도 레 미 솔 라',36,400,BROWN,t,S.C+1.1,{ff:GF,ls:0,exit:S.C+BAR+0.15});
    h+=kt(90,1150,'음을 미끄러지듯 꺾는',80,700,INK,t,S.C+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'꺾기 창법',90,700,RED,t,S.C+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.C+BAR+0.8,RED);
    h+=kt(90,1445,'애절한 맛을 내는 트로트만의 목소리',40,400,BROWN,t,S.C+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.C,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.M){ const u=t-S.V; // 이렇게 트로트가 돼요: 네 가지
    const i=Math.min(3,Math.floor(u/B)), v=u-i*B, lab=['두 박자 쿵짝','다섯 음 가락','꺾는 목소리','사랑 · 이별 · 고향'][i];
    h+=`<div class="glow" style="left:${(-300+u*30).toFixed(0)}px;top:200px"></div><div class="glow" style="left:200px;top:900px;opacity:.6"></div>`;
    const s=1.18-0.18*oe(pr(v,0,0.5)), op=cl(v/0.2,0,1);
    let it='';
    if(i===0) it=kickDrum(420,900,460,pulse(t,beats(S.V,S.V+B,0)))+snareDrum(800,820,280,pulse(t,beats(S.V,S.V+B,0.3)));
    else if(i===1) it=keyboard(540,920,900,[0,1,2,3,4].map(k=>pulse(t,[S.V+B+k*0.1],0.25)),op,false);
    else if(i===2) it=bendLine(540,900,820,cl(v/0.55,0,1),'#D9C6B2',op);
    else it=record(540,900,620,u*50,'사랑 · 이별','고향 이야기',op,WINE);
    h+=zoom(it,s,540,900);
    h+=kt(0,300,'이렇게 트로트가 돼요',50,700,SAND,t,S.V+0.05,{anchor:'middle',ls:0});
    h+=kt(0,1460,lab,84,800,IVORY,t,S.V+i*B+0.03,{anchor:'middle',d:0.35});
    h+=`<div style="left:${(540-4*26+8)}px;top:1640px;width:220px;height:10px">${[0,1,2,3].map(j=>`<div style="left:${j*52}px;top:0;width:36px;height:6px;border-radius:3px;background:${j<=i?SAND:'rgba(255,255,255,.25)'}"></div>`).join('')}</div>`;
    h+=flash(t,S.V+i*B,i===0?0.85:0.5);
    return h;
  }
  if(t<S.E){ const u=t-S.M; // 보다아트가 만든 음반 몽타주
    const i=Math.min(3,Math.floor(u/B)), k=['m1','m2','m3','m4'][i], v=u-i*B, lab=['이기찬 · 카세트 그림 CD','뮤지컬 OST · 3CD 싸바리','뮤지컬 OST · 2단 싸바리','현진영 · 주얼케이스 CD'][i];
    const [iw,ih]=IM[k]; const w=(ih/iw>0.85)?780:900, hh=Math.round(w*ih/iw);
    h+=bg(k,1.15,0,0,1);
    const s=1.22-0.22*oe(pr(v,0,0.5));
    h+=zoom(`<div class="p3">${card(k,540-w/2,900-hh/2,w,(i%2?1:-1)*(5-3*oe(pr(v,0,0.6))),0,1,1,cl(v/0.6,0,1))}</div>`,s,540,900);
    h+=kt(0,300,'보다아트가 만든 음반',46,700,SAND,t,S.M+0.05,{anchor:'middle',ls:0});
    h+=kt(0,1560,lab,50,700,IVORY,t,S.M+i*B+0.05,{anchor:'middle',ls:0,d:0.35});
    h+=`<div style="left:${(540-4*26+8)}px;top:1660px;width:220px;height:10px">${[0,1,2,3].map(j=>`<div style="left:${j*52}px;top:0;width:36px;height:6px;border-radius:3px;background:${j<=i?SAND:'rgba(255,255,255,.25)'}"></div>`).join('')}</div>`;
    h+=flash(t,S.M+i*B,0.55);
    return h;
  }
  { const u=t-S.E; // 끝 화면
    h+=`<div class="glow" style="left:${(-200+u*20).toFixed(0)}px;top:500px"></div><div class="glow" style="left:300px;top:${(1100-u*20).toFixed(0)}px;opacity:.5"></div>`;
    h+=record(540,1960,900,u*30,'트로트','보다아트',0.9,NAVY);
    h+=kchars(0,600,'그 노래들을 음반 한 장에',76,700,IVORY,t,S.E+0.1,{anchor:'middle',gap:0.04});
    h+=kchars(0,760,'보다아트',210,900,SAND,t,S.E+0.55,{anchor:'middle',cw:1.0});
    h+=sweep(t,S.E+1.0,0.7);
    h+=rule(470,1050,140,t,S.E+1.2);
    h+=kt(0,1090,'트로트 CD · USB 음반 제작',50,700,IVORY,t,S.E+1.35,{anchor:'middle',ls:0});
    h+=kt(0,1172,'2007년부터 음반을 만듭니다',36,500,'rgba(247,242,235,.7)',t,S.E+1.5,{anchor:'middle',ls:0});
    h+=pill(386,1290,'bodacd.co.kr',t,S.E+2.0,SAND,'#1A1612');
    h+=kt(0,1388,'프로필 링크로 문의',34,500,'rgba(247,242,235,.6)',t,S.E+2.2,{anchor:'middle',ls:0});
    h+=kt(0,1500,'트로트 옛날 이야기  ·  다음 편에 계속',30,600,'rgba(217,198,178,.75)',t,S.E+2.7,{anchor:'middle',ls:0.06});
    h+=flash(t,S.E,0.5);
    return h;
  }
}
window.render=function(t){ const f=Math.floor(t*FPS);
  const stage=document.getElementById('stage');
  const old=t<S.V;
  stage.innerHTML=scene(t)+(old?'':`<div class="vig"></div>`)+`<div id="grain" style="background-image:url(grain${f%3}.png);${old?'opacity:.35':''}"></div>`;
};
window.EP={dur:S.END};
// 도장 잉크 얼룩 가림(파일로 두면 file:// 에서 마스크가 막혀 글자가 안 보여서 캔버스로 만든다)
(()=>{ const c=document.createElement('canvas'); c.width=900; c.height=360; const g=c.getContext('2d'); g.fillStyle='#fff'; g.fillRect(0,0,900,360);
  g.globalCompositeOperation='destination-out'; let s=7; const rnd=()=>{s=(s*16807)%2147483647; return s/2147483647;};
  for(let i=0;i<2600;i++){ const r=rnd()<0.92?0.6+rnd()*1.6:2+rnd()*5; g.fillStyle=`rgba(0,0,0,${(0.35+rnd()*0.6).toFixed(2)})`; g.beginPath(); g.arc(rnd()*900,rnd()*360,r,0,7); g.fill(); }
  for(let i=0;i<14;i++){ g.fillStyle=`rgba(0,0,0,${(0.15+rnd()*0.25).toFixed(2)})`; g.beginPath(); g.ellipse(rnd()*900,rnd()*360,20+rnd()*90,8+rnd()*30,rnd()*3,0,7); g.fill(); }
  const st=document.createElement('style'); st.textContent=`.stamp,.strike{-webkit-mask-image:url(${c.toDataURL()});-webkit-mask-size:100% 100%}`; document.head.appendChild(st); })();
(async()=>{ const keys=Object.keys(IM); const srcs=[...keys.map(k=>`${DIR}/${k}.jpg`),...keys.map(k=>`${DIR}/${k}_bg.jpg`),`${DIR}/paper.jpg`];
  await Promise.all(srcs.map(s=>new Promise(r=>{const im=new Image();im.onload=r;im.onerror=r;im.src=s;})));
  await Promise.all(['400 40px G','700 40px G','400 40px GL','700 40px GL','500 40px P','600 40px P','700 40px P','800 40px P','900 40px P'].map(f=>document.fonts.load(f,'가나1A').catch(()=>{})));
  window.ready=true; })();
