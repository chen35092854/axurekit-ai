from .modules import app,change,goto,guard,show

def roster(second=False):
    p=app("roster2" if second else "roster","人员名册"+(" · 第 2 页" if second else ""),"人员名册","人事专员","示范集团    /    操作样例","org")
    p.panel(56,182,324,662,"组织导航")
    p.tree(80,258,276)
    p.note(80,640,276,"选择组织可联查对应业务。","muted")
    p.btn(80,752,276,"发起岗位异动","transfer","new")
    p.panel(400,182,984,662,"在岗人员","演示范围    /    6 人")
    p.filterbar(424,254,936,"filter","部门",["全部部门","工程管理部","技术中心"],{"cases":[{"when":"=@filter == '技术中心'","do":goto("roster2")},{"when":"=@filter == '工程管理部'","do":goto("roster")},{"else":True,"do":goto("roster")}]},"roster")
    dep="技术中心" if second else "工程管理部"
    people=[["T-021","技术经理","T-034","研发主管","T-057","工程师"],["HR-018","项目专员","HR-022","造价专员","HR-038","项目经理"]][not second]
    p.label(424,350,700,30,dep+"    /    3 人","ink",16,600,id="dept")
    rows=[[people[i],dep,people[i+1],("tag","在岗","green"),("go","查看",change({"$staff":people[i],"$post":people[i+1],"$dept":dep},"profile"),"view"+str(i//2))] for i in (0,2,4)]
    p.table(424,410,[168,232,200,176,160],["员工编号","所在部门","岗位","状态","档案"],rows,70)
    p.pager(424,746,["roster","roster2"],int(second),6)
    p.btn(1216,742,144,"查看人才矩阵","grid","grid","base")
    return p
def profile():
    p=app("profile","人员档案摘要","人员名册    /    档案","人事专员","业务字段已脱敏","org")
    p.panel(56,182,1328,662,"在岗信息","展示范围    /    组织与岗位")
    p.breadcrumb(80,246,[("应用中心","center"),("人员名册","roster"),("人员档案",None)])
    for i,(key,title) in enumerate([("staff","员工编号"),("dept","所在部门"),("post","现任岗位")]):
        p.pair(80+i*418,340,390,title,"=var."+key,key)
    p.rule(80,440,1280)
    p.group_title(80,488,1280,"可查阅资料")
    p.note(80,558,1280,"仅显示授权的岗位与组织信息。查看个人薪资明细将进入权限提示。","muted")
    p.btn(80,664,168,"个人薪资明细","restricted","privacy","base")
    p.actionbar(80,746,1280,"发起岗位异动","apply","transfer","返回",guard("=var.dept == '技术中心'",goto("roster2"),goto("roster")))
    return p
def transfer():
    p=app("transfer","岗位异动申请","岗位异动","人事专员","华东工程公司    /    部门内调岗","org")
    p.panel(56,182,866,662,"申请内容","样例可选择 3 位经办人员")
    p.avatar(80,254,812,"HR-018","项目专员","异动对象    /    工程管理部",dynamic=True)
    p.person_picker(80,364,394,"person",["林悦 · HR-018","许明 · HR-022","周禾 · HR-038"])
    p.job_picker(498,364,400,"position",["项目主管","项目经理","技术主管"])
    p.day(498,466,400,"effective","生效日期",["2027-01-01","2027-02-01","2027-03-01"])
    p.radio(80,540,160,"normal","mode","常规调岗",True)
    p.radio(246,540,168,"rotate","mode","轮岗培养")
    p.check(80,598,376,"agree","已核对异动对象与生效日期")
    p.alertbox(80,662,818,"提交前请确认信息。")
    p.actionbar(80,746,818,"提交申请","submit",{"cases":[{"when":"=@agree == false","do":change({"@error":"请先勾选核对确认。"})}]+[{"when":"=@rotate == true","do":change({"$direction":"轮岗培养","$assignee":"=@person","$newjob":"=@position","$startday":"=@effective"},"moved")},{"else":True,"do":change({"$direction":"常规调岗","$assignee":"=@person","$newjob":"=@position","$startday":"=@effective"},"moved")}]},"取消","roster")
    p.panel(942,182,442,662,"办理说明")
    p.timeline(966,262,394,[("确认岗位","核对当前岗位与目标岗位"),("发起调岗","明确经办人员和生效日期"),("提交人事复核","进入下一审批节点")],110)
    p.readout(966,634,394,"申请单位","华东工程公司")
    return p
def moved():
    p=app("moved","岗位异动回执","岗位异动","人事专员","YD-2026-036    /    演示回执","org")
    p.panel(56,182,1328,662,"核对变更项","演示回执")
    p.result(80,256,1280,"已提交人事复核","='异动对象    /    ' + var.staff + '    ·    复核前保留原岗位。'")
    for i,(k,label,old) in enumerate([("newjob","岗位","=var.post"),("startday","生效日期","—"),("direction","办理类型","—"),("assignee","经办人员","—")]):
        p.compare(80,402+i*74,1280,label,old,"=var."+k)
    p.actionbar(80,746,1280,"返回名册","back","roster","再次填写","transfer")
    return p
def grid():
    p=app("grid","人才九宫格","人才盘点","人才发展岗","技术中心    /    12 位参评对象","talent")
    p.panel(56,182,848,662,"绩效与潜力分布","点击右上角查看候选人")
    for i,lab in enumerate(["高","中","低"]):
        p.label(80,362+i*100,72,28,lab+"潜力","muted",13)
        p.label(156+i*240,654,232,30,lab+"绩效","muted",13,400,"center")
    p.matrix(156,330,232,[("待观察",0),("加速成长",2),("关键储备",3),("辅导改善",1),("稳定贡献",3),("专业骨干",1),("重点跟进",0),("岗位适配",1),("技术专长",1)],"talent")
    p.note(80,758,800,"横轴为绩效，纵轴为潜力。区间和标签均为示例。","muted")
    p.panel(924,182,460,662,"储备结构")
    p.metric(948,270,400,"关键岗位储备","3 人","占本次参评人员的 25%")
    p.distribution(948,442,412,[("高潜力",5,"brand"),("中潜力",5,"green"),("低潜力",2,"orange")])
    p.btn(948,752,182,"人员名册","roster","back","base")
    return p

def decision(project=False):
    p=app("delivery" if project else "appeal","阶段成果验收" if project else "绩效复议申请","咨询项目" if project else "组织绩效","项目经理" if project else "绩效管理岗","ZX-2026-031" if project else "2026 年度    /    11 月试算","project" if project else "score")
    p.panel(56,182,1328,662,"评审资料" if project else "复议内容","请选择业务事项并填写说明")
    p.tabs(80,252,[("base","项目台账" if project else "计分表","project" if project else "score"),("edit","阶段验收" if project else "复议申请",p.key)],"edit")
    if project:p.fileline(80,324,1280,"岗位与编制优化方案.pdf","V0.9    /    评审样本","查看编制样表","org","preview")
    else:p.note(80,334,1280,"当前得分 92.50 分。提交申请只登记复议事项，不直接变更原分数。")
    p.label(80,430,600,28,"验收结论" if project else "复议指标","ink",14,600)
    p.select(80,464,540,"subject",["通过","补充修订"] if project else ["项目交付及时率","客户满意度","安全检查完成率","人才培养达成率"])
    p.formrow(80,538,1280,"note","评审意见" if project else "复议原因","请填写简短说明")
    p.alertbox(80,658,1280,"填写说明后即可提交。")
    p.actionbar(80,746,1280,"提交评审" if project else "提交复议","submit",guard("=@note == ''",change({"@error":"请填写说明。"}),change({"$approval":"=@note","$subject":"=@subject","$stage":"项目验收" if project else "绩效复议"},"receipt")),"取消","project" if project else "score")
    return p
def receipt():
    p=app("receipt","业务提交回执","业务办理","业务经办岗","本次会话    /    演示数据")
    p.panel(56,182,1328,662,"提交信息")
    p.result(80,258,1280,"提交成功","已记录本次办理内容。返回台账查看原始业务数据。")
    p.pair(80,428,510,"业务类型","=var.stage","stage")
    p.pair(652,428,640,"处理事项","=var.subject","subject")
    p.pair(80,566,1280,"说明","=var.approval","opinion")
    p.actionbar(80,746,1280,"返回业务台账","back",guard("=var.stage == '项目验收'",goto("project"),goto("score")),"应用中心","center")
    return p
