// Optional local acceptance test. Requires Playwright and a local Chromium installation.
const fs=require('node:fs'), {pathToFileURL}=require('node:url'),path=require('node:path'),{chromium}=require('playwright');
const assert=require('node:assert/strict');
(async()=>{
 const output=path.resolve(process.argv[2]||'test-output');
 fs.mkdirSync(output,{recursive:true});
 const browser=await chromium.launch({executablePath:process.env.BROWSER_EXE||'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--disable-background-networking','--no-first-run']});
 try{
 const p=await browser.newPage({viewport:{width:1028,height:1269}});p.setDefaultTimeout(2300);
 p.on('pageerror',e=>{console.error(e);process.exitCode=1});
 await p.goto(pathToFileURL(path.resolve('index.html')).href);
 const snap=async name=>p.screenshot({path:path.join(output,name+'.png')});
 await p.click('#boards');assert.equal(await p.getAttribute('#scene','data-page'),'cockpit')
 assert(await p.evaluate(()=>document.querySelector('header').scrollWidth<=innerWidth))
 await p.click('#charts');await snap('chartSample');await p.click('#boards');await p.click('#recipe')
 await p.click('#components');await p.locator('aside .navList button').first().click();await snap('navigation');
 for(let name of ['操作按钮','表单录入','新增任务弹窗','组织树','文件上传区','数据表格']){
  if(name==='表单录入')name='生效日期';
  await p.getByRole('button',{name,exact:true}).click();await snap(name)
 }
 const count=await p.locator('aside .navList button').count();assert.equal(count,76);
 for(let i=0;i<count;i++){
   const el=p.locator('aside .navList button').nth(i); await el.evaluate(b=>b.click())
   assert(await p.locator('article .stage .el').count()>0)
   let cut=await p.evaluate(()=>[...document.querySelectorAll('article .stage .el')].filter(a=>a.offsetWidth>0&&a.scrollWidth>a.clientWidth+2).map(el=>el.textContent))
   assert.deepEqual(cut,[],await el.innerText())
 }
 await p.click('#spec');await snap('spec');await p.click('#templates');await snap('templates');await p.click('#help');await snap('help');
 assert((await p.locator('article').innerText()).includes('业务定义稿 · 工资预算示例'))
 assert.equal(await p.locator('#docs aside button').first().innerText(),'认识 AxureKit AI')
 assert.equal(await p.locator('#help_what').innerText(),'AxureKit AI 是什么')
 assert.equal(await p.locator('#help_tech + .line + details summary').innerText(),'业务原型稿 · 审批入口示例')
 assert(!/RP\/eric/.test(await p.locator('#docs').innerText()))
 const checkCredits=async()=>{
  assert.equal(await p.locator('#help_what + .guideByline strong').innerText(),'陈广军eric')
  await p.getByRole('button',{name:'技术署名与第三方许可'}).click()
  assert.equal(await p.locator('#help_credits + .line b').innerText(),'技术署名')
  assert.equal((await p.locator('article').innerText()).split('陈广军eric').length,2)
  assert(!/上游项目|上游版权|return_rp|karlmoriaty/.test(await p.locator('article').innerText()))
  assert.equal(await p.locator('#upstreamLicense summary').innerText(),'第三方许可 · MIT')
  assert(!(await p.locator('#upstreamLicense').evaluate(el=>el.open)))
  await snap('credits-collapsed')
  await p.locator('#upstreamLicense summary').click()
  assert.equal(await p.locator('#upstreamLicense pre').textContent(),fs.readFileSync('engine/LICENSE','utf8').replaceAll('\r\n','\n'))
  await snap('credits')
  await p.locator('#upstreamLicense summary').click()
  await p.getByRole('button',{name:'认识 AxureKit AI'}).click()
 }
 await checkCredits()
 const release=fs.readFileSync('share.py','utf8').match(/RELEASE_VERSION = "(V[\d.]+)"/)[1]
 assert.equal(await p.locator('.guideVersion').innerText(),'AxureKit AI · '+release)
 assert.deepEqual(await p.locator('.guideStep summary b').allTextContents(),['P01','P03','P04','P04-C','P05','P03-B','P06','P07','P08','P09'])
 for(const href of await p.locator('article a').evaluateAll(links=>links.map(a=>a.getAttribute('href'))))assert(fs.existsSync(href),href)
 await p.locator('.guideStep summary').first().click()
 assert((await p.locator('.guideStep[open] pre').innerText()).includes('check_env.py'))
 await p.getByText('业务原型稿 · 审批入口示例',{exact:true}).click()
 assert((await p.locator('article details[open]:not(.guideStep) pre').first().innerText()).startsWith('RP/eric target=11 '))
 await p.setViewportSize({width:390,height:844})
 assert(await p.locator('article').evaluate(el=>el.scrollWidth<=el.clientWidth))
 await p.setViewportSize({width:1028,height:1269})
 await p.click('#templates');assert.equal(await p.getByRole('button',{name:'下载业务原型稿'}).count(),1)
 
 const downloadEvent=p.waitForEvent('download')
 await p.getByRole('button',{name:'下载业务原型稿'}).click()
 const asset=await downloadEvent
 assert(fs.readFileSync(await asset.path(),'utf8').startsWith('RP/eric target=11 '))
 assert.equal(asset.suggestedFilename(),'AxureKit AI-业务原型稿-consulting.rp1')
 assert.equal(fs.readFileSync(await asset.path(),'utf8').replaceAll('\r\n','\n'),fs.readFileSync('workbench/source.rp1','utf8').replaceAll('\r\n','\n'))
 await p.click('#resetAll');await p.setViewportSize({width:1440,height:1040})
 for(const opt of await p.locator('#theme option').evaluateAll(a=>a.map(o=>o.value))){
 await p.selectOption('#theme',opt);await p.click('#resetAll');await snap('preview-'+opt)
 const check=async page=>assert.equal(await p.getAttribute('#scene','data-page'),page)
 let passed=0
 for(let test of JSON.parse(fs.readFileSync('workbench/tests.json')).scenarios){
 try{
  await p.click('#resetAll');
  for(const step of test.steps){
    const [key,id]=(step.input||step.click).split('/');await check(key)
    const loc=p.locator('#scene #'+id)
    if(step.input){
      if(typeof step.value==='boolean')await loc.setChecked(step.value);
      else if(await loc.evaluate(n=>n.tagName==='SELECT'))await loc.selectOption({label:step.value})
      else await loc.fill(step.value)
    } else await loc.click()
  }
  await check(test.page);
  for(let [k,exp] of Object.entries(test.assert.widgets||{})){
    let el=p.locator('#scene #'+k.split('/')[1]);assert.equal(await el.evaluate(n=>n.value??n.textContent),exp)
  }
  for(let [k,exp] of Object.entries(test.assert.variables||{}))assert.equal(await p.evaluate(k=>state[k],k),exp);
  passed++
 }catch(e){console.error(test.id,String(e).slice(0,480));process.exitCode=1}
 }
 console.log('passed',opt,passed);assert.equal(passed,63)
 await p.click('#resetAll');
 for(const v of await p.locator('#jump option').evaluateAll(a=>a.map(o=>o.value))){
 await p.selectOption('#jump',v);
 if(['center','draft','transfer','contract','risk','cockpit','monitor','staffing','results','schedule','kanban','wall','october'].includes(v)&&opt==='consulting')await snap(v)
 let clips=await p.locator('#scene .el').evaluateAll(els=>els.filter(a=>a.offsetWidth>0&&a.scrollWidth>a.clientWidth+2).map(a=>a.textContent));assert.deepEqual(clips,[],v)}
 }
 await p.selectOption('#jump','upload')
 for(const name of ['example.txt','example.csv']){
 const pick=p.waitForEvent('filechooser');await p.click('#choose_file')
 await (await pick).setFiles({name,mimeType:'text/plain',buffer:Buffer.from('demo')})
 await p.waitForFunction(n=>n.endsWith('.csv')?document.getElementById('file_label').innerText.includes(n):document.getElementById('error').innerText.includes('仅支持'),name)
 }
 await p.goto(pathToFileURL(path.resolve('看板与驾驶舱.html')).href)
 assert.equal(await p.getAttribute('#scene','data-page'),'cockpit')
 await p.click('#help');assert.equal(await p.locator('#help_what').innerText(),'AxureKit AI 是什么')
 await checkCredits()
 await p.click('#boards');await p.click('#view_wall');await p.click('#wide');await p.waitForFunction(()=>document.fullscreenElement!==null)
 await p.waitForFunction(()=>{const r=document.getElementById('scene').getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1&&r.top>=-1&&r.bottom<=innerHeight+1})
 await snap('fullscreen');await p.evaluate(()=>document.exitFullscreen())
 await p.click('#exit_wall');await p.click('#charts')
 assert.equal(await p.locator('article h1').innerText(),'趋势指标卡')
 await p.click('#spec')
 assert.equal(await p.locator('aside .navList button').count(),18)
 for(let i=14;i<18;i++){await p.locator('aside .navList button').nth(i).click();assert(await p.locator('article .stage .el').count()>0)}
 console.log('local files, boards, full screen and guide ok')
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
