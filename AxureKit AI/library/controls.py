from .patterns import Patterns
def show(key,visible=True):
    return [{"type":"show" if visible else "hide","target":key}]
class Controls(Patterns):
    def icon(self,x,y,sign,tone="brand"):
        self.rect(x,y,32,32,{"brand":"soft","green":"mint","amber":"sand","red":"rose"}[tone],16)
        self.label(x,y,32,32,sign,tone,18,700,"center")
    def breadcrumb(self,x,y,segments):
        for i,(label,key) in enumerate(segments):
            w=len(label)*15+20
            if key:self.btn(x,y,w,label,key,"crumb"+str(i),"light",32)
            else:self.label(x,y,w,32,label,"muted",14)
            x+=w
            if i<len(segments)-1:
                self.label(x,y,30,32,"/","muted",14,400,"center")
                x+=30
    def sidebar(self,x,y,w,items,current):
        for i,(target,title) in enumerate(items):
            self.btn(x,y+i*54,w,title,target,"menu_"+target,"light" if target==current else "base",42)
    def tree(self,x,y,w):
        self.btn(x,y,w,"示范集团",show("branches",False),"collapse","light")
        self.btn(x,y+52,w,"展开所属单位",show("branches"),"expand","base")
        def draw():
            self.rect(12,12,2,172,"line")
            for i,(name,dest) in enumerate([("华东工程公司","org"),("技术中心","talent"),("人力资源部","roster"),("集团汇总","ledger")]):
                xx=26 if i in (0,3) else 44
                self.rect(14,24+i*48,xx-14,1,"line")
                self.btn(xx,6+i*48,w-xx-8,name,dest,"branch"+str(i),"base",36)
        self.layer("branches",x,y+110,w,196,draw,True)
    def layer(self,key,x,y,w,h,draw,visible=False):
        self.add("box",x,y,w,h,id=key,layout="stack",fill="#FFFFFF",visible=visible,radius=8,stroke="#DDE5EF")
        start=len(self.lines)
        pos=len(self.items)
        draw()
        self.lines[start:]=["  "+line for line in self.lines[start:]]
        self.items[pos-1]["children"]=self.items[pos:]
        del self.items[pos:]
    def dialog(self,key,title,content,button,submit,danger=False):
        def draw():
            self.label(28,20,480,36,title,"ink",20,700,id=key+"_title")
            self.rule(28,72,488)
            content()
            self.btn(248,242,112,"取消",show(key,False),key+"_cancel","base")
            self.btn(372,242,144,button,submit,key+"_save","danger" if danger else "main")
        self.layer(key,786,338,544,310,draw)
    def searchbox(self,x,y,w,key,placeholder,action,reset):
        self.field(x,y,w-212,key,placeholder)
        self.btn(x+w-200,y+2,94,"搜索",action,key+"_search")
        self.btn(x+w-94,y+2,94,"重置",reset,key+"_reset","base")
    def advanced(self,x,y,w,content):
        self.btn(x,y,w,"展开条件",show("filters"),"advanced","base")
        def draw():
            content()
            self.btn(12,108,138,"收起条件",show("filters",False),"fold","base",36)
        self.layer("filters",424,266,930,158,draw)
    def batch(self,x,y,w,label,action):
        self.btn(x,y,w,label,action,"batch","light")
    def sortby(self,x,y,w,title,target):
        self.btn(x,y,w,title,target,"sort_order","base",36)
    def day(self,x,y,w,key,title,choices):
        self.label(x,y,w,24,title,"ink",14,600)
        self.select(x,y+32,w,key,choices)
    def upload(self,x,y,w):
        self.rect(x,y,w,142,"wash",8)
        self.icon(x+20,y+16,"+")
        self.label(x+68,y+16,w-96,32,"选择本地文件或使用内置样例","ink",16,600)
        self.label(x+20,y+56,w-40,28,"尚未选择    /    XLSX、CSV，最大 10 MB","muted",14,id="file_label")
        self.btn(x+20,y+92,148,"选择文件",[{"set":{"@file_label":"已选择模拟文件    编制清单.xlsx"}}],"choose_file","base",36)
        self.btn(x+180,y+92,144,"使用样例",[{"set":{"@file_label":"已选择样例    编制清单.xlsx"}}],"sample_file","light",36)
        self.btn(x+336,y+92,104,"移除",[{"set":{"@file_label":"尚未选择    /    XLSX、CSV，最大 10 MB"}}],"remove_file","base",36)
    def loading(self,x,y,w):
        self.rect(x,y,w,160,"wash",8)
        self.label(x+24,y+16,w-48,32,"正在校验数据格式与组织编码","ink",16,600)
        for i,len_ in enumerate([w-48,w-158,w-324]):
            self.rect(x+24,y+62+i*28,len_,12,"line",6)
    def empty_state(self,x,y,w,title,desc,button,target):
        self.label(x,y,w,40,title,"ink",22,700,"center","message")
        self.label(x,y+52,w,28,desc,"muted",14,400,"center")
        self.btn(x+w//2-92,y+108,184,button,target,"return_all")
    def person_picker(self,x,y,w,key,people):
        self.label(x,y,w,24,"经办人员","ink",14,600)
        self.choices(x,y+32,w,104,key,people)
    def job_picker(self,x,y,w,key,positions):
        self.label(x,y,w,24,"目标岗位","ink",14,600)
        self.select(x,y+32,w,key,positions)
