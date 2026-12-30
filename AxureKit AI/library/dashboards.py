"""Fixed, fictional reporting snapshots. Drill-through links are separate from workflow state."""
from .components import Page
from .regulation import UNITS

PAID = [4620, 5580, 6450, 7284, 8352, 9540, 10980] # May to November, cumulative
OCT = [4320, 2800, 1600, 820]
DEPTS = [("工程管理部",152,150),("技术中心",108,110),("综合管理部",36,30),("人力资源部",24,22)]
SCORES = [("项目交付及时率",95,40),("客户满意度",90,30),("安全检查完成率",100,20),("人才培养达成率",75,10)]
MONTHS = [("10 月",31),("11 月",30),("12 月",31)]
PHASES = [("项目启动",1,12,"10-12","green"),("现状诊断",13,37,"11-06","green"),
          ("方案设计",38,71,"12-10","brand"),("实施辅导",72,89,"12-28","mark")]
POTENTIAL = [("高潜力",5,"brand"),("中潜力",5,"green"),("低潜力",2,"orange")]
SERIES = [f"{m} 月" for m in range(6,12)]
def board(key,name,scope,role="集团监管岗"):
    p=Page(key,name,"cockpit",role,"驾驶舱    /    "+scope,"")
    p.board_tabs(676,124,"cockpit" if key=="october" else key)
    return p

def overview(october=False):
    units=[(k,a,b) for (k,a,_),b in zip(UNITS,OCT)] if october else UNITS
    paid=sum(b for k,a,b in units)
    budget=sum(a for k,a,b in units)
    series=PAID[:-1] if october else PAID[1:]
    assert series[-1]==paid
    p=board("october" if october else "cockpit","集团经营驾驶舱 · 10 月" if october else "集团经营驾驶舱","集团合并    /    2026 年"+(" 10 月末" if october else " 11 月末")+"    /    月末快照")
    p.period_switch(392,124,october)
    rates=[round(100*v/budget,2) for v in series]
    counts=[2,1,3,1,0,1,2]
    alerts=counts[:-1] if october else counts[1:]
    over=sum(b>a for k,a,b in units)
    for i,row in enumerate([
        ("工资累计发放（万元）",f"{paid:,}",f"较上月增加  {paid-series[-2]:,} 万元",series,"brand","paid"),
        ("预算执行率",f"{paid/budget:.2%}",f"年度预算  {budget:,} 万元",rates,"brand","rate"),
        ("可用额度（万元）",f"{budget-paid:,}","按集团合并口径计算",[budget-v for v in series],"green","balance"),
        ("当月预警（条）",str(alerts[-1]),f"工资超预算  {over} 家    /    合同超付  1 笔",alerts,"orange","alerts")]):
        p.kpi_card(56+336*i,182,320,*row)
    p.panel(56,322,788,272,"工资发放趋势","近六个月累计    /    万元")
    p.time_series(86,396,728,[f"{i} 月" for i in range(5,11)] if october else SERIES,series)
    p.panel(860,322,524,272,"年度预算使用情况","集团合并    /    万元")
    p.dot_ring(894,394,f"{paid/budget:.1%}","已执行",[(paid,"brand"),(budget-paid,"mark")])
    for i,(name,val,tone) in enumerate([("已发放",paid,"brand"),("可用额度",budget-paid,"mark")]):
        p.legend_key(1102,402+i*78,name,tone)
        p.label(1120,428+i*78,200,38,f"{val:,}","ink",24,700)
    p.panel(56,610,788,234,"所属单位执行率","按累计发放占年度预算比例排序")
    p.ranking(80,673,740,[(k,b/a*100) for k,a,b in units])
    p.panel(860,610,524,234,"管理关注事项","历史摘要" if october else "按业务对象查看")
    if october:
        p.note(884,680,476,"10 月无工资超预算单位，合同超付预警 1 笔。","amber")
        p.btn(884,758,200,"查看 11 月最新快照","cockpit","latest")
    else:
        p.alert_row(884,674,476,"华东工程公司","工资累计超预算 120 万元","超预算","red","detail","salary")
        p.rule(884,746,476)
        p.alert_row(884,760,476,"北方装备公司","采购合同 HT-008 超付 36 万元","超付","amber","contract","purchase")
    return p

def monitor():
    p=board("monitor","DRP 监管风险看板","2026 年 11 月末    /    工资与采购合同")
    months=[[3120,2196,1392,576],[3696,2520,1464,672],OCT,[v for _,_,v in UNITS]]
    assert [sum(row) for row in months]==PAID[-4:]
    history=[(k,[100*row[i]/budget for row in months]) for i,(k,budget,_) in enumerate(UNITS)]
    p.panel(56,182,780,360,"工资执行率热力矩阵","当月末累计发放 ÷ 年度预算")
    p.heat_matrix(80,254,732,["8 月","9 月","10 月","11 月"],history)
    for i,(txt,tone) in enumerate([("低于 90%","brand"),("90% 至 100%","amber"),("超过 100%","red")]):
        p.legend_key(80+172*i,488,txt,tone,w=164)
    p.panel(852,182,532,360,"异常事项","本月新增    /    2 条")
    p.alert_row(876,264,484,"工资总额超预算","华东工程公司    /    YJ-2026-1128","102.5%","red","detail","salary")
    p.rule(876,346,484)
    p.alert_row(876,368,484,"采购合同超付","北方装备公司    /    HT-008","103.0%","red","contract","purchase")
    p.btn(876,466,164,"进入风险台账","risk","risks")
    p.btn(1052,466,144,"查看预警规则","rule","rules","base")
    p.panel(56,558,780,286,"年度预算与累计发放","万元")
    p.legend_key(80,616,"年度预算","mark")
    p.legend_key(198,616,"累计发放")
    p.grouped_bars(80,650,732,UNITS)
    p.panel(852,558,532,286,"合同付款核查","HT-008    /    万元")
    p.pair(876,634,150,"合同上限","1,200")
    p.pair(1036,634,150,"累计实付","1,236")
    p.pair(1196,634,150,"超付金额","36",color="red")
    p.note(876,750,484,"工资和合同分别统计，超额金额不合并。","amber")
    return p

def staffing():
    p=board("staffing","人力资源驾驶舱","华东工程公司    /    2026 年 11 月末","组织管理岗")
    p.panel(56,182,1328,140)
    for i,row in enumerate([("核定编制","320 人","4 个部门"),("实际在岗","312 人","编制使用率 97.50%"),("编制余额","8 人","公司口径"),("超编部门","1 个","技术中心超编 2 人","red")]):
        p.metric(84+332*i,200,290,*row)
    p.panel(56,338,788,300,"各部门编制对比","单位    /    人")
    p.legend_key(80,398,"核定编制","mark")
    p.legend_key(198,398,"实际在岗")
    p.grouped_bars(80,440,740,DEPTS)
    p.panel(860,338,524,300,"潜力分布","技术中心    /    12 位参评对象")
    p.composition(884,422,476,POTENTIAL)
    p.btn(884,574,134,"人才九宫格","grid","nine")
    p.btn(1030,574,154,"关键岗位候选人","talent","candidates","base")
    p.panel(56,654,1328,190,"组织编制核查","部门口径")
    p.note(80,718,1280,"技术中心在岗 110 人，核定 108 人。公司整体仍有 8 人编制余额，部门超编需单独核查。","amber")
    p.btn(80,784,140,"查看组织编制","org","org_detail")
    p.btn(232,784,140,"查看人员名册","roster","people","base")
    return p

def results():
    p=board("results","组织绩效看板","华东工程公司    /    2026 年度 11 月试算","绩效管理岗")
    total=sum(v*w for _,v,w in SCORES)/100
    p.panel(56,182,464,400,"综合得分","加权试算    /    满分 100")
    p.dot_ring(204,268,f"{total:.2f}","综合得分",[(total,"brand"),(100-total,"barLight")])
    p.note(80,498,416,"人才培养达成率距目标差 25 个百分点。","amber")
    p.panel(536,182,848,400,"分项得分与目标对照","标准分    /    目标分")
    for i,(k,v,w) in enumerate(SCORES):p.target_row(560,270+i*62,800,k,v,100,110)
    p.legend_key(560,530,"达到目标","brand")
    p.legend_key(676,530,"低于目标","orange")
    p.legend_key(792,530,"竖线为目标分","ink",w=160)
    p.panel(56,598,788,246,"指标权重","权重合计 100%")
    p.composition(80,668,740,[(k,w,t) for (k,v,w),t in zip(SCORES,["brand","mark","green","orange"])],percent_only=True)
    p.panel(860,598,524,246,"复核与复议","组织绩效")
    p.label(884,680,476,32,"综合得分 = 38.00 + 27.00 + 20.00 + 7.50","ink",16,600)
    p.btn(884,764,154,"查看计分明细","score","scores")
    p.btn(1050,764,138,"发起复议","appeal","dispute","base")
    return p

def schedule():
    p=board("schedule","咨询项目进度看板","ZX-2026-031    /    组织与人力资源管理提升项目    /    2026-11-30","项目经理")
    p.panel(56,182,868,354,"阶段计划甘特图","横轴按自然日    /    右侧为计划完成日")
    p.gantt_chart(80,256,820,MONTHS,PHASES)
    for i,(txt,tone) in enumerate([("已验收","green"),("待评审","brand"),("未开始","mark")]):p.legend_key(80+i*134,492,txt,tone)
    p.panel(940,182,444,354,"验收完成率","按里程碑等权计算")
    p.dot_ring(1078,264,"50%","2 / 4 项",[(2,"brand"),(2,"barLight")])
    p.btn(1072,464,180,"查里程碑台账","project","milestones")
    p.panel(56,552,1328,292,"待跟进成果","按计划日期排序")
    p.table(80,628,[190,336,162,216,180,196],["阶段","成果","负责人","计划日期","状态","操作"],[
        ["方案设计","岗位与编制优化方案","咨询顾问","2026-12-10",("tag","待评审","amber"),("go","进入评审","delivery","assess")],
        ["实施辅导","落地辅导记录","交付经理","2026-12-28",("tag","未开始","muted"),("go","查看计划","project","plan")]],68)
    return p

def kanban():
    p=board("kanban","跨业务任务看板","集团协同    /    2026-11-30    /    任务快照","协同管理岗")
    lanes=[
      ("待核查","orange",[
        ("YJ-2026-1128","工资总额超预算核查","华东工程公司    /    薪酬管理岗","超额 120 万元","工资监管","red","detail","verify"),
        ("HT-008","采购合同付款核查","北方装备公司    /    合同管理岗","超付 36 万元","合同监管","amber","contract","inspect")]),
      ("待评审","brand",[
        ("ZX-2026-031    /    03","岗位与编制优化方案","咨询项目组    /    咨询顾问","计划 12 月 10 日","方案设计","brand","delivery","evaluate")]),
      ("已验收","green",[
        ("ZX-2026-031    /    02","组织效能诊断报告","咨询项目组    /    咨询顾问","计划 11 月 06 日","现状诊断","green","project","diagnosis"),
        ("ZX-2026-031    /    01","项目工作计划","咨询项目组    /    项目经理","计划 10 月 12 日","项目启动","green","project","start")])]
    p.note(56,182,1328,"共 5 项任务，按处理阶段分列。点击卡片中的「查看任务」进入业务页。下方为月末快照，办理后不会自动移列。")
    for i,(key,tone,rows) in enumerate(lanes):
        xx=56+i*448
        p.lane_heading(xx,266,432,key,len(rows),tone)
        for j,row in enumerate(rows):p.task_tile(xx,318+j*188,432,*row)
    p.btn(56,786,150,"查看风险台账","risk","alerts_list")
    p.btn(218,786,150,"项目里程碑","project","timeline","base")
    return p

def wall():
    p=Page.__new__(Page)
    p.key,p.name="wall","集团监管会议大屏"
    p.items=[]
    p.lines=['page #wall [1440x900] name="集团监管会议大屏"','  box #root [1440x900] layout=stack fill="#081C34"']
    p.rect(0,0,1440,900,"#081C34")
    fg,blue,cyan,amber="#BDD2EB","#568BFF","#49DDD6","#FFBD65"
    p.label(48,32,390,36,"示范集团    /    2026 年 11 月末",fg,15,600)
    p.label(448,24,544,50,p.name,"white",28,700,"center")
    p.btn(1240,30,152,"返回集团总览","cockpit","exit_wall","main")
    p.rect(48,94,1344,2,"#244568")
    for i,args in enumerate([("年度工资预算（万元）","12,000","4 家所属单位"),("累计发放（万元）","10,980","较上月增加 1,440"),("预算执行率","91.50%","可用额度 1,020 万元",cyan),("本月新增预警（条）","2","工资 1 条    /    合同 1 条",amber)]):
        p.wall_metric(48+i*336,122,336,*args)
        if i:p.rect(48+i*336,134,1,92,"#244568")
    p.wall_panel(48,264,854,284,"工资发放趋势","累计    /    万元")
    p.time_series(80,344,790,SERIES,PAID[1:],cyan,fg,"#234568")
    p.wall_panel(920,264,472,284,"年度额度使用","万元")
    p.dot_ring(956,344,"91.5%","已执行",[(10980,cyan),(1020,fg)],"white",fg)
    for i,(key,v,t) in enumerate([("已发放","10,980",cyan),("可用额度","1,020",fg)]):
        p.legend_key(1170,346+i*80,key,t,fg)
        p.label(1188,370+i*80,154,38,v,"white",24,700)
    p.wall_panel(48,566,854,280,"各单位预算对比","万元")
    p.legend_key(80,620,"年度预算",blue,fg)
    p.legend_key(208,620,"累计发放",cyan,fg)
    p.grouped_bars(80,650,790,UNITS,(blue,cyan),fg,"#244568")
    p.wall_panel(920,566,472,280,"重点关注","11 月新增")
    for i,(k,desc,val) in enumerate([("工资总额超预算","华东工程公司","120 万元"),("采购合同超付","北方装备公司","36 万元")]):
        p.label(950,638+i*90,250,32,k,"white",18,600)
        p.label(950,672+i*90,250,24,desc,fg)
        p.label(1200,644+i*90,158,40,val,amber,22,700,"right")
    p.label(48,858,1344,28,"会议展示    /    固定月末快照    /    全部数据均为虚构",fg,13,400,"center")
    return p

def board_pages():
    return [overview(),overview(True),monitor(),staffing(),results(),schedule(),kanban(),wall()]
