"""PC component functions. Coordinates are in logical pixels. Emit genuine RP/1 controls."""
import json
from pathlib import Path
T = json.loads(Path(__file__).with_name("tokens.json").read_text(encoding="utf8"))
C = {}
def apply_theme(key):
    C.clear()
    C.update(T["colors"])
    C.update(T["themes"][key]["override"])
    T["theme"]=key
apply_theme(T["theme"])
COL = lambda key: C.get(key, key)
def js(x):
    return json.dumps(x, ensure_ascii=False, separators=(',',':'))
def goto(page):
    return [{"goto":page}]
def change(values, page=None):
    return [{"set":values}]+(goto(page) if page else [])
def guard(condition,yes,no):
    return {"cases":[{"when":condition,"do":yes},{"else":True,"do":no}]}

NAV = [("home","监管总览"),("ledger","预算监测"),("org","组织人事"),("score","绩效管理"),("talent","人才盘点"),("project","咨询项目"),("center","应用中心"),("cockpit","驾驶舱")]
from .controls import Controls
from .charts import Charts
class Page(Controls,Charts):
    def __init__(self,key,name,tab,role,context,subtitle):
        self.key,self.name = key,name
        self.items=[]
        self.lines=[f'page #{key} [1440x900] name={js(name)}', f'  box #root [1440x900] layout=stack fill="{C["bg"]}"']
        self.header(tab,role)
        self.label(56,88,800,24,context,"muted",13)
        self.label(56,119,840,44,name,"ink",28,700)
        if subtitle:self.label(866,126,518,32,subtitle,"muted",14,400,"right")
    def add(self,kind,x,y,w,h,txt="",id=None,click=None,**args):
        id=id or "el_"+str(len(self.lines))
        if any(i["id"]==id for i in self.items): raise ValueError(id)
        if min(x,y)<0 or w<=0 or h<=0 or x+w>1440 or y+h>900: raise ValueError((id,x,y,w,h))
        self.items.append(dict(kind=kind,x=x,y=y,w=w,h=h,text=txt,id=id,click=click,**args))
        src=f'    {kind} #{id} [{w}x{h}]'
        if txt: src+=" "+js(txt)
        src+=f' x={x} y={y}'+''.join(f' {k}={js(v)}' for k,v in args.items())
        self.lines.append(src)
        if click: self.lines.append("      +onClick "+js(click))
    def rect(self,x,y,w,h,fill="white",radius=0,id=None):
        self.add("box",x,y,w,h,id=id,layout="stack",fill=COL(fill),radius=radius)
    def label(self,x,y,w,h,txt,color="text",size=14,weight=400,align="left",id=None,click=None):
        self.add('label',x,y,w,h,txt,id,click,color=COL(color),fontSize=size,fontWeight=weight,align=align)
    def btn(self,x,y,w,txt,target,id,style="main",h=40):
        fg,bg,border={"main":("white","brand","brand"),"light":("brand","soft","soft"),"base":("text","white","border"),"danger":("red","rose","rose"),"nav":("navInk","nav","nav"),"active":("navSelected","navActive","navActive"),"link":("brand","white","white")}[style]
        self.add("button",x,y,w,h,txt,id,goto(target) if isinstance(target,str) else target,
                 color=C[fg],fill=C[bg],stroke=C[border],fontSize=15 if style in ("nav","active") else 14,
                 radius=0 if style in ("nav","active") else T["radius"]["control"],
                 styles={"hover":{"fill":C["navActive" if style in ("nav","active") else "mainHover" if style=="main" else "soft"]}})
    def field(self,x,y,w,id,placeholder,value=""):
        self.add("input",x,y,w,44,id=id,placeholder=placeholder,value=value,stroke=C['border'],fill=C["white"],radius=6,fontSize=14,styles={"focused":{"stroke":C['brand']}})
    def panel(self,x,y,w,h,title=None,meta=None):
        self.rect(x,y,w,h,"white",T["radius"]["panel"])
        if title:self.label(x+24,y+16,w-48,32,title,"ink",18,700)
        if meta:self.label(x+w-314,y+16,290,32,meta,"muted",13,400,"right")
    def tag(self,x,y,txt,tone="brand",w=84,id=None):
        self.rect(x,y,w,28,dict(brand="soft",red="rose",amber="sand",green="mint",muted="wash")[tone],4)
        self.label(x+2,y+2,w-4,24,txt,tone,13,600,"center",id)
    def rule(self,x,y,w):
        self.rect(x,y,w,1,"line")
    def pair(self,x,y,w,key,value,id=None,color="ink"):
        self.label(x,y,w,22,key,"muted",13)
        self.label(x,y+28,w,30,value,color,16,600,id=id)
    def note(self,x,y,w,txt,tone="brand"):
        self.rect(x,y,w,48,{"brand":"soft","amber":"sand","green":"mint","muted":"wash"}[tone],6)
        self.label(x+16,y+8,w-32,32,txt,tone,14)
    def bar(self,x,y,w,ratio,tone="brand",h=10):
        self.rect(x,y,w,h,"barLight",4)
        if ratio>0:self.rect(x,y,max(1,round(w*min(1,ratio))),h,tone,4)
    def metric(self,x,y,w,title,value,desc,color="ink"):
        self.label(x,y,w,24,title,"muted",14)
        self.label(x,y+30,w,44,value,color,32,700)
        self.label(x,y+82,w,22,desc,"muted",13)
    def table(self,x,y,widths,heads,rows,rh=56,nums=()):
        width=sum(widths)
        for r,row in enumerate([heads]+rows):
            yy=y if r==0 else y+44+(r-1)*rh
            height=44 if not r else rh
            if not r:self.rect(x,yy,width,height,"wash",4)
            else:self.rule(x,yy+height-1,width)
            xx=x
            assert len(row)==len(widths)
            for c,(v,w) in enumerate(zip(row,widths)):
                mid=yy+height//2
                if isinstance(v,tuple):
                    if v[0]=="tag": self.tag(xx+12,mid-14,*v[1:])
                    elif v[0]=="go":self.btn(xx+6,mid-18,w-12,v[1],v[2],v[3],"link",36)
                    elif v[0]=="bar":self.bar(xx+12,mid-5,w-24,v[1],v[2])
                else:
                    self.label(xx+12,mid-14,w-24,28,v,("muted" if not r else "ink" if c==0 else "text"),13 if not r else 14,600 if not r or c==0 else 400,"right" if c in nums else "left")
                xx+=w
    def steps(self,x,y,stage):
        for i,label in enumerate(["预警核查","整改反馈","集团复核","办结归档"]):
            xx=x+i*314
            self.tag(xx,y,label,"green" if i<stage else "brand" if i==stage else "muted",112)
            if i<3:self.rect(xx+128,y+13,170,2,"bar" if i<stage else "line")
    def header(self,active,role):
        self.rect(0,0,1440,68,"nav")
        for i,h in enumerate([14,23,32]):self.rect(56+i*10,50-h,7,h,["sky","mark","sky"][i],0)
        self.label(98,16,210,36,"集团数智管控平台","navTitle",20,700)
        for i,(slug,title) in enumerate(NAV):
            x=284+98*i
            self.btn(x,0,98,title,slug,"nav_"+slug,"active" if active==slug else "nav",68)
            if active==slug:self.rect(x+23,64,52,4,"sky")
        self.label(1040,20,344,28,"示范集团    /    "+role,"navInk",14,400,"right")
        self.label(56,861,880,26,"示范集团     /     原型演示环境     ·     全部业务数据均为虚构","muted",13)
        self.label(1084,861,300,26,"集团数字化管理中心     ·     RP 11","muted",13,400,"right")
    def confirm(self,title,tip,actions):
        self.add("box",464,318,512,236,id="confirm",layout="stack",fill=C["white"],stroke=C["border"],radius=8,visible=False)
        start=len(self.lines)
        self.label(32,28,448,40,title,"ink",20,700)
        self.label(32,82,448,32,tip,"text",15)
        self.btn(216,164,116,"取消",[{"type":"hide","target":"confirm"},{"set":{"@error":"已取消办结，可继续复核。"}}],"cancel_confirm","base")
        self.btn(348,164,132,"确认办结",[{"type":"hide","target":"confirm"}]+actions,"finish")
        self.lines[start:]=["  "+line for line in self.lines[start:]]
        self.items[-5]["children"]=self.items[-4:]
        del self.items[-4:]
    def source(self):
        return "\n".join(self.lines)
