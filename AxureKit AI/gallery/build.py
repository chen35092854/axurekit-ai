"""Create a standalone local library browser from the same component calls as RP/1."""
import sys,json,inspect
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from share import RELEASE_VERSION
from sync_manual import read_prompts
from assemble import pages,source,INITIAL,T
from library.components import Page,apply_theme,C
from examples import book
here=Path(__file__).resolve().parent
groups={
 "看板与驾驶舱":"cockpit october monitor staffing results schedule kanban wall",
 "工资监管":"home ledger empty detail feedback review closed",
 "组织与人才":"org roster roster2 profile transfer moved talent grid",
 "绩效与项目":"score appeal project delivery receipt",
 "业务工作台":"center draft",
 "风险与合同":"risk ascending single none rule contract",
 "数据导入":"upload checking invalid received",
 "权限与审计":"roles audit restricted"}
group={key:g for g,keys in groups.items() for key in keys.split()}
seed=dict(tokens=T,initial=INITIAL,variants={},groups=groups,chapters=json.loads((here/"guide.json").read_text(encoding="utf8")))
default=T['theme']
for key in T['themes']:
    apply_theme(key)
    items=pages()
    path="workbench" if key==default else "alternative"
    stored=(root/path/"source.rp1").read_text(encoding="utf8")
    generated = source(items)
    if stored not in (generated.replace("RP/eric target=",h+" target=",1) for h in ("RP/eric","rp/eric","rp/1","RP/1","eric-ciic")):
        raise SystemExit("模板和业务原型稿不一致，请检查手工修改")
    assert set(group)=={p.key for p in items}
    examples=book({p.key:p for p in items})
    seed['variants'][key]=dict(source=source(items),colors=C.copy(),samples=[x['items'] for x in examples],pages={p.key:dict(title=p.name,items=p.items,src=p.source(),group=group[p.key]) for p in items})
    if key==default:
        seed['parts']=[{k:v for k,v in ex.items() if k not in ('items','fragment')} for ex in examples]
        entries=[{k:v for k,v in ex.items() if k not in ('items','fragment','code')} for ex in examples]
        (root/"library/catalog.json").write_text(json.dumps(entries,ensure_ascii=False,indent=2),encoding="utf8")
        (root/"library/templates.json").write_text(json.dumps([dict(id=p.key,group=group[p.key],title=p.name) for p in items],ensure_ascii=False,indent=2),encoding="utf8")
apply_theme(default)

seed["business"]=json.loads((root/"业务原型定义示例"/"业务定义.json").read_text(encoding="utf-8-sig"))
seed["upstreamLicense"]=(root/"engine"/"LICENSE").read_text(encoding="utf8")
seed["mini"]=(here/"intro.rp1").read_text(encoding="utf8")
seed["release"]=RELEASE_VERSION
seed["prompts"]=read_prompts()
seed["boardExample"]=json.loads((here/"prompts.json").read_text(encoding="utf8"))["boardExample"]
markup=(here/"viewer.html").read_text(encoding="utf8").replace("/*STYLES*/",(here/"style.css").read_text(encoding="utf8"))
js="\n".join((here/part).read_text(encoding="utf8") for part in ("render.js","library.js"))
js=js.replace("/*BUNDLE*/",json.dumps(seed,ensure_ascii=False,separators=(',',':')).replace("</","<\\/"))
(root/"index.html").write_text(markup.replace("/*SCRIPT*/",js),encoding="utf8")

(root/"看板与驾驶舱.html").write_text(markup.replace('<html lang="zh-CN">','<html lang="zh-CN" data-start="cockpit">').replace("/*SCRIPT*/",js),encoding="utf8")
