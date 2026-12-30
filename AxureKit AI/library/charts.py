"""Chart recipes. All coordinates and labels are shared by the gallery and RP/1."""
from math import cos, sin, tau

class Charts:
    def board_tabs(self,x,y,active):
        for i,(key,text) in enumerate([("cockpit","集团总览"),("monitor","监管风险"),("staffing","人力资源"),("results","绩效分析"),("schedule","项目进度"),("kanban","任务看板"),("wall","会议大屏")]):
            self.btn(x+i*102,y,96,text,key,"view_"+key,"main" if key==active else "base",34)

    def period_switch(self,x,y,october):
        for i,(key,name) in enumerate([("october","10 月"),("cockpit","11 月")]):
            self.btn(x+i*80,y,76,name,key,"month_"+key,"main" if october==(i==0) else "base",34)

    def trend_line(self,x,y,w,h,values,tone="brand"):
        from .components import COL
        if len(values)<2:raise ValueError("趋势至少需要两个点")
        self.add("sparkline",x,y,w,h,points=list(values),color=COL(tone),strokeWidth=3,smooth=False)

    def kpi_card(self,x,y,w,name,value,caption,values,tone="brand",id=None):
        self.panel(x,y,w,124)
        self.rect(x+20,y+19,4,14,tone)
        self.label(x+32,y+12,w-48,28,name,"muted",14)
        self.label(x+20,y+40,w-116,42,value,"ink",32,700,id=id)
        self.trend_line(x+w-102,y+41,84,40,values,tone)
        self.label(x+20,y+84,w-32,28,caption,"muted",13)

    def legend_key(self,x,y,title,tone="brand",fg="muted",w=94):
        self.rect(x,y+7,10,10,tone,4)
        self.label(x+18,y,w-18,24,title,fg,13)

    def time_series(self,x,y,w,labels,values,tone="brand",fg="muted",grid="line"):
        if len(labels)!=len(values):raise ValueError("标签与数值不匹配")
        self.rect(x+32,y+144,w-64,1,grid)
        self.trend_line(x+28,y+23,w-56,118,values,tone)
        for i,(key,v) in enumerate(zip(labels,values)):
            xx=round(x+32+(w-64)*i/(len(values)-1))
            yy=y+136-round(108*(v-min(values))/max(1e-6,max(values)-min(values)))
            self.rect(xx-6,yy-6,12,12,tone,6)
            self.label(xx-32,yy-30,64,22,f"{v:,}",fg,13,600,"center")
            self.label(xx-32,y+150,64,24,key,fg,13,400,"center")

    def grouped_bars(self,x,y,w,rows,tones=("mark","brand"),fg="muted",grid="line"):
        top=max(max(a,b) for _,a,b in rows) or 1
        step=w/len(rows)
        self.rect(x,y+142,w,1,grid)
        for i,(key,a,b) in enumerate(rows):
            cx=x+round((i+.5)*step)
            for j,v in enumerate([a,b]):
                hh=round(114*v/top)
                xx=cx+(-27 if j==0 else 27)
                if hh:self.rect(xx-16,y+142-hh,32,hh,tones[j],4)
                self.label(xx-27,y+114-hh,54,24,f"{v:,}",fg,13,600,"center")
            self.label(cx-48,y+150,96,24,key,fg,13,400,"center")

    def dot_ring(self,x,y,total,caption,segments,fg="ink",muted="muted"):
        n=sum(v for v,c in segments)
        if min(v for v,c in segments)<0 or n<=0:raise ValueError("构成数据必须非负且合计大于零")
        for i in range(48):
            a=tau*i/48
            cursor=(i+.5)*n/48
            for v,color in segments:
                cursor-=v
                if cursor<0:break
            self.rect(x+79+round(76*sin(a)),y+79-round(76*cos(a)),8,8,color,4)
        self.label(x+18,y+50,130,40,total,fg,24,700,"center")
        self.label(x+18,y+92,130,24,caption,muted,13,400,"center")

    def composition(self,x,y,w,segments,percent_only=False):
        total=sum(v for _,v,_ in segments)
        if total<=0 or min(v for _,v,_ in segments)<0:raise ValueError("构成数据无效")
        at=0
        for i,(key,v,tone) in enumerate(segments):
            start=round(w*at/total)
            at+=v
            width=round(w*at/total)-start
            if width:self.rect(x+start,y,width,18,tone)
            self.legend_key(x,y+32+i*32,key,tone,w=w-116)
            self.label(x+w-116,y+32+i*32,116,24,f"{v/total:.0%}" if percent_only else f"{v:,}  /  {v/total:.1%}","ink",14,600,"right")

    def ranking(self,x,y,w,rows,limit=100):
        for i,(key,v) in enumerate(sorted(rows,key=lambda a:-a[1])):
            yy=y+i*40
            self.label(x,yy,26,26,f"{i+1:02}","muted",13,600)
            self.label(x+34,yy,98,26,key,"text",14)
            self.bar(x+142,yy+8,w-236,v/max(limit,max(t for _,t in rows)), "orange" if v>limit else "brand")
            self.label(x+w-88,yy,88,26,f"{v:.1f}%","red" if v>limit else "ink",14,600,"right")

    def heat_matrix(self,x,y,w,columns,rows):
        step=(w-120)//len(columns)
        for j,key in enumerate(columns):
            self.label(x+120+j*step,y,step-6,24,key,"muted",13,400,"center")
        for i,(key,row) in enumerate(rows):
            if len(row)!=len(columns):raise ValueError(key)
            yy=y+32+i*44
            self.label(x,yy,116,38,key,"text",14)
            for j,v in enumerate(row):
                xx=x+120+j*step
                tone,fg=("rose","red") if v>100 else ("sand","amber") if v>=90 else ("soft","brand")
                self.rect(xx,yy,step-6,38,tone,6)
                self.label(xx,yy,step-6,38,f"{v:.1f}%",fg,14,600,"center")

    def target_row(self,x,y,w,title,actual,goal,maximum=100):
        if not 0<=min(actual,goal)<=max(actual,goal)<=maximum or maximum<=0:raise ValueError(title)
        self.label(x,y,156,32,title,"text",14)
        self.bar(x+164,y+10,w-300,actual/maximum,"brand" if actual>=goal else "orange",12)
        self.rect(x+163+round((w-300)*goal/maximum),y+4,2,24,"ink")
        self.label(x+w-126,y,126,32,f"{actual}   /   {goal}","ink",15,600,"right")

    def alert_row(self,x,y,w,title,detail,tag,tone,target,id):
        self.tag(x,y+6,tag,tone,78)
        self.label(x+94,y,w-180,40,title,"ink",15,600)
        self.label(x+94,y+36,w-116,24,detail,"muted",13)
        self.btn(x+w-78,y,78,"查明细",target,id,"light",36)

    def gantt_chart(self,x,y,w,months,rows):
        # All interval endpoints are inclusive, indexed from day 1.
        days=sum(d for _,d in months)
        width=w-240
        at=0
        for month,d in months:
            start=round(width*at/days)
            at+=d
            section=round(width*at/days)-start
            self.rect(x+140+start,y,section-2,32,"wash")
            self.label(x+140+start,y,section-2,32,month,"muted",13,600,"center")
        for i,(name,start,end,date,tone) in enumerate(rows):
            if not 1<=start<=end<=days:raise ValueError(name)
            yy=y+48+i*48
            self.label(x,yy,132,28,name,"ink",14,600)
            self.rect(x+140,yy+6,width,16,"wash",4)
            left=round(width*(start-1)/days)
            self.rect(x+140+left,yy+6,max(1,round(width*end/days)-left),16,tone,4)
            self.label(x+w-92,yy,92,28,date,"text",14,400,"right")

    def lane_heading(self,x,y,w,title,count,tone):
        self.rect(x,y+5,5,20,tone)
        self.label(x+16,y,w-74,30,title,"ink",18,700)
        self.label(x+w-62,y,62,30,f"{count} 项","muted",14,600,"right")

    def task_tile(self,x,y,w,code,title,owner,due,stage,tone,target,id):
        self.panel(x,y,w,172)
        self.label(x+20,y+14,w-144,28,code,"muted",13,600)
        self.tag(x+w-106,y+14,stage,tone,86)
        self.label(x+20,y+50,w-40,32,title,"ink",18,700)
        self.label(x+20,y+86,w-40,24,owner,"muted",14)
        self.rule(x+20,y+118,w-40)
        self.label(x+20,y+128,w-132,32,due,"text",13)
        self.btn(x+w-110,y+126,94,"查看任务",target,id,"light",36)

    def wall_panel(self,x,y,w,h,title,unit):
        self.rect(x,y,w,h,"#102A49",8)
        self.rect(x+22,y+22,5,18,"#49DDD6")
        self.label(x+40,y+14,w-170,34,title,"white",18,700)
        self.label(x+w-148,y+14,126,34,unit,"#B1CBE4",13,400,"right")

    def wall_metric(self,x,y,w,name,value,caption,tone="#56DDFF"):
        self.label(x,y,w,26,name,"#BDD2EB",15,400,"center")
        self.label(x,y+32,w,48,value,tone,36,700,"center")
        self.label(x,y+90,w,26,caption,"#BDD2EB",14,400,"center")
