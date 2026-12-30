from .modules import app,change,goto,guard,show
def roles():
    p=app("roles","角色与数据权限","系统设置","权限管理员","演示策略    /    角色调整")
    p.panel(56,182,264,662,"系统设置")
    p.sidebar(80,270,216,[("roles","角色权限"),("audit","操作审计"),("draft","任务草稿")],"roles")
    p.panel(340,182,1044,662,"监管查看岗","本页仅演示授权冲突检查")
    p.select(364,270,464,"units",["本单位","本单位及下级","集团全部单位"])
    p.note(364,344,996,"演示规则    /    薪资明细不允许导出。确认操作只在当前会话内生效。","amber")
    p.permit(364,444,"工资总额","salary",[True,False,False,False])
    p.permit(364,508,"个人薪资","pay",[False]*4)
    p.permit(364,572,"风险台账","risk",[True,True,True,False])
    p.alertbox(364,652,996,"变更前请核对数据范围。")
    p.actionbar(364,746,996,"校验范围","save",guard("=@pay3 == true",change({"@error":"个人薪资不可导出，请取消勾选。"}),change({"$access":"=@units","@error":"范围校验通过，演示权限未写入后台。"})),"重置","roles")
    return p
def audit():
    p=app("audit","操作审计记录","系统设置","审计员","只读示例    /    合同 HT-008")
    p.panel(56,182,264,662,"系统设置")
    p.sidebar(80,270,216,[("roles","角色权限"),("audit","操作审计"),("draft","任务草稿")],"audit")
    p.panel(340,182,1044,662,"合同额度调整","HT-008    /    变更 01")
    p.compare(364,282,996,"合同额（万元）","1,100","1,200")
    p.timeline(364,400,920,[("10-09   16:08    变更生效","系统同步    /    合同额度更新为 1,200 万元"),("10-09   15:50    复核通过","集团核查岗    /    已核对补充协议"),("10-09   10:30    提交申请","北方装备公司    /    调整采购数量")],96)
    p.btn(364,752,162,"查看关联合同","contract","linked")
    return p
def draft():
    p=app("draft","监管任务草稿","任务管理","监管专员","本地草稿    /    两个演示槽位")
    p.panel(56,182,1328,662,"清单维护","仅保留本次演示的草稿")
    for i,(mode,caption) in enumerate([("create","新增任务"),("inspect","查看详情"),("edit","编辑任务"),("remove","删除任务")]):
        values={"$operation":mode,"@modal_title":caption,"@modal_text":"=var.revision" if mode!="create" else "","@modal_tip":"请填写任务名称。","@modal_save":"新增" if mode=="create" else "保存"}
        if mode in ["inspect","remove"]:
            values["@modal_tip"]="当前任务只读。" if mode=="inspect" else "删除后将清空首行任务，请确认。"
            values["@modal_save"]="关闭" if mode=="inspect" else "确认删除"
        actions=show("modal")+change(values)+[{"type":"disable" if mode in ["inspect","remove"] else "enable","target":"modal_text"}]
        p.btn(80+i*166,258,150,caption,actions,mode+"_open",["main","base","base","danger"][i])
    p.table(80,364,[126,358,154],["编号","任务名称","操作范围"],[
        ["RW-001","=var.revision","查看及维护"],
        ["RW-002","=var.task","新增写入"]],78)
    p.timeline(80,578,620,[("任务 01    维护已有名称","可查看、编辑或清空当前任务。"),("任务 02    录入新名称","再次新增会替换第二行演示值。")],62)
    p.note(80,720,1280,"新增写入第二行，其余操作作用于第一行。删除清空演示值，编辑可重新填写。","muted")
    def content():
        p.field(28,98,488,"modal_text","输入任务名称")
        p.label(28,164,488,32,"请核对信息。","muted",14,id="modal_tip")
    submit={"cases":[{"when":"=var.operation == 'inspect'","do":show("modal",False)},
        {"when":"=var.operation == 'remove'","do":change({"$revision":"已删除"},"draft")},
        {"when":"=@modal_text == ''","do":change({"@modal_tip":"任务名称必填。"})},
        {"when":"=var.operation == 'edit'","do":change({"$revision":"=@modal_text"},"draft")},
        {"else":True,"do":change({"$task":"=@modal_text"},"draft")}]}
    p.dialog("modal","管理任务",content,"保存",submit)
    return p
