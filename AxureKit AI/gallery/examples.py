"""Gallery specimens share the same Page methods as the RP/1 generator."""
from library.components import Page,goto
from library.controls import show
import inspect
def book(items):
    out=[]
    def entry(group,k,title,desc,page,*calls,variant="",visual=None):
        p=Page.__new__(Page)
        p.lines=[]
        p.items=[]
        for args in calls:
            getattr(p,k)(*args)
        if visual:
            p.items=visual
        fn=getattr(Page,k)
        out.append(dict(group=group,key=k,name=title,desc=desc,example=page,call="\n".join("p."+k+"("+", ".join(map(repr,arg))+")" for arg in calls),code=inspect.getsource(fn),module=fn.__module__.replace(".","/")+".py",items=p.items,variant=variant,fragment="\n".join(a.strip() if not a.strip().startswith('+') else '  '+a.strip() for a in p.lines)))
    def extract(page,key):
        return next(i for i in items[page].items if i["id"]==key)
    def component(k,title,desc,page,*args,**kwargs):entry(group,k,title,desc,page,*args,**kwargs)
    group="导航与布局"
    component("header","集团导航","白底导航与栏目选中态。切换下方示例，可对照八个栏目中的高亮位置。","home",visual=[i for i in items['home'].items if i['y']<68])
    component("sidebar","侧边菜单","适合系统管理等二级模块，当前项用浅色背景标明。","roles",(0,0,216,[('roles','角色权限'),('audit','操作审计'),('draft','任务草稿')],"roles"))
    component("breadcrumb","面包屑","前序层级可返回，末级保留当前标题。","profile",(0,0,[("应用中心","center"),("人员名册","roster"),("人员档案",None)]))
    component("tabs","页签","同一业务对象按任务分组，切换页面时保留清晰的当前位置。","appeal",(0,0,[('base','组织计分表','score'),('edit','复议申请','appeal')],'edit'))
    component("panel","内容面板","标题左对齐，范围、周期和计量单位放在右侧。","org",(0,0,540,116,"部门编制","期末在岗口径  /  人"))
    component("entry","应用入口","将一个跨页面流程组织为单个入口。","center",(0,0,432,"01","风险预警","跨域风险台账、筛选、排序与批量分派","risk"))
    group="基础组件"
    component("btn","操作按钮","主操作、次操作、弱强调、危险和文字操作。危险动作须提供撤销或二次确认。","draft",*[(i%3*156,i//3*56,142,t,'home','b'+str(i),s) for i,(t,s) in enumerate([('提交复核','main'),('取 消','base'),('批量分派','light'),('删除任务','danger'),('查看明细','link')])])
    component("label","文字与数字","页标题、段落标题、正文和补充说明四档层级。","home",*[(0,i*48,410,42,t,c,z,weight) for i,(t,c,z,weight) in enumerate([("工资总额穿透监管","ink",28,700),("所属单位执行情况","ink",18,700),("本期累计发放 10,980 万元","text",14,400),("截至 2026 年 11 月 30 日","muted",13,400)])])
    component("icon","功能图标","以几何形状和字符形成标记，可用于新增、提醒、错误和完成，须配合文字。","upload",*[(i*60,0,a,b) for i,(a,b) in enumerate([('+','brand'),('!','amber'),('×','red'),('✓','green')])])
    component("tag","状态标签","状态用词和色彩同时区分，隐藏数字时保留单位含义。","ledger",*[(i*99,0,label,c) for i,(label,c) in enumerate([('待处理','brand'),('待复核','amber'),('超预算','red'),('已办结','green'),('已撤销','muted')])])
    component("rule","分割线","1 px 的低对比线分隔同级信息。","review",(0,0,500))
    component("rect","色块","使用主题色名而非复制十六进制值。","home",*[(i*78,0,64,42,t,6) for i,t in enumerate(['brand','mark','soft','mint','sand','rose'])])
    component("group_title","分区标题","蓝色短线标识分区，右侧呈现规则或单位。","profile",(0,0,520,"岗位信息","核定编制  /  人"))
    group="搜索与筛选"
    component("searchbox","搜索框与重置","在预警台账中可检索 HT-008、YJ-2026-1128，其他值进入空态。","risk",(0,0,510,"code","输入预警编号","contract","risk"))
    component("filterbar","筛选工具栏","下拉选择、查询与重置。演示数据按部门分两页。","roster",(0,0,640,"filter","部门",["全部部门","技术中心","工程管理部"],"roster2","roster"))
    component("advanced","多条件筛选与展开收起","支持按业务领域、起止日期组合查询，校验倒序区间。","risk",visual=[dict(extract("risk","filters"),x=0,y=0,w=930,visible=True)],variant="advanced")
    component("period","日期区间","选择起始日与截止日。样板使用给定日期列表，未提供完整日历。","risk",(0,0,508,"window",["2026-11-01","2026-11-20"],["2026-11-30","2026-11-10"]),variant="advanced")
    group="表格与数据"
    component("table","数据表格","表头写明金额单位，数值右对齐，状态单独成列。","ledger",(0,0,[172,138,112,118],["单位","预算（万元）","执行率","状态"],[["华东工程公司","4,800","102.50%",("tag","超预算","red")],["技术服务公司","1,200","75.00%",("tag","预算内","green")]],56,(1,2)))
    component("pager","分页","用于小规模样本，点击页码切换固定数据页。","roster",(0,0,["roster","roster2"],0,6))
    component("sortby","排序","按预警超额金额升序或降序，使用两份样板数据视图。","risk",(0,0,166,"按金额升序","ascending"))
    component("batch","批量操作","复选至少一条才允许模拟分派，不连接真实任务队列。","risk",visual=[dict(extract('risk',k),x=x,y=0) for k,x in [('pick1',0),('pick2',100),('batch',218)]])
    component("metric","指标组","金额与单位分开，明确统计范围。","home",(0,0,246,"年度预算（万元）","12,000","集团汇总  /  4 家单位"),(270,0,220,"超预算单位","1 家","超出 120 万元","red"))
    component("bar","进度条","统一基准。超额比较时扩大绘图区，保留预算标线。","home",(0,0,472,.72),(0,28,472,.94,"orange"))
    component("trend","分期对比柱图","使用相同基线比较各期数值，强调最新一期。","contract",(0,0,520,212,[("8 月",360),("10 月",480),("11 月",396)]))
    component("distribution","结构占比条","按各组人数比例分段，配文字图例。","grid",(0,0,498,[("高潜力",5,"brand"),("中潜力",5,"green"),("低潜力",2,"orange")]))
    group="表单录入"
    component("field","单行输入框","可输入文字并查看聚焦状态。","feedback",(0,0,440,"opinion","请输入整改意见"),(0,60,440,"memo","", "已完成预算核对"))
    component("formrow","必填与选填","标签始终可见，必填用星号区分。","appeal",(0,0,480,"explain","复议原因","请说明需要核对的指标"),(0,100,480,"note","补充说明","选填","",False))
    component("select","下拉选择","使用下拉选择控件，选项文本可参与业务判断。","rule",(0,0,360,"chosen",["全部领域","工资总额","采购合同"]))
    component("radio","单选组","同组互斥，默认选择一种办理类型。","transfer",(0,0,156,"normal","mode","常规调岗",True),(170,0,156,"rotation","mode","轮岗培养"))
    component("check","复选框","适合授权项、勾选确认及批量选择。","roles",(0,0,146,"read","汇总查看",True),(150,0,146,"review","办理"),(300,0,146,"export","导出"))
    component("day","生效日期","限定日期选择，适合只允许若干生效日的业务。","transfer",(0,0,362,"effective","生效日期",["2027-01-01","2027-02-01","2027-03-01"]))
    component("choices","列表选择","选项常驻，适合小规模人员或岗位清单。","transfer",(0,0,352,114,"names",["林悦 · HR-018","许明 · HR-022","周禾 · HR-038"]))
    component("readout","只读字段","浅灰背景与普通输入框区分。","transfer",(0,0,460,"申请单位","华东工程公司"))
    component("upload","文件上传区","网页仅在本地检查扩展名与 10 MB 限制。业务原型稿使用模拟文件，后续校验使用内置样本。","upload",(0,0,548))
    component("fileline","附件条目","展示文件名、版本和关联操作，示例不下载真实附件。","delivery",(0,0,532,"岗位与编制优化方案.pdf","V0.9    /    咨询成果","查看样表","org","preview"))
    group="弹窗"
    component("confirm","二次确认","办结前确认，可以取消并回到原表单。","review",visual=[dict(extract("review","confirm"),visible=True)],variant="approve")
    for action,title in [('create','新增任务'),('edit','编辑任务'),('inspect','查看详情'),('remove','删除任务')]:
        m=extract("draft","modal")
        children=[dict(i) for i in m["children"]]
        for ch in children:
            if ch["id"]=="modal_title":ch["text"]=title
            if ch["id"]=="modal_text":ch.update(value='' if action=='create' else '编制核对',disabled=action in ('inspect','remove'))
            if ch["id"]=="modal_save":ch['text']={'inspect':'关闭','remove':'确认删除','create':'新增'}.get(action,'保存')
            if ch["id"]=="modal_tip":ch["text"]={"remove":"删除后将清空首行任务，请确认。","inspect":"当前任务只读。"}.get(action,'请填写任务名称。')
        component("dialog",title+"弹窗","由同一弹窗组件生成，字段状态和确认动作随模式变化。","draft",visual=[dict(m,children=children,visible=True)],variant=action+'_open')
    group="流程"
    component("steps","审批进度","区分已完成、当前和后续环节。","review",(0,0,2))
    component("flow","流程节点","每一步说明当前任务与检查目标。","upload",(0,0,[("选择文件","核对格式"),("校验批次","检查编码"),("查看结果","确认接收")],1,610))
    component("timeline","审批与操作记录","从最近一次操作开始，保留时间、角色和业务动作。","audit",(0,0,488,[("16:08    变更生效","系统同步    /    已更新合同额度"),("15:50    复核通过","集团核查岗    /    已核对补充协议"),("10:30    提交申请","采购部    /    调整采购数量")]))
    group="反馈与状态"
    for tone,title,desc,key in [("green","成功提示","模拟接收 12 条数据。","received"),("red","异常提示","2 条记录未通过，请核对组织编码。","invalid")]:
        component("result",title,"保留结果和下一步说明。",key,(0,0,540,title,desc,tone),variant=tone)
    component("note","上下文提示","用于解释口径、警示和信息补充。","feedback",(0,0,510,"当前数据为月末快照。"),(0,62,510,"请核对本次上报单位。","amber"))
    component("alertbox","校验提示区","靠近表单，空值或冲突时显示具体原因。","transfer",(0,0,504,"请先勾选核对确认。"))
    component("empty_state","空数据","保留当前查询语境并提供恢复路径。","none",(0,0,510,"暂无匹配记录","可调整筛选条件，或重置查询。","重置查询","risk"))
    component("loading","加载中","评审时手动切换到结果或取消，无后台请求。","checking",(0,0,530))
    group="业务组件"
    component("person_picker","人员选择器","通过姓名与唯一编号消除同名歧义。","transfer",(0,0,394,"person",["林悦 · HR-018","许明 · HR-022","周禾 · HR-038"]))
    component("job_picker","岗位选择器","限定目标岗位选项，联动提交回执。","transfer",(0,0,398,"position",["项目主管","项目经理","技术主管"]))
    component("tree","组织树","可收起、展开和选择节点联查，示例为固定两层。","roster",(0,0,276))
    component("pair","键值字段","适合只读单据与档案摘要。","detail",(0,0,222,"责任单位","华东工程公司"),(244,0,220,"年度预算","4,800 万元"))
    component("avatar","员工摘要","使用脱敏编号与部门信息。","transfer",(0,0,512,"HR-018","项目专员","工程管理部    /    在岗"))
    component("matrix","人才九宫格","横向为绩效，纵向为潜力，关联右上角关键储备名单。","grid",(0,0,162,[("待观察",0),("加速成长",2),("关键储备",3),("辅导改善",1),("稳定贡献",3),("专业骨干",1),("重点跟进",0),("岗位适配",1),("技术专长",1)],"talent"))
    component("lineage","指标来源链","指出来源、匹配口径与判断规则。","rule",(0,0,618,[("薪酬系统","发放金额"),("预算系统","按组织匹配"),("预警规则","比较两项数值")]))
    component("compare","变更前后对照","旧值在左、新值在右，正式提交前供核对。","moved",(0,0,520,"岗位","项目专员","项目主管"))
    component("permit","角色权限行","按对象区分查看、办理和导出。","roles",(0,0,"个人薪资","access",[True,False,False,False]))
    from library.dashboards import PAID, SERIES, MONTHS, PHASES, POTENTIAL, UNITS
    group="看板导航与指标"
    component("board_tabs","看板切换栏","在七种视图之间跳转，选中态与普通态共用主题。","cockpit",(0,0,"cockpit"))
    component("period_switch","快照月份切换","比较已提供数据的月份。两个状态各自绑定完整快照。","cockpit",(0,0,False))
    component("kpi_card","趋势指标卡","标明单位、环比差和最近六期趋势。小折线单独缩放，不能比较斜率。","cockpit",(0,0,320,"累计发放（万元）","10,980","较上月增加 1,440 万元",PAID[1:]),(336,0,320,"当月预警（条）","2","工资 1 条    /    合同 1 条",[1,3,1,0,1,2],"orange"))
    component("legend_key","图例标记","图例同时提供文字。一个页面中同一数据系列用相同的颜色。","monitor",(0,0,"年度预算","mark"),(124,0,"累计发放","brand"),(248,0,"超预算","orange"))
    component("alert_row","预警下钻行","用业务对象和金额定位问题，打开对应单据。","monitor",(0,0,528,"华东工程公司","工资累计超预算 120 万元","超预算","red","detail","salary"))
    group="看板图表"
    component("trend_line","迷你趋势线","适合指标卡，按当前序列的最小值和最大值缩放。原生计划按图像输出。","cockpit",(0,0,224,64,PAID[1:]),(268,0,224,64,[2,3,1,4,2,1],"green"))
    component("time_series","月度折线图","六期累计发放，单位万元。保留真实点值，折线不做平滑。","cockpit",(0,4,610,SERIES,PAID[1:]))
    component("grouped_bars","双系列对比柱图","同一标尺从零开始。示例中浅蓝为预算、深蓝为累计发放，单位万元。","monitor",(0,0,610,UNITS))
    component("dot_ring","占比环图","已执行金额占比，48 个标记取近似，精确值读中心数字。","cockpit",(0,0,"91.5%","已执行",[(10980,"brand"),(1020,"barLight")]),(240,0,"50%","已验收",[(2,"green"),(2,"barLight")]))
    component("composition","构成堆叠条","例为技术中心 12 位参评对象，右侧同时给出人数和占比。","staffing",(0,0,520,POTENTIAL))
    component("ranking","执行率排行","按执行率降序，超出 100% 时保留真实比例。","cockpit",(0,0,580,[(k,b/a*100) for k,a,b in UNITS]))
    component("heat_matrix","风险热力矩阵","蓝色低于 90%，橙色 90% 至 100%，红色超过 100%。演示阈值可按客户口径更改。","monitor",(0,0,600,["9 月","10 月","11 月"],[("华东工程公司",[77,90,102.5]),("北方装备公司",[70,77.8,90]),("西南技术公司",[61,66.7,80])]))
    component("target_row","目标对照条","标准分与目标分使用同一刻度，黑色竖线为目标。","results",(0,0,590,"项目交付及时率",95,100,110),(0,54,590,"安全检查完成率",100,100,110))
    group="项目看板与大屏"
    component("gantt_chart","阶段甘特图","按自然日绘制，区间包含首尾两天。右侧为计划完成日。","schedule",(0,0,610,MONTHS,PHASES))
    component("lane_heading","看板泳道标题","列标题与任务数量同时展示。","kanban",(0,0,420,"待核查",2,"orange"),(0,56,420,"已验收",2,"green"))
    component("task_tile","任务卡片","显示任务编号、责任角色和期限或异常金额，提供业务入口。","kanban",(0,0,432,"ZX-2026-031    /    03","岗位与编制优化方案","咨询项目组    /    咨询顾问","计划 12 月 10 日","方案设计","brand","delivery","evaluate"))
    component("wall_panel","大屏展示面板","深色会议模式，统一标题、范围和单位位置。","wall",(0,0,540,136,"各单位预算对比","万元"))
    component("wall_metric","大屏数字指标","会议远读场景使用高对比度数字，辅以单位和摘要。需配深色底。","wall",(0,0,300,"预算执行率","91.50%","可用额度 1,020 万元"),(300,0,300,"本月新增预警（条）","2","工资 1 条    /    合同 1 条","#FFBD65"))
    out[-1]["items"].insert(0,dict(kind="box",id="wall_bg",x=0,y=0,w=600,h=116,fill="#081C34"))
    out[-1]["call"]='p.rect(0, 0, 600, 116, "#081C34")\n'+out[-1]["call"]
    return out
