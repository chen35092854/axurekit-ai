from .components import Page,change,goto,guard
from .controls import show

EXTRA={"assignee":"林悦 · HR-018","newjob":"项目主管","startday":"2027-01-01","approval":"暂无反馈","direction":"常规调岗","task":"尚未新增","revision":"编制核对","statusA":"未提交","statusB":"未提交","access":"待确认"}
def app(key,title,trail,role="业务经办岗",meta="示范集团    /    2026 年度",tab="center"):
    return Page(key,title,tab,role,"应用中心    /    "+trail,meta)
def hub():
    p=app("center","应用中心","全部应用","集团业务岗","按业务选择入口    /    12 项应用")
    entries=[
        ("风险预警","跨域风险台账、筛选、排序与批量分派","risk"),
        ("监管规则","预警指标口径、数据来源与试算","rule"),
        ("采购合同","合同额度、付款进度与变更记录","contract"),
        ("数据采集","选择文件、校验批次与失败重试","upload"),
        ("人员名册","组织树、人员列表、翻页与档案","roster"),
        ("岗位异动","人员选择、岗位变更与生效日期","transfer"),
        ("人才盘点","绩效潜力矩阵与岗位继任","grid"),
        ("绩效复议","查看计分构成并提交复议申请","appeal"),
        ("项目验收","查阅阶段成果、评审与意见回执","delivery"),
        ("任务草稿","新增、编辑、详情与删除确认弹窗","draft"),
        ("角色授权","数据范围、操作权限与冲突检查","roles"),
        ("操作记录","按事项追踪关键节点与变更内容","audit")]
    for i,(name,text,dest) in enumerate(entries):
        p.entry(56+i%3*448,182+i//3*150,432,str(i+1).zfill(2),name,text,dest)
    p.note(56,792,1328,"本页切换各演示业务角色。工资总额监管流程请从顶部「监管总览」进入。")
    return p

def risk(desc=True,filtered=False):
    k="single" if filtered else "risk" if desc else "ascending"
    p=app(k,"预警台账"+(" · 合同筛选" if filtered else "" if desc else " · 金额升序"),"风险预警","集团监管岗","月末快照    /    金额单位    万元")
    p.panel(56,182,1328,248)
    p.label(80,288,306,32,"合同类  /  1 条" if filtered else "全部领域  /  2 条","ink",18,700)
    p.label(80,334,292,28,"2026 年 11 月末快照","muted",14)
    p.label(80,374,300,24,"展开条件可按业务领域和日期筛选。","muted",13)
    p.searchbox(80,212,686,"code","输入预警编号，如 HT-008",{"cases":[
        {"when":"=@code == 'HT-008'","do":goto("contract")},{"when":"=@code == 'YJ-2026-1128'","do":goto("detail")},
        {"when":"=@code == ''","do":goto("risk")},{"else":True,"do":goto("none")}]}, "risk")
    p.btn(1220,214,136,"规则说明","rule","explain","base")
    p.panel(56,448,1328,396,"风险事项","合同类    /    1 条" if filtered else "薪酬与采购    /    2 条")
    p.sortby(80,508,170,"按金额"+("升序" if desc else "降序"),"ascending" if desc else "risk")
    p.batch(266,508,140,"分派所选",guard("=@pick1 == false" if filtered else "=@pick1 == false && @pick2 == false",change({"@error":"请先勾选风险事项。"}),change({"@error":"所选事项已分派至集团核查岗。"})))
    p.label(448,510,900,32,"勾选事项后分派至集团核查岗。","muted",14,id="error")
    rows=[["","YJ-2026-1128","华东工程公司","工资总额","120",("tag","超预算","red"),("go","核查","detail","salary_case")],
          ["","HT-008","北方装备公司","采购合同","36",("tag","超额度","red"),("go","核查","contract","purchase_case")]]
    if filtered:rows=rows[1:]
    elif not desc:rows.reverse()
    p.table(80,560,[102,222,206,202,160,188,200],["选择","预警编号","责任单位","业务领域","超出金额","触发原因","操作"],rows,70,(4,))
    for i in range(len(rows)):p.check(92,622+70*i,82,"pick"+str(i+1),"选取")
    p.note(80,772,1280,"同一批次按事项编号去重。列表展示历史预警，分派仅演示当次选择。","muted")
    def filters():
        p.label(12,12,188,28,"业务领域")
        p.select(12,48,208,"domain",["全部领域","采购合同","工资总额"])
        p.label(244,12,300,28,"预警区间")
        p.period(244,48,510,"period",["2026-11-01","2026-11-20"],["2026-11-30","2026-11-10"])
        p.btn(780,50,136,"应用筛选",{"cases":[
            {"when":"=@period_from == '2026-11-20' && @period_to == '2026-11-10'","do":change({"@range_error":"起始日期不可晚于截止日期。"})},
            {"when":"=@period_to == '2026-11-10'","do":goto("none")},
            {"when":"=@domain == '采购合同'","do":goto("single")},{"when":"=@domain == '工资总额'","do":goto("detail")},{"else":True,"do":goto("risk")}]},"apply")
        p.label(176,110,728,30,"演示批次日期为 11 月 30 日，薪酬命中后直接进入核查。","muted",13,id="range_error")
    p.advanced(782,214,144,filters)
    return p
def no_results():
    p=app("none","风险预警 · 无匹配","风险预警")
    p.panel(56,182,1328,662,"查询结果","0 条")
    p.note(80,260,1280,"演示数据只包含 2026 年 11 月末的两个事项。","muted")
    p.empty_state(280,418,880,"暂无匹配的风险事项","请检查日期范围，或使用 HT-008 和 YJ-2026-1128 查询。","重置查询","risk")
    return p
def rule():
    p=app("rule","预警规则与数据来源","监管规则","规则管理员","GZ-01    /    演示规则 V1.2")
    p.panel(56,182,1328,312,"工资总额超预算","示例口径，须按客户制度确认")
    p.lineage(80,252,1280,[("薪酬系统","PAY-202611-30    /    口径归集"),("预算系统","BUD-2026    /    按组织匹配"),("监管台账","累计发放超过年度工资预算时提示")])
    p.note(80,388,1280,"仅在同币种、同期间、同组织范围内比较。预警用于发起核查，不能直接判断违规。")
    p.panel(56,514,1328,330,"规则试算","基准预算 4,800 万元")
    p.label(80,592,264,28,"模拟发放额（万元）")
    p.select(80,632,282,"amount",["4,920","4,800","4,680"])
    p.btn(380,634,120,"试算",guard("=@amount == '4,920'",change({"@error":"触发预警，超出 120 万元。"}),change({"@error":"未超过预算，不触发预警。"})),"simulate")
    p.alertbox(528,631,832,"选择数据后点击试算。")
    p.actionbar(80,746,1280,"查看工资台账","open","ledger","返回","risk")
    return p
def contract():
    p=app("contract","采购合同付款核查","采购合同","合同核查岗","HT-008    /    北方装备公司")
    p.panel(56,182,1328,156)
    for i,(n,v,d) in enumerate([("变更后合同额","1,200","万元"),("累计付款","1,236","万元"),("超额付款","36","万元"),("付款进度","103.00%","按变更后额度")]):
        p.metric(84+i*324,206,310,n,v,d,"red" if i==2 else "ink")
    p.panel(56,358,834,486,"付款凭证","本期累计    /    万元")
    p.table(80,434,[170,242,166,208],["付款日期","单据编号","金额","付款用途"],[["2026-08-15","FK-001","360","预付款"],["2026-10-16","FK-002","480","到货款"],["2026-11-30","FK-003","396","验收款"]],48,(2,))
    p.trend(80,640,786,110,[("08 月",360),("10 月",480),("11 月",396)])
    p.btn(80,764,164,"查看操作记录","audit","audit")
    p.btn(260,764,140,"返回预警","risk","back","base")
    p.panel(910,358,474,486,"合同事项时间线")
    p.timeline(934,442,422,[("11 月 30 日    触发预警","累计付款超过调整后合同额"),("10 月 09 日    补充协议","合同额度由 1,100 调至 1,200 万元"),("08 月 15 日    首笔付款","财务支付 360 万元"),("08 月 02 日    合同生效","采购设备 · HT-008")],92)
    return p
def ingest(step):
    keys=["upload","checking","invalid","received"]
    names=["导入编制数据","批次校验中","导入异常明细","导入结果回执"]
    p=app(keys[step],names[step],"数据采集","数据专员","组织编制    /    批次 BZ-1130")
    p.panel(56,182,1328,114)
    p.flow(80,206,[("选择文件","核对模板与月份"),("格式校验","检查组织编码"),("处理异常","定位问题行"),("导入结果","核对接收数量")],step)
    p.panel(56,316,1328,528,["选择数据来源","模拟异步任务","校验结果","接收确认"][step],"演示环境    /    数据不上传")
    if step==0:
        p.upload(80,402,1280)
        p.note(80,572,1280,"浏览器只核对扩展名和大小，不读取文件内容。校验结果来自虚构样例。","muted")
        p.alertbox(80,648,1280,"请选择文件后开始校验。")
        p.actionbar(80,746,1280,"开始校验","validate",guard("=@file_label == '尚未选择    /    XLSX、CSV，最大 10 MB'",change({"@error":"请先选择文件。"}),goto("checking")),"退出","center")
    elif step==1:
        p.loading(80,414,1280)
        p.note(80,606,1280,"这里保留加载状态供评审。点击查看结果，或取消并返回文件选择。")
        p.actionbar(80,746,1280,"查看校验结果","next","invalid","取消","upload")
    elif step==2:
        p.result(80,402,1280,"有 2 行需要修正","12 行中 10 行通过。整批尚未写入，修正后请重新校验。","red")
        p.table(80,532,[132,242,292,614],["行号","问题字段","原始值","修正建议"],[["4","组织编码","HD-01","补齐公司编码前缀"],["9","核定编制","-3","核对人数并改为非负整数"]],54)
        p.actionbar(80,746,1280,"模拟修正后重试","retry","received","重新选择","upload")
    else:
        p.result(80,402,1280,"全部 12 行已通过校验","本次模拟接收 12 行，失败 0 行，重复 0 行。")
        p.fileline(80,552,1280,"编制清单.xlsx","样例回执    /    BZ-1130","查看编制","org","open")
        p.actionbar(80,746,1280,"继续导入","again","upload","完成","center")
    return p
