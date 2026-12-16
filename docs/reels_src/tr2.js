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
const IM={m1:[1500,1378],m2:[901,744],m3:[1500,845],m4:[1500,1034]};
const NAVY=['#2E4466','#24375A'], WINE=['#8A3442','#6E2734'];
const DIR='tr2';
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
function cassette(cx,cy,w,rot,sc){ const h=w*0.63, x=cx-w/2, y=cy-h/2, rw=w*0.155;
  const reel=(rx)=>`<div class="reel" style="left:${(rx-rw/2).toFixed(1)}px;top:${(h*0.405-rw/2).toFixed(1)}px;width:${rw.toFixed(1)}px;height:${rw.toFixed(1)}px;transform:rotate(${rot.toFixed(1)}deg)"></div><div class="hub" style="left:${(rx-rw*0.22).toFixed(1)}px;top:${(h*0.405-rw*0.22).toFixed(1)}px;width:${(rw*0.44).toFixed(1)}px;height:${(rw*0.44).toFixed(1)}px"></div>`;
  return `<div class="cas" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w}px;height:${h.toFixed(1)}px;transform:scale(${sc.toFixed(3)})">
   <div class="clab" style="left:${(w*0.06).toFixed(1)}px;top:${(h*0.07).toFixed(1)}px;width:${(w*0.88).toFixed(1)}px;height:${(h*0.6).toFixed(1)}px">
     <div class="cstripe" style="top:${(h*0.47).toFixed(1)}px;height:${(h*0.09).toFixed(1)}px"></div>
     <div style="left:${(w*0.04).toFixed(1)}px;top:${(h*0.035).toFixed(1)}px;font-size:${(h*0.13).toFixed(1)}px;font-weight:900;color:#2B2520;line-height:1">A</div>
     <div style="left:${(w*0.14).toFixed(1)}px;top:${(h*0.1).toFixed(1)}px;width:${(w*0.62).toFixed(1)}px;height:2px;background:rgba(43,37,32,.35)"></div>
     <div style="left:${(w*0.14).toFixed(1)}px;top:${(h*0.18).toFixed(1)}px;width:${(w*0.62).toFixed(1)}px;height:2px;background:rgba(43,37,32,.35)"></div></div>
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

// CD(그림): 무지개빛이 도는 은색 원판
function cdisc(cx,cy,D,rot,op){ return `<div style="left:${(cx-D/2).toFixed(1)}px;top:${(cy-D/2).toFixed(1)}px;width:${D}px;height:${D}px;border-radius:50%;opacity:${op.toFixed(2)};background:conic-gradient(from ${rot.toFixed(1)}deg,#dfe3ea,#b8c7d9,#f3e7d6,#c9b8e0,#d6e8e3,#e9d3c6,#dfe3ea);box-shadow:0 40px 90px rgba(0,0,0,.55)"><div style="left:${(D*0.33).toFixed(1)}px;top:${(D*0.33).toFixed(1)}px;width:${(D*0.34).toFixed(1)}px;height:${(D*0.34).toFixed(1)}px;border-radius:50%;background:radial-gradient(circle,#0C0B10 0 30%,#cfd4da 31% 60%,rgba(255,255,255,.35) 61%)"></div><div style="left:0;top:0;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle,rgba(0,0,0,0) 0 96%,rgba(255,255,255,.5) 97%)"></div></div>`}
// USB(그림): 어두운 몸통 + 은색 단자
function usbStick(cx,cy,w,op){ const h=w*0.32; return `<div style="left:${(cx-w/2).toFixed(1)}px;top:${(cy-h/2).toFixed(1)}px;width:${w}px;height:${h.toFixed(1)}px;opacity:${op.toFixed(2)}"><div style="left:${(w*0.28).toFixed(1)}px;top:0;width:${(w*0.72).toFixed(1)}px;height:${h.toFixed(1)}px;border-radius:${(h*0.18).toFixed(1)}px;background:linear-gradient(180deg,#3d3c44,#1c1b21);box-shadow:0 30px 70px rgba(0,0,0,.55)"><div style="left:${(w*0.1).toFixed(1)}px;top:${(h*0.32).toFixed(1)}px;width:${(w*0.48).toFixed(1)}px;height:${(h*0.36).toFixed(1)}px;border-radius:6px;background:${SAND};opacity:.85"></div></div><div style="left:0;top:${(h*0.2).toFixed(1)}px;width:${(w*0.3).toFixed(1)}px;height:${(h*0.6).toFixed(1)}px;border-radius:4px 0 0 4px;background:linear-gradient(180deg,#ececf0,#a6a8af)"><div style="left:${(w*0.06).toFixed(1)}px;top:${(h*0.16).toFixed(1)}px;width:${(w*0.05).toFixed(1)}px;height:${(h*0.12).toFixed(1)}px;background:#55565c"></div><div style="left:${(w*0.16).toFixed(1)}px;top:${(h*0.16).toFixed(1)}px;width:${(w*0.05).toFixed(1)}px;height:${(h*0.12).toFixed(1)}px;background:#55565c"></div></div></div>`}

function scene(t){ let h='';
  if(t<S.A){ // 훅: 멈춘 LP(딱지 읽힘) → 톤암 내려앉고 돌기 시작
    const e=oe(pr(t,0,0.5));
    const sp=t<0.75?0:Math.pow(t-0.75,2)*70;
    h+=paper(t);
    h+=`<div style="left:0;top:0;width:1080px;height:1920px;transform:scale(${(0.9+0.1*e).toFixed(3)});transform-origin:540px 620px;opacity:${e.toFixed(2)}">${record(540,620,820,sp,'트로트','옛날 이야기 · 둘',1,NAVY)}${arm(1012,250,600,io(pr(t,0.25,0.75))*21)}</div>`;
    h+=kt(0,1140,'트로트 옛날 이야기  ·  둘',36,600,BROWN,t,0.15,{anchor:'middle',ls:0.12,exit:2.05});
    h+=rule(470,1212,140,t,0.3,RED);
    h+=kchars(0,1270,'전쟁 통에도,',104,700,INK,t,0.25,{anchor:'middle',ff:GF,exit:2.05});
    h+=kchars(0,1420,'노래는 흘렀어요',140,700,RED,t,0.62,{anchor:'middle',ff:GF,cw:1.0,exit:2.05});
    h+=kt(0,1660,'1950~60년대, 피란길에서 LP까지',38,600,BROWN,t,1.25,{anchor:'middle',ls:0,exit:2.05});
    h+=film(t);
    h+=flash(t,0.06,0.45,'#FFF6E4');
    return h;
  }
  if(t<S.B){ const u=t-S.A; // 1953 굳세어라 금순아
    h+=paper(t);
    h+=rollIn(u,1550,590,620,780,'굳세어라 금순아','현인');
    h+=stamp(70,250,'1953',118,t,S.A+0.55,-8);
    h+=kchars(90,1150,'굳세어라 금순아',120,700,INK,t,S.A+0.8,{ff:GF,exit:S.A+BAR+0.15});
    h+=kt(90,1350,'현인 노래 · 강사랑 작사 · 박시춘 작곡',40,400,BROWN,t,S.A+1.1,{ff:GF,ls:0,exit:S.A+BAR+0.15});
    h+=kt(90,1150,'흥남 부두에서 헤어진',84,700,INK,t,S.A+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'가족을 그린 노래',84,700,RED,t,S.A+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.A+BAR+0.8,RED);
    h+=kt(90,1445,'휴전 무렵 나와 금세 유행가가 됐어요',40,400,BROWN,t,S.A+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.A,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.C){ const u=t-S.B; // 1950년대 말, 판이 바뀐다: 유성기판(SP) → LP
    h+=paper(t);
    const m=oe(pr(u,0.25,1.05));                         // SP 가 왼쪽 위로 작아지고 LP 가 오른쪽에서 들어옴
    const spx=540-310*m, spy=620-250*m, spD=600-260*m;
    h+=record(spx,spy,spD,u*60,'SP','유성기판',1);
    const lx=1600-1000*m;
    h+=record(lx,660,760,-(lx-600)/380*57.3+Math.max(0,u-1.05)*24,'LP','비닐판',1,NAVY);
    h+=stamp(600,150,'1950년대 말',62,t,S.B+1.1,6);
    h+=kchars(90,1150,'판이 바뀌어요',120,700,INK,t,S.B+0.8,{ff:GF,exit:S.B+BAR+0.15});
    h+=kt(90,1340,'1950년대 말, 우리나라에서도 LP가 나와요',40,400,BROWN,t,S.B+1.2,{ff:GF,ls:0,exit:S.B+BAR+0.15});
    h+=kt(90,1150,'유성기판은 한 면에 한 곡,',66,700,INK,t,S.B+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1250,'LP는 한 면에 여러 곡',84,700,RED,t,S.B+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1405,80,t,S.B+BAR+0.8,RED);
    h+=kt(90,1432,'깨지기 쉬운 판에서 가벼운 비닐판으로',40,400,BROWN,t,S.B+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.B,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.V){ const u=t-S.C; // 1964 동백 아가씨
    h+=paper(t);
    h+=rollIn(u,-470,490,620,780,'동백 아가씨','이미자',WINE);
    h+=stamp(690,250,'1964',118,t,S.C+0.55,7);
    h+=kchars(90,1150,'동백 아가씨',140,700,INK,t,S.C+0.8,{ff:GF,exit:S.C+BAR+0.15});
    h+=kt(90,1350,'이미자 노래 · 한산도 작사 · 백영호 작곡',40,400,BROWN,t,S.C+1.1,{ff:GF,ls:0,exit:S.C+BAR+0.15});
    h+=kt(90,1150,'음반이 백만 장 넘게',84,700,INK,t,S.C+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'팔렸다고 전해져요',84,700,RED,t,S.C+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.C+BAR+0.8,RED);
    h+=kt(90,1445,'왜색이라며 금지됐다가 1987년에야 다시 풀렸어요',38,400,BROWN,t,S.C+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.C,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.M){ const u=t-S.V; // 그때부터 노래는 '앨범' 한 장으로: LP → 카세트 → CD → USB(모두 그림)
    const i=Math.min(3,Math.floor(u/B)), v=u-i*B, lab=['LP','카세트테이프','CD','USB'][i];
    h+=`<div class="glow" style="left:${(-300+u*30).toFixed(0)}px;top:200px"></div><div class="glow" style="left:200px;top:900px;opacity:.6"></div>`;
    const s=1.22-0.22*oe(pr(v,0,0.5)), op=cl(v/0.25,0,1);
    let it='';
    if(i===0) it=record(540,900,760,u*200,'LP','앨범',op,NAVY);
    else if(i===1) it=cassette(540,900,780,v*300,1);
    else if(i===2) it=cdisc(540,900,720,v*260,op);
    else it=usbStick(540,900,760,op);
    h+=zoom(it,s,540,900);
    h+=kt(0,300,'노래를 묶어 담는 앨범 한 장',50,700,SAND,t,S.V+0.05,{anchor:'middle',ls:0});
    h+=kt(0,1460,lab,92,800,IVORY,t,S.V+i*B+0.03,{anchor:'middle',d:0.35});
    h+=`<div style="left:${(540-4*26+8)}px;top:1640px;width:220px;height:10px">${[0,1,2,3].map(j=>`<div style="left:${j*52}px;top:0;width:36px;height:6px;border-radius:3px;background:${j<=i?SAND:'rgba(255,255,255,.25)'}"></div>`).join('')}</div>`;
    h+=flash(t,S.V+i*B,i===0?0.85:0.5);
    return h;
  }
  if(t<S.E){ const u=t-S.M; // 보다아트가 만든 트로트 음반 몽타주
    const i=Math.min(3,Math.floor(u/B)), k=['m1','m2','m3','m4'][i], v=u-i*B, lab=['송민준 · 스페셜 CD 앨범','박창근 · 책 모양 CD 앨범','이찬원 · 친환경 종이 CD','송민준 · 종이 포켓 CD'][i];
    const [iw,ih]=IM[k]; const w=(ih/iw>0.85)?780:900, hh=Math.round(w*ih/iw);
    h+=bg(k,1.15,0,0,1);
    const s=1.22-0.22*oe(pr(v,0,0.5));
    h+=zoom(`<div class="p3">${card(k,540-w/2,900-hh/2,w,(i%2?1:-1)*(5-3*oe(pr(v,0,0.6))),0,1,1,cl(v/0.6,0,1))}</div>`,s,540,900);
    h+=kt(0,300,'보다아트가 만든 트로트 음반',46,700,SAND,t,S.M+0.05,{anchor:'middle',ls:0});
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
