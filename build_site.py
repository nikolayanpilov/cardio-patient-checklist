from pathlib import Path

html = Path('index.html').read_text(encoding='utf-8')

def patch(old, new):
    global html
    if html.count(old) != 1:
        raise ValueError(f'Unexpected index.html: {old}')
    html = html.replace(old, new, 1)

patch("const key='cardiosurgery_checklist_v1'", "const key='cardiosurgery_checklist_v2'")
anchor = 'const el=(tag,text,parent)=>'
patch(anchor, '''try {
  if (localStorage.getItem(key) === null) {
    const old = JSON.parse(localStorage.getItem('cardiosurgery_checklist_v1') || '[]');
    let next = Date.now();
    const filled = x => x && typeof x === 'object' ? Object.values(x).some(filled) : Boolean(x);
    db = old.flatMap(p => {
      const blocks = [0,1,2,3,4,5].filter(t => filled(p.data?.[t]) || p.logs?.[t]?.length);
      if (!blocks.length || (p.arch && !blocks.includes(0))) blocks.unshift(0);
      return blocks.map(t => ({...p,id:++next,block:t,arch:t === 0 && !!p.arch,data:{[t]:p.data?.[t] || {}},logs:{[t]:p.logs?.[t] || []}}));
    });
    localStorage.setItem(key, JSON.stringify(db));
  }
} catch(e) { document.querySelector('#status').textContent = 'Не удалось перенести старые записи.'; }
''' + anchor)
patch('db.filter(p=>!!p.arch===(tab===6))', 'db.filter(p=>p.block===(tab===6?0:tab)&&!!p.arch===(tab===6))')
patch('let p={id:Date.now(),logs:{},data:{}}', 'let p={id:Math.max(Date.now(),...db.map(x=>x.id+1)),block:tab,logs:{},data:{}}')
patch("btn(c,tab===6?'Вернуть в активные'", "if(tab===0||tab===6)btn(c,tab===6?'Вернуть в активные'")
patch('let arr=tab===6?[0,1,2,3,4,5]:[tab]', 'let arr=tab===6?[0]:[tab]')
patch('let o=p.data[t]??={};if(t===0)', "let o=p.data[t]??={};if(tab!==6&&t!==3&&t!==4)btn(c,'Очистить форму',()=>{if(confirm('Очистить чек-листы и заметки выбранного пациента в этой вкладке? Карточка пациента останется.')){p.data[t]={};save();render()}});if(t===0)")
patch('return o}\nfunction matrix', "if(tab!==6)btn(bar,'Очистить осмотр',()=>{if(confirm('Очистить поля выбранного осмотра? Дата, время и остальные осмотры сохранятся.')){for(let k of Object.keys(o))if(k!=='id'&&k!=='when')delete o[k];save();render()}});return o\nfunction matrix".replace('\\n','\n'))

Path('_site').mkdir(exist_ok=True)
Path('_site/index.html').write_text(html, encoding='utf-8')
