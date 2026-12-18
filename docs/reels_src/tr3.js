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
const IM={m1:[1200,676],m2:[1500,845],m3:[1200,676],m4:[1500,1500]};
const NAVY=['#2E4466','#24375A'], WINE=['#8A3442','#6E2734'];
const DIR='tr3';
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
function rollIn(u,from,to,cy,D,l1,l2,col){ const e=oe(pr(u,0,0.95)); const x=from+(to-from)*e; const rot=-(x-to)/(D/2)*57.3 + Math.max(0,u-0.95)*28; return record(x,cy,D,rot,l1,l2,1,col); }
// 원근으로 멀어지는 밤 도로(직접 투영): 가운데 점선과 가로등 불빛이 다가온다
function road(t){ const H0=1290, F=700, P=3.2, sp=9;
  const Y=z=>H0+F/z, X=(x,z)=>540+x*800/z;
  let g=`<polygon points="${X(-1,0.95)},${Y(0.95)} ${X(1,0.95)},${Y(0.95)} 540,${H0} 540,${H0}" fill="url(#rd)"/>`;
  for(const s of [-0.92,0.92]) g+=`<polygon points="${X(s-0.015,0.95)},${Y(0.95)} ${X(s+0.015,0.95)},${Y(0.95)} 540,${H0}" fill="#D9C6B2" opacity=".55"/>`;
  const off=(t*sp)%P;
  for(let k=0;k<14;k++){ const z1=0.95+k*P-off, z2=z1+P*0.5; if(z2<0.95) continue; const a=Math.max(z1,0.95);
    g+=`<polygon points="${X(-0.025,a)},${Y(a)} ${X(0.025,a)},${Y(a)} ${X(0.025,z2)},${Y(z2)} ${X(-0.025,z2)},${Y(z2)}" fill="#EBDAC2" opacity="${Math.min(1,1.6/Math.sqrt(a)).toFixed(2)}"/>`; }
  const lo=(t*sp)%6;
  for(let k=0;k<8;k++){ const z=0.6+k*6-lo; if(z<0.6) continue;
    for(const s of [-1.9,1.9]){ const x=540+s*800/z, y=H0-520/z, r=4+34/z; g+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(r*3).toFixed(1)}" fill="url(#lp)" opacity="${Math.min(1,2.2/Math.sqrt(z)).toFixed(2)}"/><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#FFE3B0"/>`; } }
  return `<svg width="1080" height="1920" style="left:0;top:0"><defs><linearGradient id="rd" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#34303a"/><stop offset="1" stop-color="#16141b"/></linearGradient><radialGradient id="lp"><stop offset="0" stop-color="rgba(255,200,130,.55)"/><stop offset="1" stop-color="rgba(255,200,130,0)"/></radialGradient></defs>${g}</svg>`}

function scene(t){ let h='';
  if(t<S.A){ // 훅: 두 장의 판이 양쪽에서 굴러와 맞붙고, 가운데 VS 도장
    h+=paper(t);
    const e=oe(pr(t,0,0.6));
    const lx=-300+600*e, rx=1380-600*e;
    h+=record(lx,600,540,-(lx-300)/270*57.3+Math.max(0,t-0.6)*30,'님과 함께','남진',1,NAVY);
    h+=record(rx,640,540,-(rx-780)/270*57.3-Math.max(0,t-0.6)*30,'고향역','나훈아',1,WINE);
    h+=stamp(436,540,'VS',96,t,0.82,-6);
    h+=kt(0,1140,'트로트 옛날 이야기  ·  셋',36,600,BROWN,t,0.15,{anchor:'middle',ls:0.12,exit:2.05});
    h+=rule(470,1212,140,t,0.3,RED);
    h+=kchars(0,1270,'남진이냐,',110,700,INK,t,0.3,{anchor:'middle',ff:GF,exit:2.05});
    h+=kchars(0,1420,'나훈아냐',140,700,RED,t,0.7,{anchor:'middle',ff:GF,cw:1.0,exit:2.05});
    h+=kt(0,1660,'1970~80년대, 라이벌에서 고속도로 테이프까지',38,600,BROWN,t,1.25,{anchor:'middle',ls:0,exit:2.05});
    h+=film(t);
    h+=flash(t,0.06,0.45,'#FFF6E4');
    return h;
  }
  if(t<S.B){ const u=t-S.A; // 1972 남진 「님과 함께」
    h+=paper(t);
    h+=rollIn(u,-470,540,620,780,'님과 함께','남진',NAVY);
    h+=stamp(690,250,'1972',118,t,S.A+0.55,7);
    h+=kchars(90,1150,'님과 함께',140,700,INK,t,S.A+0.8,{ff:GF,exit:S.A+BAR+0.15});
    h+=kt(90,1350,'남진 노래 · 고향 작사 · 남국인 작곡',40,400,BROWN,t,S.A+1.1,{ff:GF,ls:0,exit:S.A+BAR+0.15});
    h+=kt(90,1150,'1960년대 말부터',84,700,INK,t,S.A+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'두 사람은 라이벌',84,700,RED,t,S.A+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.A+BAR+0.8,RED);
    h+=kt(90,1445,'목포 출신 남진, 부산 출신 나훈아',40,400,BROWN,t,S.A+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.A,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.C){ const u=t-S.B; // 1972 나훈아 「고향역」, 대상도 한 해씩
    h+=paper(t);
    h+=rollIn(u,1550,540,620,780,'고향역','나훈아',WINE);
    h+=stamp(70,250,'1972',118,t,S.B+0.55,-8);
    h+=kchars(90,1150,'고향역',140,700,INK,t,S.B+0.8,{ff:GF,exit:S.B+BAR+0.15});
    h+=kt(90,1350,'나훈아 노래 · 임종수 작사·작곡',40,400,BROWN,t,S.B+1.1,{ff:GF,ls:0,exit:S.B+BAR+0.15});
    h+=kt(90,1150,'방송가요대상 대상도',84,700,INK,t,S.B+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'한 해씩 주고받았어요',84,700,RED,t,S.B+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.B+BAR+0.8,RED);
    h+=kt(90,1445,'1971 남진 · 1972 나훈아 · 1973 다시 남진',40,400,BROWN,t,S.B+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.B,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.V){ const u=t-S.C; // 1984 메들리 테이프 「쌍쌍파티」
    h+=paper(t);
    const e=oe(pr(u,0,0.7)), y=-420+1060*e, tilt=(1-e)*-14;
    h+=`<div style="left:0;top:0;width:1080px;height:1920px;transform:rotate(${tilt.toFixed(2)}deg);transform-origin:540px ${y.toFixed(0)}px">${cassette(540,y,820,u>0.7?(u-0.7)*260:0,1,'쌍쌍파티')}</div>`;
    h+=stamp(690,180,'1984',118,t,S.C+0.55,7);
    h+=kchars(90,1150,'쌍쌍파티',140,700,INK,t,S.C+0.8,{ff:GF,exit:S.C+BAR+0.15});
    h+=kt(90,1350,'남녀가 번갈아 부른 트로트 메들리 테이프',40,400,BROWN,t,S.C+1.1,{ff:GF,ls:0,exit:S.C+BAR+0.15});
    h+=kt(90,1150,'휴게소와 길거리 리어카에서',74,700,INK,t,S.C+BAR+0.45,{ff:GF,ls:-0.01});
    h+=kt(90,1265,'불티나게 팔렸어요',84,700,RED,t,S.C+BAR+0.6,{ff:GF,ls:-0.01});
    h+=rule(90,1418,80,t,S.C+BAR+0.8,RED);
    h+=kt(90,1445,'이 메들리로 주현미가 이름을 알렸어요',40,400,BROWN,t,S.C+BAR+0.9,{ff:GF,ls:0});
    h+=film(t);
    h+=flash(t,S.C,0.3,'#FFF6E4');
    return h;
  }
  if(t<S.M){ const u=t-S.V; // 트로트가 길 위로: 밤 도로 위 카세트, 네 박자로 장소가 바뀜
    const i=Math.min(3,Math.floor(u/B)), v=u-i*B, lab=['고속도로 휴게소','장터 리어카','달리는 차 안','길거리 차트, 길보드'][i];
    const col=['linear-gradient(180deg,#C4562F,#A8402A)','linear-gradient(180deg,#2E6A8E,#245873)','linear-gradient(180deg,#5E8A4A,#4A733A)','linear-gradient(180deg,#B8862E,#9A6E22)'][i];
    h+=road(t);
    h+=`<div class="glow" style="left:${(-300+u*30).toFixed(0)}px;top:100px;opacity:.7"></div>`;
    const s=1.18-0.18*oe(pr(v,0,0.5)), bob=Math.sin(u*9)*6;
    h+=zoom(cassette(540,700+bob,700,u*320,1,'트로트 메들리',col),s,540,700);
    h+=kt(0,250,'트로트가 길 위로 나왔어요',50,700,SAND,t,S.V+0.05,{anchor:'middle',ls:0});
    h+=kt(0,1010,lab,80,800,IVORY,t,S.V+i*B+0.03,{anchor:'middle',d:0.35});
    h+=`<div style="left:${(540-4*26+8)}px;top:1150px;width:220px;height:10px">${[0,1,2,3].map(j=>`<div style="left:${j*52}px;top:0;width:36px;height:6px;border-radius:3px;background:${j<=i?SAND:'rgba(255,255,255,.25)'}"></div>`).join('')}</div>`;
    h+=flash(t,S.V+i*B,i===0?0.85:0.5);
    return h;
  }
  if(t<S.E){ const u=t-S.M; // 보다아트가 만든 USB · 보다코드 음반 몽타주
    const i=Math.min(3,Math.floor(u/B)), k=['m1','m2','m3','m4'][i], v=u-i*B, lab=['카세트 모양 카드 USB','매대에 거는 USB 앨범','자석 상자 USB 패키지','김희재 · 보다코드 앨범'][i];
    const [iw,ih]=IM[k]; const w=(ih/iw>0.85)?780:900, hh=Math.round(w*ih/iw);
    h+=bg(k,1.15,0,0,1);
    const s=1.22-0.22*oe(pr(v,0,0.5));
    h+=zoom(`<div class="p3">${card(k,540-w/2,900-hh/2,w,(i%2?1:-1)*(5-3*oe(pr(v,0,0.6))),0,1,1,cl(v/0.6,0,1))}</div>`,s,540,900);
    h+=kt(0,300,'보다아트가 만든 USB · 보다코드 음반',46,700,SAND,t,S.M+0.05,{anchor:'middle',ls:0});
    h+=kt(0,1560,lab,50,700,IVORY,t,S.M+i*B+0.05,{anchor:'middle',ls:0,d:0.35});
    h+=`<div style="left:${(540-4*26+8)}px;top:1660px;width:220px;height:10px">${[0,1,2,3].map(j=>`<div style="left:${j*52}px;top:0;width:36px;height:6px;border-radius:3px;background:${j<=i?SAND:'rgba(255,255,255,.25)'}"></div>`).join('')}</div>`;
    h+=flash(t,S.M+i*B,0.55);
    return h;
  }
  { const u=t-S.E; // 끝 화면
    h+=`<div class="glow" style="left:${(-200+u*20).toFixed(0)}px;top:500px"></div><div class="glow" style="left:300px;top:${(1100-u*20).toFixed(0)}px;opacity:.5"></div>`;
    h+=record(540,1960,900,u*30,'트로트','보다아트',0.9,WINE);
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
