"""使用同目录的中文业务定义创建独立的两页演示。运行记录按时间保存。"""
from pathlib import Path
import datetime, json, subprocess, sys

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
sys.path.insert(0, str(KIT))
from library.components import Page, apply_theme, js

def build(data):
    rule = data["关注规则"]
    if (data["版本"] != "0.1" or data["执行率口径"] != "累计发放合计除以年度预算合计"
        or rule["指标"] != "单位执行率" or rule["比较"] != "大于"):
        raise ValueError("本示例只实现 0.1 版合并执行率和单位执行率大于阈值规则")
    unit, limit = data["金额单位"], rule["阈值百分比"]
    if type(limit) is not int or limit <= 0:
        raise ValueError("阈值须为正整数百分数")
    rows = [(a["单位"],a["年度预算"],a["累计发放"]) for a in data["所属单位"]]
    if not 1 <= len(rows) <= 4 or len(set(k for k,b,v in rows))!=len(rows):
        raise ValueError("本版面支持 1 至 4 个不同单位")
    if any(type(b) is not int or type(v) is not int or b<=0 or v<0 for k,b,v in rows):
        raise ValueError("预算应为正整数，累计发放应为非负整数。零预算需单独核查")
    budget, paid = sum(b for k,b,v in rows), sum(v for k,b,v in rows)
    flagged = [(k,b,v) for k,b,v in rows if v*100>b*limit]
    class Sheet(Page):
        def header(self,active,role):
            self.rect(0,0,1440,68,"white")
            self.label(56,12,820,44,data["主题"],"brand",22,700)
            self.label(1010,14,374,40,role,"ink",15,600,"right")
            self.label(56,858,1200,28,"虚构数据    /    部门业务定义示例    /    未经客户确认","muted",13)
    sections=[]
    for index,(key,name,records) in enumerate([("overview","预算执行总览",rows),("focus",data["下钻对象"],flagged)]):
        p=Sheet(key,name,key,data["角色"],data["范围"]+"    /    "+data["时点"],"金额单位    /    "+unit)
        p.panel(56,182,1328,148)
        for i,(title,value,note) in enumerate([
           ("集团年度预算",f"{budget:,}",unit),
           ("累计发放",f"{paid:,}",unit),
           ("集团执行率",f"{paid/budget:.2%}","按合并金额计算"),
           ("关注单位",str(len(flagged)),f"单位执行率 > {limit}%")]):
            p.metric(82+332*i,200,274,title,value,note)
        p.panel(56,350,1328,494,"核查范围" if index else "单位明细",f"当前范围    /    {len(records)} 家")
        if records:
            p.table(80,424,[320,220,220,236,284],["单位","年度预算","累计发放","执行率","状态"],
                [[k,f"{b:,}",f"{v:,}",f"{v/b:.2%}",("tag","需关注","red") if v*100>b*limit else ("tag","正常","green")] for k,b,v in records],58,(1,2,3))
        else:
            p.note(80,438,1280,"无单位超过设定阈值。","green")
        p.label(80,720,1160,30,"口径    /    "+data["执行率口径"]+f"    ·    单位执行率大于 {limit}% 时列入关注范围","muted",14)
        p.label(80,778,760,38,f"当前列出 {len(records)} 家单位","ink",15,600,id="summary")
        p.btn(1168,776,192,"返回总览" if index else "查看关注单位","overview" if index else "focus","navigate")
        sections.append(p.source())
    return 'RP/eric target=11 name='+js(data["主题"])+' domain=web theme=enterprise-light\n\n'+'\n\n'.join(sections)+'\n'

if __name__=="__main__":
    apply_theme("consulting")
    data=json.loads((HERE/"业务定义.json").read_text(encoding="utf-8-sig"))
    source=build(data)
    dest=HERE/"输出"/datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    dest.mkdir(parents=True)
    (dest/"source.rp1").write_text(source,encoding="utf8")
    for file in ["业务定义.json","tests.json","scope.json"]:
        (dest/file).write_bytes((HERE/file).read_bytes())
    subprocess.run([sys.executable,"-X","utf8",str(KIT/"run.py"),str(dest)],check=True)
