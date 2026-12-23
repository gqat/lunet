import re
def parse(t):
    st=[[]]
    for m in re.finditer(r'"((?:\\.|[^"\\])*)"|([()])|([^\s()"]+)',t):
        if m[2]=='(':st.append([])
        elif m[2]==')':x=st.pop();st[-1].append(x)
        else:st[-1].append(m[1] if m[1] is not None else m[3])
    return st[0][0]
def get(x,k): return next((i for i in x if isinstance(i,list) and i and i[0]==k),None)
def all_(x,k): return [i for i in x if isinstance(i,list) and i and i[0]==k]
def block(text,start):
    d=0;q=False;i=start
    while True:
        c=text[i]
        if q:
            if c=='\\': i+=1
            elif c=='"': q=False
        elif c=='"': q=True
        elif c=='(': d+=1
        elif c==')':
            d-=1
            if d==0: return text[start:i+1]
        i+=1
