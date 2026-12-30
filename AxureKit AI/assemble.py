"""Render all page recipes to a new RP/eric source. Refuse to overwrite a hand-edited source."""
import argparse
from library.dashboards import board_pages
from library.components import js,T,apply_theme
from library.regulation import dashboard,ledger,detail,feedback,review,closed,INITIAL
from library.business import organization,score,talent,project,restricted
from pathlib import Path
from library.modules import EXTRA,hub,risk,no_results,rule,contract,ingest
from library.people import roster,profile,transfer,moved,grid,decision,receipt
from library.admin import roles,audit,draft
INITIAL.update(EXTRA,operation="inspect",staff="HR-018",post="项目专员",dept="工程管理部",stage="项目验收",subject="通过")
def pages():
    return [dashboard(),ledger(),ledger(True),detail(),feedback(),review(),closed(),organization(),score(),talent(),project(),restricted(),
            hub(),risk(),risk(False),risk(False,True),no_results(),rule(),contract(),
            *[ingest(i) for i in range(4)],roster(),roster(True),profile(),transfer(),moved(),grid(),
            decision(),decision(True),receipt(),roles(),audit(),draft(),*board_pages()]
def source(items):
    return "\n".join(['RP/eric target=11 name="集团数智管控平台" domain=web theme=enterprise-light']+
        [f"var {k}: text = {js(v)}" for k,v in INITIAL.items()]+['']+[p.source()+'\n' for p in items])
if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("directory",type=Path)
    cli.add_argument("--theme",choices=list(T["themes"]),default=T["theme"])
    opts=cli.parse_args()
    apply_theme(opts.theme)
    dest=opts.directory
    dest.mkdir(exist_ok=True,parents=True)
    with (dest/"source.rp1").open('x',encoding='utf8') as f:f.write(source(pages()))
    print(dest/"source.rp1")
