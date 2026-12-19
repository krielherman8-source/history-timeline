(function(){
var D=window.TIMELINE_DATA,c=document.getElementById('c'),x=c.getContext('2d'),side=document.getElementById('side'),content=document.getElementById('content');
document.getElementById('close').onclick=function(){side.classList.remove('open');};
var _d=new Date(),NOW=_d.getFullYear()+(_d-new Date(_d.getFullYear(),0,1))/31557600000,NOWY=_d.getFullYear(); // fractional current year
var OFF=1; // u = log10(years before now + OFF): keeps the present finite and the last decades zoomable
function toU(y){return Math.log10(Math.max(NOW-y,0)+OFF);}
var U_LO=-0.02,U_HI=10.4,MIN_SPAN=0.002,MAX_SPAN=U_HI-U_LO;
var uMin=U_LO,uMax=U_HI,W=0,H=0,hits=[],raf=0;
var cssRotated=false,nativeLocked=false,_resizeT=0;
if(('ontouchstart' in window)||(navigator.maxTouchPoints>0))document.documentElement.classList.add('tl-touch');
function clamp(){var s=uMax-uMin;if(s<MIN_SPAN){var m=(uMin+uMax)/2;uMin=m-MIN_SPAN/2;uMax=m+MIN_SPAN/2;s=MIN_SPAN;}
 if(s>MAX_SPAN){uMin=U_LO;uMax=U_HI;return;}if(uMin<U_LO){uMax+=U_LO-uMin;uMin=U_LO;}if(uMax>U_HI){uMin-=uMax-U_HI;uMax=U_HI;}}
function px(u){return W-(u-uMin)/(uMax-uMin)*W;} // past on the left
function uAt(p){return uMin+(W-p)/W*(uMax-uMin);}
function zoomAt(p,f){var uc=uAt(p);uMin=uc-(uc-uMin)*f;uMax=uc+(uMax-uc)*f;clamp();req();}
function req(){if(!raf)raf=requestAnimationFrame(function(){raf=0;draw();});}
function isCssRotated(){return document.documentElement.classList.contains('tl-rotated');}
// Map viewport client coordinates into the canvas layout box, inverting the
// 90deg-clockwise CSS rotate fallback when it is active.
function clientToCanvas(cx,cy){
  var r=c.getBoundingClientRect(),cw=c.clientWidth||W,ch=c.clientHeight||H;
  if(isCssRotated()){
    return{x:(cy-r.top)*(cw/Math.max(r.height,1e-6)),y:(r.right-cx)*(ch/Math.max(r.width,1e-6))};
  }
  return{x:(cx-r.left)*(cw/Math.max(r.width,1e-6)),y:(cy-r.top)*(ch/Math.max(r.height,1e-6))};
}
function evPt(ev){return clientToCanvas(ev.clientX,ev.clientY);}
function updateChrome(){
  var app=document.getElementById('app')||document.body;
  var w=app.clientWidth,h=app.clientHeight;
  document.documentElement.classList.toggle('tl-short',h<=520);
  document.documentElement.classList.toggle('tl-narrow',w<=700);
  document.documentElement.classList.toggle('tl-native-rot',!!nativeLocked);
}
function resize(){
  var box=c.parentNode,d=window.devicePixelRatio||1;
  // clientWidth/Height are untransformed layout sizes — required when #app is CSS-rotated.
  W=box.clientWidth;H=box.clientHeight;
  c.style.width=W+'px';c.style.height=H+'px';
  c.width=Math.round(W*d);c.height=Math.round(H*d);
  x.setTransform(d,0,0,d,0,0);
  updateChrome();
  if(window.TLBG&&TLBG.resize)TLBG.resize();
  draw();
}
// Mobile browsers often report the old size on orientationchange; follow up after layout settles.
function onLayoutChange(){
  resize();
  if(_resizeT)clearTimeout(_resizeT);
  _resizeT=setTimeout(function(){
    _resizeT=0;
    requestAnimationFrame(function(){requestAnimationFrame(resize);});
  },80);
}
var ST={confirmed:['#5d8','Confirmed'],disputed:['#fb4','Disputed'],hypothesis:['#ff7','Hypothesis'],debunked:['#f55','Debunked / hoax'],'myth-legend':['#c9f','Myth / legend']};
var CATS={'history':'History','science-cosmos':'Science / cosmos','archaeology':'Archaeology','myth-legend':'Myth / legend','religion':'Religion / sacred texts','aliens-ufo':'Aliens / UFO','anomalies':'Anomalies / unexplained','lost-civilisations':'Lost civilisations','catastrophes':'Catastrophes','hoaxes':'Hoaxes'};
var LANES={history:'History / science',myth:'Myth / legend'};
var THREADS={};D.entries.forEach(function(e){(e.threads||[]).forEach(function(t){THREADS[t]=1;});});
var F={cat:{},st:{},lane:{},thread:''};
try{var sv=JSON.parse(localStorage.getItem('tl-filters')||'null');if(sv)F=sv;}catch(_){}
['cat','st','lane'].forEach(function(k){F[k]=F[k]||{};});
function on(k,v){return F[k][v]!==false;}
function visible(e){return on('st',e.status)&&on('lane',e.lane)&&(e.categories||[]).some(function(c){return on('cat',c);});}
function save(){try{localStorage.setItem('tl-filters',JSON.stringify(F));}catch(_){}}
var CAL=1e5; // below this many years ago, ticks/labels use round calendar years
function lbl(t){if(t.y!=null)return t.y<0?(-t.y)+' BCE':t.y+' CE';var ya=t.v;if(ya>=1e9)return+(ya/1e9).toPrecision(3)+' Bya';if(ya>=1e6)return+(ya/1e6).toPrecision(3)+' Mya';return+(ya/1e3).toPrecision(4)+' kya';}
function ticks(){var a=Math.max(Math.pow(10,uMin)-OFF,0),b=Math.pow(10,uMax)-OFF,out=[],seen={};
 var steps=[];for(var p=Math.ceil(uMax);p>=0;p--)[5,2,1].forEach(function(m){steps.push(m*Math.pow(10,p));});
 steps.forEach(function(s){(function(){
  var cal=s<CAL; // calendar-year grid
  var lo=cal?NOW-Math.min(b,CAL):Math.max(a,CAL),hi=cal?NOW-a:b;if(lo>hi)return;
  var vals=[];if((hi-lo)/s<=300){for(var v=Math.ceil(lo/s)*s;v<=hi;v+=s)vals.push(v);}
  else for(var k=-9;k<10;k++){var v2=k*s;if(v2>=lo&&v2<=hi)vals.push(v2);}
  vals.forEach(function(v){var key=(cal?'y':'a')+v;if(seen[key])return;seen[key]=1;
   if(cal&&v>NOWY)return;out.push(cal?{y:v===0?1:v,u:toU(v===0?1:v)}:{v:v,u:Math.log10(v+OFF)});});})();});
 return out;} // coarse->fine: rounder values claim label space first

// ---------- declutter: clustering, above/below labels, search ----------
var REDUCED=false;try{REDUCED=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(_){}
var CLUSTERS=[],ITEMS=[],hoverC=null,animId=0,FOCUS=null;
var tip=document.getElementById('tip');
function small(){return W<700||H<520;}
function clGap(){return small()?22:26;}
function clR(n){return Math.min(18,10+2.2*Math.log(n)/Math.LN10);}
function trunc(s,maxc,maxw){var t=s.length>maxc?s.slice(0,maxc-1).replace(/\s+\S*$/,'').replace(/[\s,;:(\-–]+$/,'')+'…':s;
  if(x.measureText(t).width<=maxw)return t;while(t.length>2&&x.measureText(t.slice(0,-1).replace(/…$/,'')+'…').width>maxw)t=t.slice(0,-1).replace(/…$/,'');
  return t.replace(/…$/,'')+'…';}
function stopAnim(){if(animId){cancelAnimationFrame(animId);animId=0;}}
function animateTo(a,b,done){
  stopAnim();
  var ta=a,tb=b,s=tb-ta;if(s<MIN_SPAN){var m=(ta+tb)/2;ta=m-MIN_SPAN/2;tb=m+MIN_SPAN/2;s=MIN_SPAN;}
  if(s>MAX_SPAN){ta=U_LO;tb=U_HI;}else{if(ta<U_LO){tb+=U_LO-ta;ta=U_LO;}if(tb>U_HI){ta-=tb-U_HI;tb=U_HI;}}
  if(REDUCED){uMin=ta;uMax=tb;clamp();draw();if(done)done();return;}
  var a0=uMin,b0=uMax,t0=performance.now(),dur=320;
  function step(now){var k=Math.min(1,(now-t0)/dur),e=1-Math.pow(1-k,3);
    uMin=a0+(ta-a0)*e;uMax=b0+(tb-b0)*e;draw();
    if(k<1)animId=requestAnimationFrame(step);else{animId=0;if(done)done();}}
  animId=requestAnimationFrame(step);
}
function spanText(es){var lo=Infinity,hi=-Infinity;es.forEach(function(e){lo=Math.min(lo,e.start);hi=Math.max(hi,e.end!=null?e.end:e.start);});
  return lo===hi?yr(lo):yr(lo)+' – '+yr(hi);}
function showList(es,title){
  var h='<h3>'+esc(title)+'</h3><p class="cnt">'+es.length+' entries'+(es.length>1?' · '+esc(spanText(es)):'')+'</p><ul class="plist">';
  es.slice().sort(function(m,n){return m.start-n.start;}).forEach(function(e){h+='<li><button data-id="'+esc(e.id)+'"><span class="sd" style="background:'+(ST[e.status]||['#ccc'])[0]+'"></span><span>'+esc(e.title)+'</span><span style="margin-left:auto;color:#999;font-size:12px;white-space:nowrap">'+yr(e.start)+'</span></button></li>';});
  content.innerHTML=h+'</ul>';side.classList.add('open');side.scrollTop=0;}
var BYID={};D.entries.forEach(function(e){BYID[e.id]=e;});
content.addEventListener('click',function(ev){var b=ev.target.closest&&ev.target.closest('button[data-id]');if(b&&BYID[b.dataset.id])show(BYID[b.dataset.id]);});
function clusterClick(cl){
  var us=cl.es.map(function(e){return toU(e.start);}),lo=Math.min.apply(null,us),hi=Math.max.apply(null,us),span=uMax-uMin;
  var pxFull=(hi-lo)/MIN_SPAN*W; // spread at maximum zoom
  if(hi-lo<=0||pxFull<clGap()*1.2){ // same (or effectively same) date: list them
    showList(cl.es,'Entries at '+spanText(cl.es));
    var c0=(lo+hi)/2,ts=Math.max(MIN_SPAN,Math.min(span,0.02));animateTo(c0-ts/2,c0+ts/2);return;}
  var pad=Math.max((hi-lo)*0.3,span*0.02),na=lo-pad,nb=hi+pad;
  if(nb-na>span*0.6){var cc=(lo+hi)/2,ns=span/3;na=cc-ns/2;nb=cc+ns/2;} // guarantee progress
  if(nb-na<MIN_SPAN){nb=(na+nb)/2+MIN_SPAN/2;na=nb-MIN_SPAN;}
  if(nb-na>=span*0.98){showList(cl.es,cl.es.length+' entries close together');return;} // cannot zoom further: list them
  animateTo(na,nb);
}
function drawClusters(L){
  CLUSTERS.forEach(function(cl){
    var cx=cl.x,R=cl.r,n=cl.es.length,cnt={},tot=0;
    cl.es.forEach(function(e){cnt[e.status]=(cnt[e.status]||0)+1;tot++;});
    var keys=Object.keys(ST).filter(function(k){return cnt[k];});
    x.save();x.globalAlpha=cl.dim?0.25:1;
    x.beginPath();x.arc(cx,L,R+2.5,0,6.2832);x.fillStyle='#000';x.fill();
    x.beginPath();x.arc(cx,L,R,0,6.2832);x.fillStyle='#0c0c0e';x.fill();
    x.lineWidth=2.2;var a0=-Math.PI/2;
    keys.forEach(function(k){var a1=a0+cnt[k]/tot*6.2832;x.strokeStyle=ST[k][0];x.beginPath();x.arc(cx,L,R,a0+(keys.length>1?0.06:0),a1-(keys.length>1?0.06:0));x.stroke();a0=a1;});
    if(hoverC===cl){x.strokeStyle='#ffffffaa';x.lineWidth=1;x.beginPath();x.arc(cx,L,R+4,0,6.2832);x.stroke();}
    x.fillStyle='#f2f2f2';x.font=(n>=1000?'600 10px':'600 11px')+' sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(String(n),cx,L+0.5);
    x.restore();
    cl.hit={cluster:cl,x0:cx-R-4,x1:cx+R+4,y0:L-R-4,y1:L+R+4,ax:cx};
  });
  x.textBaseline='alphabetic';x.textAlign='left';
}
function placeLabels(L,cands){
  var short=H<520,RH=short?17:19,PAD=short?14:18;
  var topMin=short?46:54; // below the top buttons
  var legendTop=H-(short?8:12)-(5*(short?13:15))-(short?22:30)-6;
  var upRoom=(L-32)-topMin, dnRoom=legendTop-(L+26);
  var upMax=Math.max(0,Math.min(short?3:6,Math.floor(upRoom/RH)+1));
  var dnMax=Math.max(1,Math.min(short?3:7,Math.floor((H-8-(L+26))/RH)+1));
  var up=[],dn=[],out=[];
  x.font='12px sans-serif';
  function fits(rows,a,b){for(var i=0;i<rows.length;i++)if(!(b<rows[i][0]-PAD||a>rows[i][1]+PAD))return false;return true;}
  function findRow(rows,max,a,b){for(var r=0;r<max;r++){rows[r]=rows[r]||[];if(fits(rows[r],a,b))return r;}return -1;}
  cands.forEach(function(cd){
    var t=trunc(cd.text,short?26:32,short?150:200),w=x.measureText(t).width;
    var lx=Math.max(4,Math.min(cd.ax-6,W-w-4)),a=lx-2,b=lx+w+2,side=-1,r=-1;
    // prefer the side with fewer rows used so far (balance), fall back to the other
    var order=(up.length<=dn.length)?['u','d']:['d','u'];
    if(upMax===0)order=['d'];
    for(var i=0;i<order.length&&r<0;i++){if(order[i]==='u'){r=findRow(up,upMax,a,b);side=0;}else{r=findRow(dn,dnMax,a,b);side=1;}}
    if(r<0){cd.placed=false;return;}
    (side===0?up:dn)[r].push([a,b]);
    var y=side===0?(L-40-r*RH):(L+40+r*RH);
    cd.placed=true;out.push({t:t,lx:lx,y:y,w:w,ax:cd.ax,side:side,dim:cd.dim,R:cd.R,land:cd.land});
  });
  // connectors first, then label plates
  out.forEach(function(l){x.strokeStyle=l.dim?'#333':'#555';x.beginPath();x.moveTo(Math.round(l.ax)+.5,l.side===0?L-l.R-2:L+l.R+2);x.lineTo(Math.round(l.ax)+.5,l.side===0?l.y+4:l.y-11);x.stroke();});
  out.forEach(function(l){x.fillStyle='rgba(0,0,0,.82)';x.fillRect(l.lx-3,l.y-12,l.w+6,16);
    x.fillStyle=l.dim?'#555':(l.land?'#fff':'#eee');x.font=(l.land?'600 ':'')+'12px sans-serif';x.fillText(l.t,l.lx,l.y);});
  x.font='12px sans-serif';
  return out;
}

function draw(){if(window.TLBG)TLBG.setView(uMin,uMax,W,H);x.setTransform(window.devicePixelRatio||1,0,0,window.devicePixelRatio||1,0,0);x.clearRect(0,0,W,H);
 var L=Math.round(H/2)+0.5;hits=[];CLUSTERS=[];
 x.strokeStyle='#fff';x.lineWidth=2;x.beginPath();x.moveTo(0,L);x.lineTo(W,L);x.stroke();x.lineWidth=1;
 x.font='11px sans-serif';x.textAlign='center';x.textBaseline='alphabetic';var used=[],GAP=10;
 ticks().forEach(function(t){var p=px(t.u);if(p<2||p>W-2)return;var s=lbl(t),w=x.measureText(s).width;
  if(p-w/2<0||p+w/2>W)return;
  for(var i=0;i<used.length;i++)if(Math.abs(used[i][0]-p)<(used[i][1]+w)/2+GAP)return;used.push([p,w]);
  x.strokeStyle='#aaa';x.beginPath();x.moveTo(Math.round(p)+.5,L-7);x.lineTo(Math.round(p)+.5,L);x.stroke();x.fillStyle='#ddd';x.fillText(s,p,L-11);});
 x.textAlign='left';x.font='12px sans-serif';
 var eff=(uMax-uMin)*390/Math.max(W,1),level=eff>6?1:eff>2.5?2:3;
 // collect on-screen visible markers
 var pts=[],solo=[];
 D.entries.filter(visible).forEach(function(e){var a=px(toU(e.start)),b=e.end!=null?px(toU(e.end)):a;
  if(Math.max(a,b)<-8||Math.min(a,b)>W+8)return;
  var dim=!!(F.thread&&(e.threads||[]).indexOf(F.thread)<0),pr=e.priority||2,showL=pr<=level||(F.thread&&!dim);
  var o={e:e,a:a,b:b,dim:dim,pr:pr,showL:showL,u:toU(e.start)};
  if((F.thread&&!dim)||e.id===FOCUS)solo.push(o);else pts.push(o);});
 pts.sort(function(m,n){return m.a-n.a;});
 // greedy grouping of neighbours closer than the gap
 var gap=clGap(),groups=[],g=null;
 pts.forEach(function(o){if(g&&o.a-g.last<=gap){g.m.push(o);g.last=o.a;}else{g={m:[o],last:o.a};groups.push(g);}});
 // split very wide chains (e.g. all of recorded history zoomed out) into era-sized pieces at their largest gaps
 var MAXW=small()?64:96;
 function widest(gr){return gr.m[gr.m.length-1].a-gr.m[0].a;}
 function splitWide(gr){if(gr.m.length<4||widest(gr)<=MAXW)return[gr];
  var best=-1,bg=0;for(var i=1;i<gr.m.length;i++){var gp=gr.m[i].a-gr.m[i-1].a;if(gp>bg+1e-6){bg=gp;best=i;}}
  if(best<1)best=Math.round(gr.m.length/2);
  // avoid tiny slivers
  if(best<2||gr.m.length-best<2)best=Math.round(gr.m.length/2);
  var A={m:gr.m.slice(0,best)},B={m:gr.m.slice(best)};A.last=A.m[A.m.length-1].a;B.last=B.m[B.m.length-1].a;
  return splitWide(A).concat(splitWide(B));}
 var g2=[];groups.forEach(function(gr){g2=g2.concat(splitWide(gr));});groups=g2;
 // merge groups whose badges would overlap
 var changed=true;
 function gx(gr){var s=0;gr.m.forEach(function(o){s+=o.a;});return s/gr.m.length;}
 function gr_(gr){return gr.m.length>1?clR(gr.m.length):6;}
 while(changed){changed=false;for(var i=0;i<groups.length-1;i++){var A=groups[i],B=groups[i+1];
   if((A.m.length>1||B.m.length>1)&&gx(B)-gx(A)<gr_(A)+gr_(B)+6){A.m=A.m.concat(B.m);A.last=B.last;groups.splice(i+1,1);changed=true;break;}}}
 var singles=[],cands=[];
 groups.forEach(function(gr){if(gr.m.length===1){singles.push(gr.m[0]);return;}
  var rr=clR(gr.m.length),cx=Math.max(rr+3,Math.min(gx(gr),W-rr-3));
  var cl={es:gr.m.map(function(o){return o.e;}),x:cx,r:rr,dim:gr.m.every(function(o){return o.dim;}),m:gr.m};CLUSTERS.push(cl);});
 // markers: singles and thread entries
 function marker(o){var e=o.e,a=o.a,b=o.b,col=(ST[e.status]||['#ccc'])[0],myth=e.lane==='myth',R=o.showL?6:3.5;x.fillStyle=col;x.globalAlpha=o.dim?0.2:1;
  if(o.showL&&b-a>2){x.globalAlpha=.4;x.fillRect(Math.max(a,0),L-3,Math.min(b,W)-Math.max(a,0),6);}
  x.globalAlpha=o.dim?0.2:1;
  if((F.thread&&!o.dim)||o.e.id===FOCUS){x.strokeStyle=o.e.id===FOCUS?'#8cf':'#fff';x.lineWidth=1.5;x.beginPath();x.arc(a,L,R+3.5,0,7);x.stroke();x.lineWidth=1;}
  x.beginPath();if(myth){x.moveTo(a,L-R-1);x.lineTo(a+R+1,L);x.lineTo(a,L+R+1);x.lineTo(a-R-1,L);}else x.arc(a,L,R,0,7);x.fill();x.globalAlpha=1;
  o.R=R;o.hit={e:e,x0:a-9,x1:a+9,y0:L-11,y1:L+11,ax:a};hits.push(o.hit);}
 singles.forEach(marker);
 drawClusters(L);
 CLUSTERS.forEach(function(cl){hits.push(cl.hit);});
 solo.forEach(marker);
 // label candidates: thread entries first, then priority order
 var pool=singles.concat(solo).filter(function(o){return o.showL&&o.a>-8&&o.a<W+8;}).map(function(o){return{text:o.e.title,ax:o.a,dim:o.dim,R:o.R,pr:o.pr,thread:F.thread&&!o.dim,hit:o.hit,start:o.e.start,land:o.pr===1};});
 CLUSTERS.forEach(function(cl){if(cl.dim)return;var best=null;cl.m.forEach(function(o){if(o.pr===1&&(!best||o.e.start<best.e.start))best=o;});
  if(best)pool.push({text:best.e.title,ax:cl.x,dim:false,R:cl.r+2,pr:0.5,thread:false,cluster:cl,start:best.e.start,land:true});});
 pool.forEach(function(cd){if(cd.hit&&cd.hit.e.id===FOCUS){cd.thread=true;cd.land=true;}});pool.sort(function(m,n){return(n.thread?1:0)-(m.thread?1:0)||m.pr-n.pr||m.start-n.start;});
 var placed=placeLabels(L,pool);
 placed.forEach(function(l,idx){});
 pool.forEach(function(cd){if(!cd.placed)return;});
 // extend hit areas to labels
 var li=0;pool.forEach(function(cd){if(!cd.placed)return;var l=placed[li++];
  if(cd.hit){var h=cd.hit;h.x0=Math.min(h.x0,l.lx-3);h.x1=Math.max(h.x1,l.lx+l.w+3);if(l.side===0)h.y0=l.y-13;else h.y1=l.y+5;}
  else if(cd.cluster){var ch=cd.cluster.hit;ch.lx0=l.lx-3;ch.lx1=l.lx+l.w+3;ch.ly0=l.side===0?l.y-13:L;ch.ly1=l.side===0?L:l.y+5;}});
 var compact=H<520,ks=Object.keys(ST),step=compact?13:15,ly=H-(compact?8:12)-ks.length*step-(compact?22:30);
 x.font='11px sans-serif';
 ks.forEach(function(k,i){x.fillStyle=ST[k][0];x.fillRect(9,ly+i*step-8,9,9);x.fillStyle='#ccc';x.fillText(ST[k][1],24,ly+i*step);});
 ly+=ks.length*step+6;x.fillStyle='#ccc';x.beginPath();x.arc(13,ly-4,4.5,0,7);x.fill();x.fillText('History / science',24,ly);
 ly+=step;x.beginPath();x.moveTo(13,ly-9);x.lineTo(18,ly-4);x.lineTo(13,ly+1);x.lineTo(8,ly-4);x.fill();x.fillText('Myth / legend lane',24,ly);
 x.fillStyle='#888';x.textAlign='right';x.fillText((CLUSTERS.length?'Numbers group nearby entries · tap a group to zoom in':(level<3?'Zoom in for more entries':'')),W-8,H-10);x.textAlign='left';}
function esc(s){return String(s).replace(/[&<>"]/g,function(ch){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[ch];});}
function yr(v){return v<0?-v+' BCE':v+' CE';}
function show(e){var s=ST[e.status]||['#ccc',e.status];var h='<h3>'+esc(e.title)+'</h3><div><span class="badge" style="background:'+s[0]+'">'+esc(s[1])+'</span>'+(e.statusNote?'<span class="tag" title="status note">'+esc(e.statusNote)+'</span>':'')+e.evidenceTypes.map(function(t){return'<span class="tag">'+esc(t)+'</span>';}).join('')+'</div>';
 h+='<p><b>Date:</b> '+yr(e.start)+(e.end!=null?' – '+yr(e.end):'')+(e.dateNote?' <i>('+esc(e.dateNote)+')</i>':'')+'</p>';
 h+='<div class="cols"><div><b>Mainstream view</b><p>'+esc(e.mainstream)+'</p></div><div><b>Alternative views</b>'+(e.alternatives.length?e.alternatives.map(function(a){return'<p><i>'+esc(a.label)+':</i> '+esc(a.text)+'</p>';}).join(''):'<p>(none listed)</p>')+'</div></div>';
 if(e.changed)h+='<div class="changed"><b>How understanding changed</b><p>'+esc(e.changed)+'</p></div>';
 var md=e.media||[];md.forEach(function(m){if(m.type==='image')h+='<figure><img src="'+esc(m.url)+'" alt="'+esc(m.title)+'" loading="lazy"><figcaption>'+esc(m.author)+', <a href="'+esc(m.page)+'" target="_blank" rel="noopener">'+esc(m.license)+', via Wikimedia Commons</a></figcaption></figure>';});
 md.forEach(function(m){if(m.type==='video')h+='<p class="vid">&#9654; <a href="'+esc(m.url)+'" target="_blank" rel="noopener">'+esc(m.title)+'</a><br><small>YouTube: '+esc(m.channel)+'</small></p>';});
 h+='<h4>Sources ('+e.sources.length+')</h4><ul>'+e.sources.map(function(s){var u=s.doi?'https://doi.org/'+s.doi:s.url;return'<li>'+esc(s.authors?s.authors+' ('+s.year+'). ':'')+'<a href="'+esc(u)+'" target="_blank" rel="noopener">'+esc(s.title)+'</a> ['+esc(s.type)+']</li>';}).join('')+'</ul>';
 content.innerHTML=h;side.classList.add('open');side.scrollTop=0;}
function hitObj(mx,my){var best=null,bd=1e9,lab=null,ld=1e9;
 hits.forEach(function(h){
  if(h.cluster&&h.lx0!=null&&mx>=h.lx0&&mx<=h.lx1&&my>=h.ly0&&my<=h.ly1){var d0=Math.abs(mx-h.ax);if(d0<ld){ld=d0;lab=h;}}
  if(mx>=h.x0&&mx<=h.x1&&my>=h.y0&&my<=h.y1){var d=Math.abs(mx-h.ax);if(h.cluster)d+=0.5;if(d<bd){bd=d;best=h;}}});
 return best||lab;}
function hitAt(cx,cy){var p=clientToCanvas(cx,cy),best=hitObj(p.x,p.y);if(!best)return;hideTip();if(best.cluster)clusterClick(best.cluster);else show(best.e);}
function hideTip(){if(tip)tip.style.display='none';}
function showTip(cl,mx,my){if(!tip)return;var es=cl.es,names=es.slice().sort(function(m,n){return(m.priority||2)-(n.priority||2)||m.start-n.start;}).slice(0,3).map(function(e){return esc(e.title.length>46?e.title.slice(0,45)+'…':e.title);});
 tip.innerHTML='<b>'+es.length+' entries</b> · '+esc(spanText(es))+'<br>'+names.join('<br>')+(es.length>3?'<br>…':'')+'<br><span style="color:#999">Click to zoom in</span>';
 tip.style.display='block';var tw=tip.offsetWidth,th=tip.offsetHeight;tip.style.left=Math.max(4,Math.min(mx-tw/2,W-tw-4))+'px';tip.style.top=(my-cl.r-th-12>4?my-cl.r-th-12:my+cl.r+12)+'px';}
c.addEventListener('wheel',function(ev){ev.preventDefault();stopAnim();FOCUS=null;var p=evPt(ev),dy=ev.deltaMode===1?ev.deltaY*16:ev.deltaY;
 zoomAt(p.x,Math.exp(Math.max(-1,Math.min(1,dy/300))));},{passive:false});
var drag=null;c.addEventListener('mousedown',function(ev){var p=evPt(ev);stopAnim();FOCUS=null;drag={x:p.x,a:uMin,b:uMax,moved:false};c.style.cursor='grabbing';});
window.addEventListener('mousemove',function(ev){if(!drag){if(ev.target===c&&window.matchMedia&&matchMedia('(hover:hover)').matches){var hp=evPt(ev),ho=hitObj(hp.x,hp.y),hc=ho&&ho.cluster?ho.cluster:null;
   c.style.cursor=(ho?'pointer':'');if(hc!==hoverC){hoverC=hc;if(hc)showTip(hc,hc.x,hp.y);else hideTip();req();}else if(!hc)hideTip();return;}return;}var p=evPt(ev),dx=p.x-drag.x;if(Math.abs(dx)>3)drag.moved=true;var du=dx/W*(drag.b-drag.a);uMin=drag.a+du;uMax=drag.b+du;clamp();req();});
window.addEventListener('mouseup',function(ev){if(drag&&!drag.moved)hitAt(ev.clientX,ev.clientY);drag=null;c.style.cursor='';});
var t=null;
function tstate(ts){var p0=clientToCanvas(ts[0].clientX,ts[0].clientY);
 if(ts.length>1){var p1=clientToCanvas(ts[1].clientX,ts[1].clientY),dx=p0.x-p1.x,dy=p0.y-p1.y;
 return{n:2,x:(p0.x+p1.x)/2,d:Math.max(Math.hypot(dx,dy),10)};}return{n:1,x:p0.x};}
function tbegin(ev,moved){t={s:tstate(ev.touches),a:uMin,b:uMax,moved:moved,sx:ev.touches[0].clientX,sy:ev.touches[0].clientY};}
c.addEventListener('touchstart',function(ev){ev.preventDefault();stopAnim();hideTip();FOCUS=null;tbegin(ev,!!t);},{passive:false});
c.addEventListener('touchmove',function(ev){ev.preventDefault();if(!t)return;var s=tstate(ev.touches);if(s.n!==t.s.n){tbegin(ev,true);return;}
 var span=t.b-t.a;if(s.n===2){var uc=t.a+(W-t.s.x)/W*span,ns=span*t.s.d/s.d;ns=Math.max(MIN_SPAN,Math.min(MAX_SPAN,ns));uMin=uc-(W-s.x)/W*ns;uMax=uMin+ns;t.moved=true;}
 else{var dx=s.x-t.s.x;if(Math.abs(dx)>8)t.moved=true;var du=dx/W*span;uMin=t.a+du;uMax=t.b+du;}clamp();req();},{passive:false});
c.addEventListener('touchend',function(ev){ev.preventDefault();if(!t)return;if(ev.touches.length===0){if(!t.moved)hitAt(t.sx,t.sy);t=null;}else tbegin(ev,true);},{passive:false});
c.addEventListener('touchcancel',function(){t=null;});
c.addEventListener('mouseleave',function(){if(hoverC){hoverC=null;req();}hideTip();});
var fp=document.getElementById('filters');
function grp(title,k,map){var h='<h4>'+title+' <button data-all="'+k+'">All</button><button data-none="'+k+'">None</button></h4><div class="tg">';
 for(var v in map)h+='<label><input type="checkbox" data-k="'+k+'" value="'+v+'"'+(on(k,v)?' checked':'')+'>'+esc(map[v])+'</label>';return h+'</div>';}
function updBtn(){var n=D.entries.filter(visible).length;document.getElementById('fbtn').innerHTML='&#9776; Filters'+(n<D.entries.length?' ('+n+'/'+D.entries.length+')':'')+(F.thread?' &middot; thread: '+esc(F.thread):'');}
function renderFilters(){updBtn();var stm={};for(var s in ST)stm[s]=ST[s][1];
 var th='<h4>Thread (highlight)</h4><select id="thr"><option value="">(none)</option>'+Object.keys(THREADS).sort().map(function(t){return'<option'+(F.thread===t?' selected':'')+'>'+t+'</option>';}).join('')+'</select>';
 var n=D.entries.filter(visible).length;
 fp.querySelector('.body').innerHTML='<p class="cnt">'+n+' of '+D.entries.length+' entries shown</p><button id="fall">Show everything</button>'+grp('Type','lane',LANES)+grp('Status','st',stm)+grp('Categories','cat',CATS)+th;}
fp.addEventListener('change',function(ev){var t=ev.target;if(t.id==='thr')F.thread=t.value;else if(t.dataset.k)F[t.dataset.k][t.value]=t.checked;save();renderFilters();draw();});
fp.addEventListener('click',function(ev){var t=ev.target,k=t.dataset.all||t.dataset.none,m={lane:LANES,st:ST,cat:CATS}[k];
 if(t.id==='fall'){F={cat:{},st:{},lane:{},thread:''};}else if(m){for(var v in m)F[k][v]=!!t.dataset.all;}else if(t.id==='fclose')fp.classList.remove('open');else return;save();renderFilters();draw();});
document.getElementById('fbtn').onclick=function(){renderFilters();fp.classList.toggle('open');};

function syncRotBtn(){
  var b=document.getElementById('rotbtn');if(!b)return;
  var on=cssRotated||nativeLocked;
  b.setAttribute('aria-pressed',on?'true':'false');
  b.classList.toggle('on',on);
  b.title=on?'Return to portrait':'Rotate to landscape';
  b.innerHTML=on?'&#8635; Done':'&#8635; Rotate';
  updateChrome();
}
function applyCssRotate(on){
  cssRotated=!!on;
  document.documentElement.classList.toggle('tl-rotated',cssRotated);
  syncRotBtn();
  onLayoutChange();
}
function exitFullscreen(){
  try{if(document.exitFullscreen&&(document.fullscreenElement||document.webkitFullscreenElement))document.exitFullscreen();}catch(_){}
  try{if(document.webkitExitFullscreen&&document.webkitFullscreenElement)document.webkitExitFullscreen();}catch(_){}
}
function enterRotate(){
  var root=document.documentElement,p=null;
  try{
    if(root.requestFullscreen)p=root.requestFullscreen();
    else if(root.webkitRequestFullscreen)p=root.webkitRequestFullscreen();
  }catch(_){p=null;}
  Promise.resolve(p).then(function(){
    if(screen.orientation&&screen.orientation.lock)return screen.orientation.lock('landscape');
    throw new Error('no orientation lock');
  }).then(function(){
    nativeLocked=true;cssRotated=false;
    document.documentElement.classList.remove('tl-rotated');
    syncRotBtn();onLayoutChange();
  }).catch(function(){
    exitFullscreen();
    // CSS fallback only in a portrait viewport; already-landscape just no-ops.
    if(window.innerHeight>=window.innerWidth)applyCssRotate(true);
    else syncRotBtn();
  });
}
function exitRotate(){
  if(nativeLocked){
    try{if(screen.orientation&&screen.orientation.unlock)screen.orientation.unlock();}catch(_){}
    nativeLocked=false;
    exitFullscreen();
  }
  if(cssRotated)applyCssRotate(false);
  else{syncRotBtn();onLayoutChange();}
}
var rotBtn=document.getElementById('rotbtn');
if(rotBtn){
  rotBtn.addEventListener('click',function(ev){
    ev.preventDefault();ev.stopPropagation();
    if(cssRotated||nativeLocked)exitRotate();else enterRotate();
  });
}
function onFsChange(){
  var fs=document.fullscreenElement||document.webkitFullscreenElement;
  if(!fs&&nativeLocked){
    nativeLocked=false;
    try{if(screen.orientation&&screen.orientation.unlock)screen.orientation.unlock();}catch(_){}
    syncRotBtn();onLayoutChange();
  }
}
document.addEventListener('fullscreenchange',onFsChange);
document.addEventListener('webkitfullscreenchange',onFsChange);

window.addEventListener('resize',onLayoutChange);
window.addEventListener('orientationchange',onLayoutChange);
if(screen.orientation&&screen.orientation.addEventListener)screen.orientation.addEventListener('change',onLayoutChange);
if(window.visualViewport){
  visualViewport.addEventListener('resize',onLayoutChange);
}
window.addEventListener('pageshow',onLayoutChange);
window.TL={filters:function(){return F;},view:function(a,b){if(a!=null){uMin=a;uMax=b;clamp();draw();}return[uMin,uMax];},yearToU:toU,clientToCanvas:clientToCanvas,resize:resize,isCssRotated:isCssRotated,clusters:function(){return CLUSTERS.map(function(c){return{x:c.x,r:c.r,n:c.es.length,ids:c.es.map(function(e){return e.id;})};});},hits:function(){return hits.length;}};
// ---------- quick search ----------
(function(){
var box=document.getElementById('searchbox'),inp=document.getElementById('sq'),res=document.getElementById('sres'),sbtn=document.getElementById('sbtn');
if(!box||!inp)return;
function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
var IDX=D.entries.map(function(e){return{e:e,t:norm(e.title),o:norm([(e.categories||[]).map(function(c){return CATS[c]||c;}).join(' '),(e.threads||[]).join(' ').replace(/-/g,' '),e.dateNote||''].join(' '))};});
var matches=[],sel=0;
function rx(k){return new RegExp('\\b'+k.replace(/[.*+?^\${}()|[\]\\]/g,'\\$&'));}
function search(q){q=norm(q).trim();if(!q)return[];var toks=q.split(/\s+/),out=[];
  IDX.forEach(function(r){var sc=0,ok=true;for(var i=0;i<toks.length;i++){var k=toks[i];
    if(r.t.indexOf(k)===0)sc+=3;else if(rx(k).test(r.t))sc+=2.5;else if(r.t.indexOf(k)>=0)sc+=2;else if(r.o.indexOf(k)>=0)sc+=1;else{ok=false;break;}}
    if(ok){if(r.t===q)sc+=5;sc-=(r.e.priority||2)*0.1;out.push([sc,r.e]);}});
  out.sort(function(a,b){return b[0]-a[0]||a[1].start-b[1].start;});return out.slice(0,14).map(function(p){return p[1];});}
function render(){var q=inp.value.trim();
  if(!q){res.classList.remove('open');res.innerHTML='';matches=[];return;}
  matches=search(q);sel=0;
  if(!matches.length){res.innerHTML='<div class="sempty">No entries match</div>';}
  else res.innerHTML=matches.map(function(e,i){return'<button type="button" class="sitem'+(i===sel?' sel':'')+'" role="option" data-i="'+i+'"><span class="sd" style="background:'+(ST[e.status]||['#ccc'])[0]+'"></span><span class="st">'+esc(e.title)+'</span><span class="sy">'+yr(e.start)+'</span></button>';}).join('');
  res.classList.add('open');}
function mark(){var bs=res.querySelectorAll('.sitem');for(var i=0;i<bs.length;i++)bs[i].classList.toggle('sel',i===sel);if(bs[sel])bs[sel].scrollIntoView({block:'nearest'});}
function closeRes(){res.classList.remove('open');}
function collapse(){closeRes();box.classList.remove('open');}
function go(e){if(!e)return;collapse();inp.value='';inp.blur();
  if(F.thread&&(e.threads||[]).indexOf(F.thread)<0){F.thread='';save();updBtn();}
  var u=toU(e.start),span=uMax-uMin;
  var nd=Infinity;D.entries.forEach(function(o){if(o===e||!visible(o))return;var d=Math.abs(toU(o.start)-u);if(d>1e-9&&d<nd)nd=d;});
  var want=isFinite(nd)?nd*W/(clGap()*3):span;want=Math.max(MIN_SPAN*1.5,Math.min(want,0.6));
  var ts=Math.min(span,want);
  FOCUS=e.id;
  animateTo(u-ts/2,u+ts/2);
  show(e);
}
function focusSearch(){box.classList.add('open');inp.focus();if(inp.value)render();}
sbtn.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();if(box.classList.contains('open')){collapse();}else focusSearch();});
inp.addEventListener('input',render);
inp.addEventListener('focus',function(){box.classList.add('open');if(inp.value.trim())render();});
inp.addEventListener('keydown',function(ev){
  if(ev.key==='ArrowDown'&&matches.length){ev.preventDefault();sel=(sel+1)%matches.length;mark();}
  else if(ev.key==='ArrowUp'&&matches.length){ev.preventDefault();sel=(sel-1+matches.length)%matches.length;mark();}
  else if(ev.key==='Enter'){ev.preventDefault();if(matches.length)go(matches[sel]||matches[0]);}
  else if(ev.key==='Escape'){ev.preventDefault();ev.stopPropagation();if(res.classList.contains('open'))closeRes();else{inp.value='';collapse();inp.blur();}}
});
res.addEventListener('mousedown',function(ev){ev.preventDefault();});
res.addEventListener('click',function(ev){var b=ev.target.closest('.sitem');if(b)go(matches[+b.dataset.i]);});
document.addEventListener('pointerdown',function(ev){if(!box.contains(ev.target))collapse();},true);
document.addEventListener('keydown',function(ev){
  var tag=(document.activeElement&&document.activeElement.tagName)||'';
  if((ev.key==='k'||ev.key==='K')&&(ev.ctrlKey||ev.metaKey)){ev.preventDefault();focusSearch();inp.select();}
  else if(ev.key==='/'&&tag!=='INPUT'&&tag!=='TEXTAREA'&&tag!=='SELECT'){ev.preventDefault();focusSearch();}
  else if(ev.key==='Escape'&&res.classList.contains('open')){collapse();}
});
window.TLSEARCH={go:go,search:search};
})();
updBtn();syncRotBtn();onLayoutChange();
})();
