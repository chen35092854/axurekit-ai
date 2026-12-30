"""Reusable RP/1 composites. Dimensions are logical desktop pixels."""
class Patterns:
    def select(self,x,y,w,key,options,at=0):
        self.add("combobox",x,y,w,44,id=key,options=options,selectedIndex=at)
    def radio(self,x,y,w,key,group,title,checked=False):
        self.add("radio",x,y,w,32,title,id=key,group=group,checked=checked)
    def check(self,x,y,w,key,title,checked=False):
        self.add("checkbox",x,y,w,32,title,id=key,checked=checked)
    def choices(self,x,y,w,h,key,options):
        self.add("listbox",x,y,w,h,id=key,options=options,selectedIndex=0)
    def formrow(self,x,y,w,key,title,hint,value="",required=True):
        self.label(x,y,w,24,("*  " if required else "")+title,"ink",14,600)
        self.field(x,y+32,w,key,hint,value)
    def readout(self,x,y,w,title,value):
        self.label(x,y,w,24,title,"muted")
        self.rect(x,y+32,w,44,"wash",6)
        self.label(x+12,y+40,w-24,28,value,"muted",14)
    def period(self,x,y,w,prefix,start,end):
        width=(w-44)//2
        self.select(x,y,width,prefix+"_from",start)
        self.label(x+width,y,44,44,"至","muted",14,400,"center")
        self.select(x+width+44,y,width,prefix+"_to",end)
    def tabs(self,x,y,items,current):
        for i,(key,name,target) in enumerate(items):
            self.btn(x+i*158,y,146,name,target,"tab_"+key,"light" if key==current else "base")
    def pager(self,x,y,items,current,total):
        self.label(x,y,142,36,f"共 {total} 条    /    {len(items)} 页","muted",13)
        for i,target in enumerate(items):
            self.btn(x+150+i*46,y,36,str(i+1),target,"pg_"+str(i+1),"main" if i==current else "base",36)
    def flow(self,x,y,names,step,w=1280):
        unit=w//len(names)
        for i,(name,desc) in enumerate(names):
            xx=x+i*unit
            c="green" if i<step else "brand" if i==step else "muted"
            self.rect(xx,y,32,32,c,16)
            self.label(xx,y,32,32,str(i+1),"white",15,600,"center")
            self.label(xx+44,y,unit-58,30,name,c,16,600)
            self.label(xx+44,y+36,unit-54,24,desc,"muted",13)
            if i<len(names)-1:self.rect(xx+unit-66,y+15,46,2,"line")
    def timeline(self,x,y,w,items,dy=76):
        for i,(name,caption) in enumerate(items):
            yy=y+i*dy
            if i<len(items)-1:self.rect(x+5,yy+14,2,dy,"line")
            self.rect(x,yy+8,12,12,"brand" if not i else "border",6)
            self.label(x+28,yy,w-28,28,name,"ink",15,600)
            self.label(x+28,yy+30,w-28,24,caption,"muted",13)
    def fileline(self,x,y,w,name,meta,button,target,key):
        self.rect(x,y,w,76,"wash",6)
        self.rect(x+16,y+16,44,44,"mint",6)
        self.label(x+16,y+16,44,44,name.split(".")[-1].upper(),"green",13,700,"center")
        self.label(x+76,y+9,w-244,30,name,"ink",15,600)
        self.label(x+76,y+40,w-244,24,meta,"muted",13)
        self.btn(x+w-148,y+18,132,button,target,key,"base")
    def result(self,x,y,w,title,desc,tone="green"):
        self.rect(x,y,w,104,{"green":"mint","amber":"sand","red":"rose","brand":"soft"}[tone],8)
        self.rect(x,y+12,5,80,tone,0)
        self.label(x+28,y+14,w-56,38,title,tone,22,700)
        self.label(x+28,y+56,w-56,30,desc,"text",14)
    def group_title(self,x,y,w,name,meta=""):
        self.rect(x,y+7,4,18,"brand",0)
        self.label(x+14,y,w-16,32,name,"ink",18,700)
        if meta:self.label(x+w-320,y,320,32,meta,"muted",13,400,"right")
    def actionbar(self,x,y,w,primary,key,action,secondary,back):
        self.rule(x,y,w)
        self.btn(x+w-290,y+20,110,secondary,back,key+"_cancel","base")
        self.btn(x+w-164,y+20,164,primary,action,key)
    def compare(self,x,y,w,label,old,new):
        self.label(x,y,146,40,label,"muted")
        half=(w-212)//2
        self.label(x+150,y,half,40,old,"text",15)
        self.label(x+150+half,y,62,40,"→","muted",18,400,"center")
        self.label(x+212+half,y,half,40,new,"brand",15,600)
        self.rule(x,y+50,w)
    def avatar(self,x,y,w,code,role,unit,dynamic=False):
        self.rect(x,y,64,64,"soft",32)
        self.label(x,y,64,64,"岗" if dynamic else code[-3:],"brand",20,700,"center")
        self.label(x+82,y,w-82,32,"=var.staff + '    /    ' + var.post" if dynamic else code+"    /    "+role,"ink",18,700)
        self.label(x+82,y+36,w-82,26,"='异动对象    /    ' + var.dept" if dynamic else unit,"muted",14)
    def trend(self,x,y,w,h,items):
        peak=max([v for _,v in items]+[1])
        col=w//len(items)
        self.rule(x,y+h-36,w)
        for i,(month,value) in enumerate(items):
            xx=x+i*col
            bars=round(value/peak*(h-80))
            if bars:self.rect(xx+col//2-16,y+h-36-bars,32,bars,"brand" if i==len(items)-1 else "mark",4)
            self.label(xx,y+h-68-bars,col,28,str(value),"ink",14,600,"center")
            self.label(xx,y+h-32,col,26,month,"muted",13,400,"center")
    def distribution(self,x,y,w,items):
        total=sum(v for _,v,_ in items)
        used=0
        for i,(key,v,tone) in enumerate(items):
            length=(w-used if i==len(items)-1 else round(v*w/total)) if total else 0
            if length:self.rect(x+used,y,length,18,tone)
            used+=length
            off=x+i*(w//len(items))
            self.rect(off,y+40,10,10,tone,2)
            self.label(off+18,y+32,w//len(items)-18,26,f"{key}   {v}","text",14)
    def entry(self,x,y,w,num,title,summary,target):
        self.rect(x,y,w,130,"white",8)
        self.label(x+20,y+16,42,32,num,"brand",16,700)
        self.label(x+64,y+16,w-206,32,title,"ink",18,700)
        self.btn(x+w-128,y+16,108,"进入",target,"open_"+target,"light",36)
        self.label(x+20,y+68,w-40,32,summary,"muted",14)
    def matrix(self,x,y,w,cells,target):
        for i,(name,value) in enumerate(cells):
            xx=x+i%3*(w+8)
            yy=y+i//3*100
            self.rect(xx,yy,w,92,["wash","soft","mint","wash","soft","soft","sand","wash","wash"][i],6)
            self.label(xx+14,yy+10,w-28,26,name,"ink",14,600)
            if i==2:self.btn(xx+14,yy+42,w-28,f"查看 {value} 人",target,"pool","base",36)
            else:self.label(xx+14,yy+42,w-28,34,str(value)+" 人","text",18,700)
    def lineage(self,x,y,w,nodes):
        width=(w-112)//3
        for i,(system,batch) in enumerate(nodes):
            xx=x+i*(width+56)
            self.rect(xx,y,width,88,"soft" if i==2 else "wash",6)
            self.label(xx+16,y+10,width-32,32,system,"ink",16,600)
            self.label(xx+16,y+48,width-32,24,batch,"muted",13)
            if i<2:self.label(xx+width,y+24,56,40,"→","brand",22,400,"center")
    def permit(self,x,y,title,key,initial):
        self.label(x,y,240,32,title,"ink",15,600)
        for i,(label,checked) in enumerate(zip(["汇总查看","明细查看","办理","导出"],initial)):
            self.check(x+250+i*178,y,148,key+str(i),label,checked)
    def alertbox(self,x,y,w,txt):
        self.rect(x,y,w,46,"wash",6)
        self.label(x+14,y+7,w-28,32,txt,"muted",14,id="error")
    def filterbar(self,x,y,w,key,label,options,action,back):
        self.label(x,y,100,44,label,"ink",14,600)
        self.select(x+108,y,288,key,options)
        self.btn(x+412,y+2,104,"查询",action,"search")
        self.btn(x+530,y+2,100,"重置",back,"clear","base")
        self.rule(x,y+66,w)
