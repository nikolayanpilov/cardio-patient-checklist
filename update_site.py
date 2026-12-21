from pathlib import Path
p=Path('_site/index.html')
s=p.read_text(encoding='utf-8')
a=s.index("fields(block(a,'Показатели и дренажи'),q,")
b=s.index("fields(block(a,'Особенности'),q",a)
s=s[:a]+"duty(a,q);fields(block(a,'Анализы'),q,['Hb','HCT','PLT','WBC','Креатинин','Билирубин','Амилаза','Глюкоза','АСТ','АЛТ','АЧТВ','МНО','Тропонин I','pH','Лактат']);fields(block(a,'ЭКГ'),q,['Ритм ЭКГ','ЧСС на ЭКГ','ST–T','НРС']);fields(block(a,'Исследования'),q,[note('УЗИ')]);"+s[b:]
s=s.replace("names.forEach((s,i)=>btn(n,s,()=>{tab=i;rev=null;render()},tab===i))","names.forEach((s,i)=>{if(i!==2)btn(n,s,()=>{tab=i;rev=null;render()},tab===i)})").replace("btn(c,'+ Пациент',","btn(c,'+ Пациент: '+names[tab],")
s=s.replace('let group=(t,a)=>fields(block(v,t),o,a)',"let group=(t,a)=>{let g=block(v,t,false);g.classList.add('icu-list');fields(g,o,a)}").replace("let g=block(v,'Дренажи');let list","let g=block(v,'Дренажи',false);let list").replace("let g=block(v,title), w=","let g=block(v,title,false), w=")
s=s.replace('</style>','.icu-list{grid-template-columns:1fr;gap:0}.icu-list>label{padding:9px 0;border-bottom:1px solid #e3eaef}.icu-list>label:not(.wide){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center}.icu-list input,.icu-list select{width:100%;min-width:0}</style>')
js='''function duty(v,o){
 const g=block(v,'Показатели и дренажи');
 const defs=[['rr','ЧДД, в мин',1,200,1],['sat','SpO₂, %',1,100,1],['temp','Температура, °C',20,50,.1],['sbp','Систолическое АД, мм рт. ст.',1,400,1],['hr','ЧСС, в мин',1,350,1]];
 const xs=defs.map(([k,t,min,max,step])=>{let i=field(g,o,k,t,'number');Object.assign(i,{min,max,step});return i});
 const oxy=field(g,o,'oxygen','Дополнительный кислород','select','Нет|Да'), con=field(g,o,'consciousness','Изменение уровня сознания','select','Нет|Да');
 fields(g,o,['АД, мм рт. ст.','ЦВД (значение и единицы)','Диурез (объём и период)',note('Дренажи')]);
 const out=el('output','',g);out.className='wide';out.setAttribute('aria-live','polite');
 el('small','NEWS по приложенному протоколу: дополнительный кислород = 1 балл. Не заменяет клиническую оценку.',g).className='wide';
 function calc(){
  if(xs.some(i=>i.value===''||!i.validity.valid)||!oxy.value||!con.value){out.textContent='NEWS: заполните все 7 параметров корректными значениями';return}
  const [r,s,t,b,h]=xs.map(i=>i.valueAsNumber);
  const pts=[r<=8?3:r<=11?1:r<=20?0:r<=24?2:3,s<=91?3:s<=93?2:s<=95?1:0,t<=35?3:t<=36?1:t<=38?0:t<=39?1:2,b<=90?3:b<=100?2:b<=110?1:b<=219?0:3,h<=40?3:h<=50?1:h<=90?0:h<=110?1:h<=130?2:3,oxy.value==='Да'?1:0,con.value==='Да'?3:0];
  const sum=pts.reduce((x,y)=>x+y,0);
  const result=sum>=7?'Высокий балл':sum>=5?'Средний балл':pts.includes(3)?'Средний критерий: один параметр = 3 балла':sum?'Низкий балл':'0 баллов (категория в памятке не указана)';
  out.textContent='NEWS: '+sum+' · '+result+' | '+['ЧДД','SpO₂','Температура','САД','ЧСС','Кислород','Сознание'].map((l,i)=>l+': '+pts[i]).join(' · ');
 }
 [...xs,oxy,con].forEach(i=>i.addEventListener('input',calc));calc();
}
'''
s=s.replace('function icu(v,o)',js+'function icu(v,o)',1)
p.write_text(s,encoding='utf-8')
