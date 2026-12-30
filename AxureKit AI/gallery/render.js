const lib=/*BUNDLE*/;
const $=id=>document.getElementById(id),main=document.querySelector('main'),side=document.querySelector('aside'),article=document.querySelector('article'),s=$('scene');
const {parts,tokens,chapters}=lib;
let current=lib.variants[tokens.theme],pages=current.pages,state={...lib.initial},page='home',mode='live',selected={},focusBack=null;
const keys=Object.keys(pages);
function append(tag,t='',to=article,cls=''){const e=document.createElement(tag);e.textContent=t;e.className=cls;to.append(e);return e}
function button(t,fn,cls='blue',to=article){const el=append('button',t,to,cls);el.onclick=fn;return el}
for(const [k,opt] of Object.entries(tokens.themes))$('theme').add(new Option(opt.name,k))
$('theme').value=tokens.theme;
for(const [name,slugs] of Object.entries(lib.groups)){
 const g=append('optgroup','',$('jump'));g.label=name;for(const k of slugs.split(' '))g.append(new Option(pages[k].title,k))
}
const fieldValue=el=>el.matches('input[type=checkbox],input[type=radio]')?el.checked:el.matches('select,input')?el.value:el.textContent;
const find=k=>s.querySelector('#'+CSS.escape(k));
function fit(){
 const full=document.fullscreenElement===$('frame');const sc=full?Math.min(innerWidth/1440,innerHeight/900):Math.min(1.25,Math.max(720,innerWidth-32)/1440);
 $('frame').style.width=sc*1440+'px';$('frame').style.height=sc*900+'px';s.style.transform=(full?'translate('+(-720*sc)+'px,'+(-450*sc)+'px) ':'')+'scale('+sc+')';
 for(const el of document.querySelectorAll('.paper')){const box=el.firstChild,ratio=Math.min(1,(el.clientWidth-2)/Number(box.dataset.width));if(ratio<=0)continue;box.style.transform='scale('+ratio+')';el.style.height=(box.dataset.height*ratio+2)+'px'}
}
window.addEventListener('resize',fit)
function expr(t){
 if(typeof t!=='string'||!t.startsWith('='))return t;
 return t.slice(1).split(' + ').map(k=>k.startsWith('var.')?state[k.slice(4)]:k.startsWith('@')?fieldValue(find(k.slice(1))):k.slice(1,-1)).reduce((a,b)=>a+b)
}
function match(text){
 return text.slice(1).split(' || ').some(group=>group.split(' && ').every(test=>{
 const [a,b]=test.split(' == ');return expr('='+a)===(b==='true'?true:b==='false'?false:b.slice(1,-1))}))
}
function overlay(key,on){
 const el=find(key);el.hidden=!on;
 if(!['modal','confirm'].includes(key))return;
 $('shade').hidden=!on;
 for(const child of s.children)if(child.id!==key&&child.id!=='shade')child.inert=on
 if(on){focusBack=document.activeElement;el.querySelector('button')?.focus()}
 else focusBack?.focus()
}
function update(out,val){
 if(out.matches('input[type=checkbox],input[type=radio]'))out.checked=val
 else if(out.matches('input,select'))out.value=val;
 else{out.textContent=val;out.title=val}
 if(['error','modal_tip','range_error'].includes(out.id))out.style.color=/通过|已分派|成功/.test(val)?current.colors.green:current.colors.red
}
function run(actions){
 if(actions.cases)return run(actions.cases.find(o=>o.else||match(o.when)).do)
 for(const a of actions){
  if(a.goto){draw(a.goto);return}
  if(a.set)for(const [key,v] of Object.entries(a.set)){
   if(key.startsWith('$'))state[key.slice(1)]=expr(v);else update(find(key.slice(1)),expr(v))
  }
  if(['show','hide'].includes(a.type))overlay(a.target,a.type==='show');
  if(['disable','enable'].includes(a.type))find(a.target).disabled=a.type==='disable'
 }
}
function localFile(root){
 const file=document.createElement('input');file.type='file';file.accept='.xlsx,.csv';
 file.onchange=()=>{let f=file.files[0];if(!f)return;
 const label=root.querySelector('[data-key="file_label"]');
 if(!/\.(xlsx|csv)$/i.test(f.name)||f.size>10*1024*1024){update(label,'尚未选择    /    XLSX、CSV，最大 10 MB');const error=root.querySelector('[data-key="error"]');if(error)update(error,'仅支持 10 MB 以内的 XLSX 或 CSV。');else label.title='文件格式或大小有误';return}
 update(label,'已选择    /    '+f.name+'    ·    本地演示');
 const error=root.querySelector('[data-key="error"]');if(error)update(error,'文件已选择，后续使用模拟数据。')};
 file.click()
}
function render(a,parent,scope=''){
 const choice=['combobox','listbox'].includes(a.kind),check=['checkbox','radio'].includes(a.kind)
 const el=document.createElement(choice?'select':check?'label':a.kind==='input'?'input':a.kind==='button'?'button':'div');
 el.id=scope+a.id;el.dataset.key=a.id;el.className='el';el.hidden=a.visible===false;
 Object.assign(el.style,{left:a.x+'px',top:a.y+'px',width:a.w+'px',height:a.h+'px',background:a.fill||(choice?'#fff':'transparent'),borderRadius:(a.radius||0)+'px',color:a.color||current.colors.text,fontSize:(a.fontSize||14)+'px',fontWeight:a.fontWeight||400})
 if(a.kind==='sparkline'){
  const lo=Math.min(...a.points),span=Math.max(1e-6,Math.max(...a.points)-lo)
  const svg=document.createElementNS('http://www.w3.org/2000/svg','svg'),line=document.createElementNS(svg.namespaceURI,'polyline')
  svg.setAttribute('viewBox',[0,0,a.w,a.h].join(' '));svg.setAttribute('width',a.w);svg.setAttribute('height',a.h)
  line.setAttribute('points',a.points.map((v,i)=>[4+(a.w-8)*i/(a.points.length-1),5+(a.h-10)*(1-(v-lo)/span)].join(',')).join(' '))
  line.setAttribute('stroke',a.color);line.setAttribute('stroke-width',a.strokeWidth);line.setAttribute('fill','none');svg.append(line);el.append(svg)
  el.setAttribute('aria-label','趋势 '+a.points.join('、'));el.role='img'
 }
 if(a.stroke)el.style.border='1px solid '+a.stroke;
 if(a.kind==='input'){el.placeholder=a.placeholder;el.value=a.value;el.setAttribute('aria-label',a.placeholder);el.disabled=!!a.disabled}
 if(choice){el.setAttribute('aria-label',a.id);for(const opt of a.options)el.add(new Option(opt,opt));el.selectedIndex=a.selectedIndex||0;if(a.kind==='listbox')el.size=a.options.length}
 if(check){el.id=scope+'wrap_'+a.id;let field=append('input','',el);field.type=a.kind;field.id=scope+a.id;field.name=scope+(a.group||a.id);field.checked=a.checked;el.append(a.text)}
 if(a.kind==='label'){el.textContent=expr(a.text);el.style.justifyContent=({left:'flex-start',right:'flex-end',center:'center'})[a.align];el.title=el.textContent}
 if(a.kind==='button'){el.textContent=a.text;el.style.setProperty('--hover',a.styles.hover.fill)
  el.onclick=()=>{
   if(a.id==='choose_file'){localFile(scope?parent:s);return}
   if(!scope){run(a.click);return}
   if(scope.startsWith('page_')){openPage(a.click?.[0]?.goto||page);return}
   if(['sample_file','remove_file'].includes(a.id)){update(parent.querySelector('[data-key=file_label]'),a.click[0].set['@file_label']);return}
   if(a.id.startsWith('nav_')){drawSampleNav(a.id.slice(4));return}
   if(['collapse','expand'].includes(a.id)){parent.querySelector('[data-key=branches]').hidden=a.id==='collapse';return}
   if(a.id.endsWith('_reset')){parent.querySelectorAll('input').forEach(e=>e.value='');parent.querySelectorAll('select').forEach(e=>e.selectedIndex=0);return}
   if(scope.startsWith('part_'))launchPart(parts[selected.components||0]);
  }
 }
 if(a.children){
  if(['confirm','modal'].includes(a.id)){el.role='dialog';el.setAttribute('aria-modal','true');el.setAttribute('aria-label','确认操作');el.classList.add('popup')}
  for(const ch of a.children)render(ch,el,scope)
 }
 parent.append(el)
}
function draw(k,sample=false){
 page=k;$('jump').value=k;s.replaceChildren();s.dataset.page=k;
 if(sample&&['review','closed','feedback','detail'].includes(k)){
  Object.assign(state,{status:'待反馈',cause:'尚未提交',action:'尚未提交',reason:'暂无',final:''});
  if(k==='review'||k==='closed')Object.assign(state,{cause:'11 月绩效补发跨期入账',action:'核对补发批次，并补充预算调整说明。',status:k==='review'?'待复核':'已办结',final:k==='closed'?'核查材料已归档。':''})
 }
 s.style.background=current.colors.bg;s.style.fontFamily=tokens.font+', sans-serif';
 let shade=append('div','',s);shade.id='shade';shade.hidden=true;
 for(const a of pages[k].items)render(a,s);
 $('tip').textContent=({home:'点击「查看预警详情」体验整改与复核。顶部「应用中心」可进入合同、任务、人员、权限等业务。',ledger:'试试预警编号 YJ-2026-1128。其他编号进入空状态。',feedback:'当前为所属单位经办岗。退回后请重新填写两项内容。',review:'试试不填意见退回，或点击复核通过后取消。',risk:'可尝试 HT-008、组合筛选、金额升降序和批量分派。',upload:'文件内容不会读取或上传。校验明细为固定样例。',org:'本页组织层级为示意。可操作的组织树在「应用中心 → 人员名册」。'})[k]||'演示数据仅在本次会话生效，可从上方下拉框直达其他页面。';
 syncBoards()
 fit()
}
function openPage(k){switchMode('live');draw(k,true);window.scrollTo(0,0)}
function launchPart(x){openPage(x.example);if(x.variant&&find(x.variant))find(x.variant).click()}
document.addEventListener('keydown',e=>{if(e.key==='Escape')for(const [a,b] of [['confirm','cancel_confirm'],['modal','modal_cancel']])if(find(a)&&!find(a).hidden)find(b).click()})
function specimen(items,scope,host,full=false){
 const minX=Math.min(...items.map(a=>a.x)),minY=Math.min(...items.map(a=>a.y))
 const w=Math.max(...items.map(a=>a.x+a.w))-minX,h=Math.max(...items.map(a=>a.y+a.h))-minY
 const holder=append('div','',host,'paper');const box=append('div','',holder,'art')
 box.dataset.width=w;box.dataset.height=h;box.style.width=w+'px';box.style.height=h+'px';if(full)box.style.background=current.colors.bg;
 for(const a of items)render({...a,x:a.x-minX,y:a.y-minY},box,scope);
 if(full)box.inert=true;
 fit()
}
function drawSampleNav(k){
 const h=$('navSample');if(!h)return;h.replaceChildren()
 const nav=pages[k].items.filter(x=>x.y<68)
 specimen(nav,'part_',h);
 const zoom=append('div','',h,'navZoom');
 const selectedLink=nav.find(x=>x.id==='nav_'+k)
 if(selectedLink){
 const start=Math.min(284+4*98,Math.max(284,selectedLink.x-98))
 specimen(nav.filter(a=>a.x>=start&&a.x<start+392),'zoom_',zoom)
 }
}
