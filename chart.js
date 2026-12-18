const $=s=>document.querySelector(s), names="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
let mode="equal", index=11, group="all", rows=[];
const pct=(n,d)=>d?(100*n/d).toFixed(1)+"%":"—";
const keys=["words","github","prior"], colors=["#1748d8","#00695d","#bb4221"];
function buttons(sel,attr,val){
 document.querySelectorAll(sel).forEach(b=>b.setAttribute("aria-pressed",b.dataset[attr]==val));
}
function draw(){
 const a=rows.filter(r=>r.period==mode), selected=a[index];
 const W=Math.round($("#plot").clientWidth), H=W<500?205:258, dx=(W-57)/11;
 const X=i=>39+i*dx, Y=v=>H-24-(H-45)*v/.4;
 let svg='<svg role="img" aria-label="Monthly percentage of claims by signal. Choose any month below for counts." viewBox="0 0 '+W+' '+H+'">';
 for(let p=0;p<=40;p+=10){
  const y=Y(p/100);
  svg+='<text x="0" y="'+(y+4)+'">'+p+'%</text><path stroke="#d8e2de" d="M32 '+y+'H'+W+'"/>';
 }
 svg+='<rect x="'+(X(index)-Math.min(17,dx*.48))+'" y="6" width="'+Math.min(34,dx*.96)+'" height="'+(H-20)+'" rx="6" fill="#1748d80d"/>';
 keys.forEach((key,j)=>{
  let pts=a.map((r,i)=>[X(i),Y(r[key]/r.total),i]).filter(p=>a[p[2]].total);
  let path="M"+pts.map(p=>p.slice(0,2).join(",")).join("L");
  if(!j)svg+='<path d="'+path+'V'+Y(0)+'H'+pts[0][0]+'Z" fill="#1748d80a"/>';
  svg+='<path d="'+path+'" stroke="'+colors[j]+'" stroke-width="'+(j?2.5:3.5)+'" fill="none" stroke-linejoin="round"/>';
  pts.forEach(([x,y,i])=>{
   const s=i===index?5:3;
   svg+='<g transform="translate('+x+' '+y+') rotate('+(j===2?45:0)+')" stroke="white" fill="'+colors[j]+'">'+(j?'<rect x="'+(-s)+'" y="'+(-s)+'" width="'+2*s+'" height="'+2*s+'"/>':'<circle r="'+s+'"/>')+'</g>';
  });
 });
 a.forEach((r,i)=>{
  svg+='<text text-anchor="middle" x="'+X(i)+'" y="'+(H-4)+'">'+(W<520?names[i][0]:names[i])+'</text><rect class="hot" data-i="'+i+'" x="'+(X(i)-dx*.5)+'" y="0" width="'+dx+'" height="'+H+'"><title>'+names[i]+" • "+keys.map(k=>k+" "+pct(r[k],r.total)).join(", ")+'</title></rect>';
 });
 $("#plot").innerHTML=svg+'</svg>';
 $("#range").textContent=mode==="month"?"UTC • December through 18th":"UTC • Days 1–18, same cutoff";
 let labels=["keywords","GitHub","after disclosure"];
 $("#readout").innerHTML="<div><b>"+selected.total+"</b>"+names[index]+" claims</div>"+keys.map((k,j)=>"<div><b>"+pct(selected[k],selected.total)+"</b>"+selected[k]+" "+labels[j]+"</div>").join("");
 buttons("[data-mode]","mode",mode);buttons("#months button","i",index);
}
function bar(m,a,b,msg){
 return '<div class="bar"><b>'+m+'</b><div class="track"><i style="width:'+a+'%"></i><i style="width:'+b+'%"></i></div><span>'+msg+'</span></div>';
}
function update(){
 const a=rows.filter(r=>r.period==="equal"&&r.month>=11);
 $("#bars").innerHTML=a.map(r=>{
  let [n,d]=group==="all"?[r.words,r.total]:group==="echo"?[r.echo,r.prompted]:[r.words-r.echo,r.total-r.prompted];
  return bar(names[r.month-1],100*n/d,0,n+"/"+d+" · "+pct(n,d));
 }).join("");
 $("#cohort").innerHTML=a.map(r=>{
  let n=r.prior-r.anchor,t=$("#omit").checked?0:r.anchor;
  return bar(names[r.month-1],n/1.1,t/1.1,(n+t)+" claims"+(t?" (+59)":""));
 }).join("");
 buttons("[data-group]","group",group);
}
fetch("months.csv").then(r=>r.text()).then(s=>{
 let [head,...lines]=s.trim().split(/\r?\n/);const fields=head.split(",");
 rows=lines.map(l=>Object.fromEntries(l.split(",").map((v,i)=>[fields[i],i===1?v:+v])));
 if(rows.length!==24)throw Error();
 $("#months").innerHTML=names.map((m,i)=>'<button data-i="'+i+'">'+m+'</button>').join("");
 document.addEventListener("click",e=>{
  const d=e.target.closest("[data-i],[data-mode],[data-group]")?.dataset;
  if(!d)return;
  if(d.mode)mode=d.mode;
  if(d.i!=null)index=+d.i;
  if(d.group)group=d.group;
  draw();update();
 });
 $("#omit").onchange=update;
 window.addEventListener("resize",draw);draw();update();
}).catch(()=>{$("#plot").innerHTML='Chart unavailable. <a href="months.csv">Read the monthly table</a>.'});


