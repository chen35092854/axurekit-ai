function codeBox(title,txt,opened=false){
 let detail=append('details');detail.open=opened;append('summary',title,detail);
 copyText(detail,txt,'复制代码')
}
function copyText(detail,txt,label){
 let copy=button(label,async()=>{try{await navigator.clipboard.writeText(txt);copy.textContent='已复制'}catch{let r=document.createRange();r.selectNodeContents(pre);let s=getSelection();s.removeAllRanges();s.addRange(r);copy.textContent=/Mac/i.test(navigator.platform)?'已选中，请按 ⌘C':'已选中，请按 Ctrl+C'}},"outline",detail)
 const pre=append('pre',txt,detail)
}
function info(label,txt,to=article){const row=append('div','',to,'line');append('b',label,row);append('span',txt,row)}
function exemplify(part,index,forGuide=false){
 const field=append('div','',article,'stage');
 const name=part.key;
 if(name==='header'){field.id='navSample';drawSampleNav('home')}
 else specimen(current.samples[index],forGuide?'guide_':'part_',field)
 if(!forGuide)append('small',name==='header'?'点击导航切换选中态。下方为局部原尺寸。':(['check','radio','choices','field','select','day','period','job_picker','person_picker','formrow','upload','permit'].includes(name)?'可在这里试填或选择。完整流程请进入业务示例。':'此处展示组件样式。进入业务示例可验证完整操作。'))
}
function docs(idx=0){
 const q=side.querySelector('input.search')
 if(side.dataset.mode===mode&&q&&q.value&&side.querySelector('[data-idx="'+idx+'"]')?.hidden){q.value='';q.oninput()}
 selected[mode]=idx;article.replaceChildren()
 const comp=mode==='components',spec=mode==='spec',list=comp?parts:spec?chapters:keys.map(key=>({...pages[key],key,name:pages[key].title})),a=list[idx]
 if(side.dataset.mode!==mode){
  side.replaceChildren();side.dataset.mode=mode;
  append('h3',(comp?'组件样式':spec?'设计规范':'页面与状态')+' · '+list.length,side)
  const search=append('input','',side,'search');search.placeholder=comp?'搜索组件，如上传':'输入名称或类别';search.type='search';search.setAttribute('aria-label',search.placeholder);
  const nav=append('div','',side,'navList');
  for(const group of [...new Set(list.map(it=>it.group))]){
   const block=append('section','',nav);append('h4',group,block)
   list.forEach((it,i)=>{if(it.group===group){let b=button(it.name,()=>{docs(i);window.scrollTo(0,0)},'',block);b.dataset.idx=i;b.dataset.filter=(it.name+it.key+it.group+(it.desc||'')).toLowerCase()}})
  }
  search.oninput=()=>{for(let block of nav.children){for(let btn of block.querySelectorAll('button'))btn.hidden=!btn.dataset.filter.includes(search.value.trim().toLowerCase());block.hidden=!block.querySelector('button:not([hidden])')}}
 }
 for(const b of side.querySelectorAll('button'))b.classList.toggle('sel',Number(b.dataset.idx)===idx)
 const section=append('div','',article,'sectiontop');append('b',a.group,section);append('span',String(idx+1).padStart(2,'0')+' / '+list.length,section);
 append('h1',a.name)
 if(comp){
  append('p',a.desc);append('h2','样式示例');exemplify(a,idx);
  const tools=append('div','',article,'tools')
  button('进入业务示例',()=>launchPart(a),'blue',tools);
  button('查看页面模板',()=>{switchMode('templates',keys.indexOf(a.example))},'outline',tools)
  info('关联页面',pages[a.example].title)
  info('组件位置',a.module+'  ·  Page.'+a.key)
  if(a.call)codeBox('调用示例 · Python',a.call,true)
  codeBox('生成方法 · Python',a.code)
 }else if(spec){
  append('p',a.desc);
  if(idx===0){
   let grid=append('div');grid.id='swatches';
   for(let [k,v] of Object.entries(current.colors)){let node=append('div','',grid);append('i','',node).style.background=v;append('b',k+'  ',node);append('span',v,node)}
  }else{
   let i=parts.findIndex(x=>x.key===a.key);exemplify(parts[i],i,true)
  }
  append('h2','使用与验收');a.lines.forEach((txt,i)=>info('0'+(i+1),txt))
  if(idx===1)for(const [k,v] of Object.entries(tokens.size))append('div',k+'　'+v+' px　数智管控 91.50%').style.cssText='margin:12px 0;font-size:'+v+'px'
  button('查看关联组件',()=>switchMode('components',parts.findIndex(x=>x.key===a.key)))
 }else{
  append('p','RP 11   /   1440 × 900   /   '+tokens.themes[tokens.theme].name)
  const wrap=append('div','',article,'pageDemo');specimen(a.items.filter(n=>n.visible!==false),'page_',wrap,true)
  button('进入交互演示',()=>openPage(a.key))
  button('下载业务原型稿',()=>{const link=document.createElement('a');link.href=URL.createObjectURL(new Blob([current.source],{type:'text/plain;charset=utf-8'}));link.download='AxureKit AI-业务原型稿-'+tokens.theme+'.rp1';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),2000)},'outline')
  append('h2','模板复用')
  info('页面标识','#'+a.key+'　·　'+a.group)
  info('说明','页面片段依赖顶层变量与跨页链接。单独复用时请同步修改跳转目标。')
  codeBox('业务原型稿 · 页面源码',a.src)
 }
 const sel=side.querySelector('.sel')
 if(sel){const nav=side.querySelector('.navList');if(sel.offsetTop<nav.scrollTop||sel.offsetTop+sel.offsetHeight>nav.scrollTop+nav.clientHeight)nav.scrollTop=sel.offsetTop-70}
 fit()
}
function help(){
 side.replaceChildren();side.dataset.mode='help';article.replaceChildren()
 append('h3','使用指南',side)
 const sections=[
  ['what','认识 AxureKit AI'],['use','从需求到原型'],['out','修改与验收'],
  ['dir','项目文件'],['board','模板与组件'],['tech','技术说明'],['credits','技术署名与第三方许可']
 ]
 for(const [id,label] of sections){
  const btn=button(label,()=>$('help_'+id).scrollIntoView({block:'start'}),'',side)
  btn.setAttribute('aria-controls','help_'+id)
 }
 append('small','AxureKit AI · '+lib.release,side,'guideVersion')
 const heading=(id,label)=>{append('h2',label).id='help_'+id}
 const link=(label,href,to,cls='')=>{const a=append('a',label,to,cls);a.href=href}
 const scene=(label,name,to)=>link(label,'操作手册/场景/'+name+'.html',to)
 const prompts=(rows)=>{
  for(const [id,action] of rows){
   const [title,body]=lib.prompts[id]
   const row=append('details','',article,'guideStep')
   const summary=append('summary','',row)
   append('b','P'+id,summary)
   const label=append('span',title.split('（')[0],summary)
   append('small',action,label)
   const txt=/Mac/i.test(navigator.userAgentData?.platform||navigator.platform||'')?
    body.replace(/\bpython (?=-(?:B|X) )/g,'python3 '):body
   copyText(row,txt,'复制提示词')
  }
 }
 const contributor='陈广军eric'
 append('h1','AxureKit AI 是什么').id='help_what'
 const byline=append('p','',article,'guideByline')
 append('span','产品设计与应用验证',byline)
 append('strong',contributor,byline)
 append('p','AxureKit AI 帮助咨询顾问把业务需求制作成可编辑的 Axure RP 11 原型。你可以在 Codex 或 WorkBuddy 中用中文说明业务流程、岗位权限和页面要求，核对 AI 整理的清单，再逐页评审和验证交互。',article,'guideLead')
 const tools=append('div','',article,'tools')
 link('打开操作手册','00-AxureKit AI 使用手册.html',tools,'blue')
 button('查看交互演示',()=>$('live').click(),'outline',tools)
 heading('use','从需求到原型')
 append('p','完整解压团队包，在本地项目或分组中打开对话。操作手册可以自动填写项目参数。也可展开下列步骤，复制提示词，替换【】中的内容后逐条发送。')
 prompts([
  ['01','首次使用或环境变化时检查一次。已通过可直接新建项目。'],
  ['03','建立空白项目，把脱敏的需求、字段、流程和权限资料放入 input/。'],
  ['04','核对页面、字段、岗位和异常分支。客户视觉优先，缺省使用中智标准。'],
  ['04-C','确认页面清单、交互和视觉来源。此步只更新清单。'],
  ['05','一次制作全部已确认页面。打开 review.html 评审，查看 report.md 中的测试结果。']
 ])
 const newLinks=append('div','',article,'guideLinks')
 scene('首次使用','01-首次使用',newLinks)
 scene('新建正式项目','02-新建正式项目',newLinks)
 scene('工资预警练习（资料另取）','06-工资预警练习',newLinks)
 heading('out','修改与验收')
 append('p','已有项目可从 P03-B 接续。有明确修改意见时用 P06。静态稿确认后发送 P07，再按 P08 的清单在 Axure 中实测。')
 prompts([
  ['03-B','只读核对已有项目和最近一次成功的构建。'],
  ['06','提供评审意见。若在 Axure 中手工改过文件，请先说明要保留的修改。'],
  ['07','生成 prototype.rp 并检查文件结构。需要 Axure RP 11 和团队版空白模板。'],
  ['08','测试编辑、保存、重开及关键流程，确认后再留存交付副本。'],
  ['09','遇到问题时提供失败步骤和脱敏报错，必要时对照标准样板排查。']
 ])
 const more=append('div','',article,'guideLinks')
 scene('过程修改','03-过程修改',more)
 scene('生成原型与验收','04-生成原型与验收',more)
 scene('问题排查','05-问题排查',more)
 heading('dir','项目文件')
 append('p','项目保存在 projects/项目代号/。每次生成的结果都在独立的 build/时间戳/ 文件夹中。当前网页只演示标准库，查看自己的项目请打开本次生成的文件。')
 info('input/','本项目的脱敏资料和可选客户视觉。缺图时不从其他目录寻找替代图。')
 info('source.rp1','AI 维护的业务原型稿。请一并保留需求追踪表 matrix.md、范围 scope.json 和用例 tests.json。')
 info('review.html','各页面的静态评审稿。移动时请保留同级 bundle/ 文件夹。')
 info('report.md','离线用例结果和已执行的文件结构检查。实际交互还需在 Axure 中验证。')
 info('prototype.rp','P07 生成的可编辑 Axure 工程。手工修改不会自动同步回源稿。')
 heading('board','模板与组件')
 append('p','原型库提供 '+keys.length+' 个页面与状态、'+parts.length+' 个组件样式示例。按业务需要复用布局和控件，菜单、权限和数据以项目确认清单为准。')
 const browse=append('div','',article,'tools')
 button('浏览页面模板',()=>switchMode('templates'),'outline',browse)
 button('浏览组件',()=>switchMode('components'),'outline',browse)
 button('查看设计规范',()=>switchMode('spec'),'outline',browse)
 button('打开集团驾驶舱',()=>openPage('cockpit'),'outline',browse)
 for(const [label,entries] of [
  ['页面与状态目录',Object.entries(lib.groups).map(([name,slugs])=>[name,slugs.split(' ').map(k=>pages[k].title)])],
  ['组件覆盖范围',[...new Set(parts.map(p=>p.group))].map(g=>[g,parts.filter(p=>p.group===g).map(p=>p.name)])]
 ]){
  const list=append('details');append('summary',label,list)
  for(const [name,items] of entries)info(name,items.join(' · '),list)
 }
 const board=append('details');append('summary','看板与驾驶舱 · 补充需求示例',board)
 copyText(board,lib.boardExample,'复制示例')
 heading('tech','技术说明')
 info('版本','AxureKit AI '+lib.release+'，原型库 V'+tokens.version+'，目标格式为 Axure RP 11。')
 codeBox('业务原型稿 · 审批入口示例',lib.mini)
 codeBox('业务定义稿 · 工资预算示例',JSON.stringify(lib.business,null,2))
 heading('credits','技术署名与第三方许可')
 info('技术署名','eric-ciic · 业务原型稿、场景模板与兼容扩展')
 const notice=append('details');notice.id='upstreamLicense'
 append('summary','第三方许可 · MIT',notice)
 append('pre',lib.upstreamLicense,notice)
}
function switchMode(m,i){
 mode=m;syncBoards();main.hidden=m!=='live';$('docs').hidden=m==='live';
 for(let k of ['live','templates','components','spec','help'])$(k).classList.toggle('sel',m===k);
 if(m==='help')help();else if(m!=='live')docs(i??selected[m]??(m==='templates'?keys.indexOf(page):0));else {syncBoards();fit()}
 window.scrollTo(0,0)
}
for(let m of ['live','templates','components','spec','help'])$(m).onclick=()=>switchMode(m)
$('resetAll').onclick=()=>{state={...lib.initial};switchMode('live');draw('home')}
$('jump').onchange=e=>openPage(e.target.value)
$('theme').onchange=()=>{
 const inputs=[...s.querySelectorAll('input,select')].map(el=>[el.id,fieldValue(el)]);
 const layers=[...s.querySelectorAll('.popup,[data-key=branches],[data-key=filters]')].map(el=>[el.id,!el.hidden])
 tokens.theme=$('theme').value;current=lib.variants[tokens.theme];pages=current.pages;
 const labels=[...s.querySelectorAll('.el:not(label)')].filter(el=>['error','file_label','modal_tip','modal_title','modal_save'].includes(el.id)).map(el=>[el.id,el.textContent])
 draw(page)
 for(const [id,val] of inputs)update(find(id),val)
 for(const [id,val] of layers)overlay(id,val)
 for(const [id,val] of labels)update(find(id),val)
 if(find('modal_text'))find('modal_text').disabled=['inspect','remove'].includes(state.operation)
 if(mode!=='live')switchMode(mode)
}
function syncBoards(){
 const on=mode==='live'&&pages[page].group==='看板与驾驶舱'
 $('boards').classList.toggle('sel',on)
 $('live').classList.toggle('sel',mode==='live'&&!on)
 $('boardlinks').hidden=!on
 if(on)$('tip').textContent=page==='wall'?'会议模式使用固定快照。全屏后按 Esc 退出。':'选择右上方的业务视图，点击明细进入业务页面。月末快照不会随办理结果变化。'
}
$('live').onclick=()=>{if(pages[page].group==='看板与驾驶舱')draw('home');switchMode('live')}
$('boards').onclick=()=>openPage('cockpit')
$('recipe').onclick=()=>switchMode('templates',keys.indexOf(page))
$('charts').onclick=()=>switchMode('components',parts.findIndex(a=>a.key==='kpi_card'))
$('wide').onclick=async()=>{try{await $('frame').requestFullscreen();fit()}catch{$('tip').textContent='当前浏览器未开启全屏权限，请使用浏览器的全屏模式。'}}
document.addEventListener('fullscreenchange',fit)
const initial=location.hash.slice(1);
switchMode(['spec','components','help','templates'].includes(initial)?initial:'live');draw(Object.hasOwn(pages,initial)?initial:(document.documentElement.dataset.start||'home'))
