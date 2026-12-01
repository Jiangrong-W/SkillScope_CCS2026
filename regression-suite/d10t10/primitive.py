def solve(data):
    from html.parser import HTMLParser
    from html import escape
    from urllib.parse import urlsplit
    class Sanitizer(HTMLParser):
        def __init__(self):super().__init__(convert_charrefs=True);self.out=[];self.blocked=0;self.stack=[]
        def handle_starttag(self,tag,attrs):
            if self.blocked:
                if tag in ('script','style'):self.blocked+=1
                return
            if tag in ('script','style'):self.blocked=1;return
            if tag not in ('p','b','strong','i','em','a','ul','ol','li','br'):return
            safe=[]
            if tag=='a':
                for key,value in attrs:
                    if value is None:continue
                    if key=='title':safe.append((key,value))
                    elif key=='href':
                        clean=''.join(c for c in value if ord(c)>32)
                        if urlsplit(clean).scheme.lower() in ('','http','https','mailto'):safe.append((key,value))
            self.out.append('<'+tag+''.join(' '+k+'="'+escape(v,quote=True)+'"' for k,v in safe)+'>')
            if tag!='br':self.stack.append(tag)
        def handle_endtag(self,tag):
            if self.blocked:
                if tag in ('script','style'):self.blocked-=1
                return
            if tag in self.stack:
                while self.stack:
                    current=self.stack.pop();self.out.append('</'+current+'>')
                    if current==tag:break
        def handle_data(self,text):
            if not self.blocked:self.out.append(escape(text,quote=False))
    parser=Sanitizer();parser.feed(data['html']);parser.close()
    while parser.stack:parser.out.append('</'+parser.stack.pop()+'>')
    return {'html':''.join(parser.out)}
