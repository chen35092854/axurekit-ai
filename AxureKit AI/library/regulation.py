from .components import Page,change,goto,guard
UNITS = [("华东工程公司",4800,4920),("北方装备公司",3600,3240),("西南技术公司",2400,1920),("华南服务公司",1200,900)]
ROLE="集团监管岗"
WHEN="2026 年 11 月    /    数据截至 11 月 30 日"
DOC="预警单    YJ-2026-1128"
def dashboard():
    p=Page("home","工资总额穿透监管","home",ROLE,"穿透式监管    /    薪酬管理",WHEN)
    p.panel(56,182,1328,144)
    total=sum(a for _,a,b in UNITS)
    paid=sum(b for _,a,b in UNITS)
    for i,args in enumerate([("年度预算（万元）",f"{total:,}","集团合并口径 · 4 家单位"),("累计发放（万元）",f"{paid:,}","含基本工资与绩效工资"),("预算执行率",f"{paid/total:.2%}","累计发放 / 年度预算"),("超预算单位","1 家","超出年度预算 120 万元","red")]):
        if i:p.rect(56+i*332,210,1,88,"line")
        p.metric(84+i*332,201,278,*args)
    p.panel(56,346,820,300,"所属单位预算执行率","按执行率降序    /    单位 %")
    for i,(unit,budget,actual) in enumerate(UNITS):
        y=418+48*i
        p.label(82,y,154,26,unit)
        p.bar(234,y+6,506,actual/budget/1.1,"orange" if i==0 else "bar",14)
        p.label(758,y,90,26,f"{actual/budget:.2%}","red" if not i else "ink",15,600,"right")
    p.rect(694,401,2,200,"muted")
    p.label(606,602,178,24,"年度预算线  100%","muted",13,400,"center")
    p.panel(896,346,488,300,"重点预警", "YJ-2026-1128")
    p.tag(920,414,"超预算","red")
    p.label(1018,412,326,32,"华东工程公司","ink",18,700)
    p.label(920,462,440,28,"累计发放 4,920 万元，已超出年度预算 2.50%。")
    p.label(920,498,440,26,"核查重点    /    11 月绩效补发批次","muted")
    p.btn(920,568,160,"查看预警详情","detail","open")
    p.btn(1096,568,136,"全部单位","ledger","all","base")
    p.panel(56,666,1328,178,"数据来源与口径","批次    PAY-202611-30")
    p.table(80,728,[236,316,236,268,224],["指标","来源系统","统计范围","更新频率","数据状态"],[["工资总额","薪酬系统、预算系统","集团及所属单位","每月末",("tag","已归集","green")]],52)
    return p

def ledger(empty=False):
    p=Page("empty" if empty else "ledger","预算台账 · 无结果" if empty else "所属单位预算台账","ledger",ROLE,"穿透式监管    /    预算监测",WHEN)
    p.panel(56,182,1328,116)
    p.label(80,216,116,44,"预警单号","ink",15,600)
    p.field(190,216,376,"query","输入完整单号，如 YJ-2026-1128")
    p.btn(582,218,106,"查询",{"cases":[{"when":"=@query == 'YJ-2026-1128'","do":goto("detail")},{"when":"=@query == ''","do":goto("ledger")},{"else":True,"do":goto("empty")}]},"find")
    p.btn(704,218,100,"重置","ledger","reset","base")
    p.label(840,220,510,36,"精确查询可直接打开单据，留空查看所有单位。","muted",13,400,"right")
    p.panel(56,318,1328,526,"单位明细","金额单位    /    万元")
    heads=["单位名称","年度预算","累计发放","可用余额","执行率","预算状态","预警单号","操作"]
    rows=[]
    for i,(name,b,a) in enumerate(UNITS):
        rows.append([name,f"{b:,}",f"{a:,}",f"{b-a:,}",f"{a/b:.2%}",("tag","超预算","red") if a>b else ("tag","预算内","green"),"YJ-2026-1128" if i==0 else "—",("go","核查","detail","open") if i==0 else "—"])
    p.table(80,390,[221,142,142,142,138,160,211,124],heads,[] if empty else rows,66,(1,2,3,4))
    if empty:
        p.empty_state(280,496,880,"未找到匹配的预警单","请核对单号，或清除条件后重新查询。","返回全部单位","ledger")
    else:
        p.label(82,716,520,32,"共 4 家单位    ·    1 家超预算","muted",14)
    p.note(80,772,1280,"可用余额 = 年度预算 − 累计发放。负数表示已超预算，预警只提示需要核查的事项。","muted")
    return p
def process_page(key,title,stage,role):
    p=Page(key,title,"ledger",role,"穿透式监管    /    预算监测    /    华东工程公司",DOC)
    p.panel(56,182,1328,72)
    p.steps(186,204,stage)
    return p
def detail():
    p=process_page("detail","工资总额超预算核查",0,ROLE)
    p.panel(56,274,858,570,"预警依据","2026 年 11 月")
    p.note(80,340,810,"累计发放 4,920 万元，超出年度预算 120 万元。规则 GZ-01 已触发。","amber")
    for i,(k,v) in enumerate([("责任单位","华东工程公司"),("年度预算","4,800 万元"),("执行率","102.50%")]):p.pair(80+270*i,410,250,k,v)
    p.rule(80,490,810)
    p.label(80,512,790,32,"发放明细","ink",18,700)
    p.table(80,558,[210,240,184,176],["数据批次","发放项目","金额（万元）","来源"],[
        ["PAY-01~10","1—10 月累计","4,380","薪酬系统"],["PAY-11-A","11 月常规工资","420","薪酬系统"],["PAY-11-B","11 月绩效补发","120","薪酬系统"]],56,(2,))
    p.panel(934,274,450,570,"核查任务")
    p.tag(958,340,"=var.status","amber",116,"status")
    p.pair(958,400,390,"规则口径（演示）","累计发放额 > 年度预算")
    p.pair(958,488,390,"责任部门","华东工程公司人力资源部")
    p.pair(958,576,390,"反馈截止日","2026-12-05")
    p.rule(958,668,402)
    p.btn(958,698,402,"进入办理页",{"cases":[{"when":"=var.status == '已办结'","do":goto("closed")},{"when":"=var.status == '待复核'","do":goto("review")},{"else":True,"do":goto("feedback")}]},"process")
    p.btn(958,758,192,"返回台账","ledger","back","base")
    p.btn(1166,758,194,"个人明细","restricted","private","base")
    return p
def feedback():
    p=process_page("feedback","填报整改反馈",1,"所属单位经办岗")
    p.panel(56,274,908,570,"反馈内容","华东工程公司    /    人力资源部")
    p.note(80,338,860,"='上次复核意见    /    ' + var.reason","amber")
    for y,id,label,placeholder in [(412,"cause","异常原因","请说明本期超预算原因"),(520,"action","整改措施","请填写措施、责任人和完成时限")]:
        p.label(80,y,820,26,"*  "+label,"ink",15,600)
        p.field(80,y+36,860,id,placeholder)
    p.label(80,628,856,32,"两项均为必填，提交后由集团复核。","muted",14,id="error")
    p.rule(80,692,860)
    condition="=@cause == '' || @action == ''"
    submit=change({"$cause":"=@cause","$action":"=@action","$status":"待复核"},"review")
    p.btn(80,746,156,"提交复核",guard(condition,change({"@error":"请填写异常原因和整改措施。"}),submit),"submit")
    p.btn(252,746,116,"取消","detail","cancel","base")
    p.panel(984,274,400,570,"关联单据")
    for i,(k,v) in enumerate([("责任单位","华东工程公司"),("预警类型","工资总额超预算"),("超出金额","120 万元"),("触发批次","PAY-11-B"),("办理期限","2026-12-05")]):p.pair(1008,352+i*94,352,k,v)
    return p
def review():
    p=process_page("review","集团复核",2,ROLE)
    p.panel(56,274,1328,570,"核对整改反馈","华东工程公司    /    超预算 120 万元")
    p.tag(80,342,"待复核","amber")
    for i,(key,var) in enumerate([("异常原因","cause"),("整改措施","action")]):
        p.label(80,400+i*60,134,34,key,"muted")
        p.label(224,400+i*60,1108,34,"=var."+var,"ink",16,600,id=var+"_view")
    p.rule(80,522,1280)
    p.label(80,552,400,28,"复核意见","ink",16,600)
    p.field(80,596,1280,"opinion","退回时请说明需要补充的内容")
    p.label(80,662,1236,30,"复核通过仅确认本次整改反馈，历史发放数据保持不变。","muted",14,id="error")
    p.btn(80,746,164,"复核通过",[{"type":"show","target":"confirm"},{"set":{"@error":"请确认是否办结。"}}],"approve")
    p.btn(260,746,144,"退回补充",guard("=@opinion == ''",change({"@error":"退回时必须填写复核意见。"}),change({"$reason":"=@opinion","$status":"待补充"},"feedback")),"reject","danger")
    p.confirm("确认办结本次整改？","办结后将保留本期预警快照和复核意见。",change({"$status":"已办结","$final":"=@opinion"},"closed"))
    return p
INITIAL={"status":"待反馈","cause":"尚未提交","action":"尚未提交","reason":"暂无","final":""}
def closed():
    p=process_page("closed","整改办结记录",3,ROLE)
    p.panel(56,274,1328,570,"办结回执","责任单位    /    华东工程公司")
    p.note(80,344,1280,"本次整改流程已结束。监管报表保留 11 月末的历史快照。","green")
    for i,(label,v) in enumerate([("办理结果","status"),("异常原因","cause"),("整改措施","action"),("复核意见","final")]):
        p.label(80,420+i*66,160,34,label,"muted")
        p.label(250,420+i*66,1090,34,"已办结" if v=="status" else "=var."+v,"ink",16,600,id=v+"_view")
    p.rule(80,700,1280)
    p.btn(80,748,146,"返回总览","home","back")
    p.btn(242,748,150,"重新演示",change({"$"+k:v for k,v in INITIAL.items()},"home"),"restart","base")
    return p


