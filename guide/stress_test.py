#!/usr/bin/env python3
"""깨짐 유발 스트레스 테스트. 같은 상태에서 무작위로 단추를 눌러 모든 프레임을 검사한다. libretro_run.py와 같은 폴더에 둔다.

 vary  한 롬. 글자 칸 순환 위치 같은 RAM 값의 시작값만 바꿔 같은 단추를 누르고 모든 프레임을 비교한다. 다르면 칸이 겹친 것.
   stress_test.py vary 코어 게임.sfc 시작.state --poke 2DE=40,78,A8,C4 --pre "B 46" --open "DOWN 46 A 46"
   값은 메뉴를 닫은 상태에서 바꾸고(--pre) 그다음에 연다(--open). 열린 채로 바꾸면 정상 롬도 다르게 나온다.
 pair  롬 두 개(이전 판과 새 판 등). 같은 상태와 단추로 달라진 프레임을 찾는다. 비교용 롬은 --ref
   stress_test.py pair 코어 새판.sfc 시작.state --ref 이전판.sfc
 solo  롬 하나만. 한두 프레임 번쩍임, 오래 멈춘 화면을 후보로 뽑는다.
   stress_test.py solo 코어 게임.sfc 시작.state
 combo 롬 하나. 회복·치트 조합키를 누르는 순서, 간격, 길이를 바꾸고 다른 단추와 겹쳐 눌러 멈춤과 남은 조각을 찾는다.
   stress_test.py combo 코어 게임.sfc 시작.state --combo START+Y --combo SELECT+START --close B

시작 상태는 libretro_run.py --save로 만든다. 여러 개를 쉼표 없이 나열할 수 있다.
단추 비중: --keys "A:10 B:3 UP:4 DOWN:7". --poke는 16진수이고 여러 번 쓸 수 있다(번호가 같은 값끼리 한 묶음).
끝난 값: 0=후보 없음, 1=후보 있음(출력 폴더에 PNG, GIF, 재현.json), 2=실행 오류.
자리 표시가 다르거나 난수를 쓰는 화면, 회복으로 바뀐 체력 숫자는 정상이어도 후보로 나온다. 후보는 반드시 눈으로 보고 원본과 비교한다.
"""
import sys,os,json,zlib,random,argparse,traceback
from concurrent.futures import ProcessPoolExecutor,as_completed
import multiprocessing as mp
import numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from libretro_run import Emu
def weights(t): return {k:float(n or 1) for k,_,n in(x.partition(':') for x in t.split())}
def keys(a,seed):
    w=weights(a.keys); r=random.Random(seed); return r.choices(list(w),list(w.values()),k=a.n)
def pokes(a):
    p=[(int(k,16),[int(v,16) for v in vs.split(',')]) for k,_,vs in(x.partition('=') for x in a.poke)]
    return [[(k,v[i%len(v)]) for k,v in p] for i in range(max((len(v) for _,v in p),default=1))]
def play(a,rom,st,ks,poke=(),want=None):
    """프레임마다 CRC. want(프레임 집합)가 있으면 그 프레임 그림도 돌려준다."""
    e=Emu(a.core,rom,a.sys); e.run(2); e.load(open(st,'rb').read()); e.run(2); e.play(a.pre)
    if poke:
        m=e.memory(2)
        for k,v in poke: m[k]=v
    e.play(a.open)
    f=[];pic={}
    for k in ks:
        for i in range(a.hold+a.wait):
            e.run(1,k if i<a.hold else ''); f.append(zlib.crc32(e.img[0]))
            if want and len(f)-1 in want: pic[len(f)-1]=Image.fromarray(e.array())
    return f,pic
def _child(q,args):
    try: q.put(play(*args))
    except BaseException: q.put(traceback.format_exc())
def steps(e,L,rec=None):
    for k,n in L:
        for _ in range(n):
            e.run(1,k)
            if rec is not None: rec.append(e.array())
def still(e,n=60):
    """n프레임 동안 바뀌지 않은 점과 마지막 그림"""
    a=e.array(); m=np.ones(a.shape[:2],bool)
    for _ in range(n//3):
        e.run(3); b=e.array()
        if b.shape!=a.shape: return None,b
        m&=(a==b).all(-1)
    return m,b
def combo(q,a,st,seed):
    try:
        e=Emu(a.core,a.rom,a.sys); e.run(2); e.load(open(st,'rb').read()); e.run(2); e.play(a.pre+' '+a.open); s0=e.save()
        r=random.Random(seed); w=weights(a.keys); out=[]; seen={}; cnt=dict(시험=0,멈춤=0,잔상=0,판단못함=0)
        for t in range(a.tries):
            x,y=r.choice(a.combo).split('+')
            if r.random()<.5: x,y=y,x
            L=[]
            if r.random()<.7: L+=[(r.choice(list(w)),4),('',r.randint(0,30))]       # 다른 창을 열거나 닫는 중에
            base=list(L)
            for _ in range(r.choice((1,1,2))):
                n,h,g=r.randint(0,20),r.choice((2,4,10,50)),r.randint(0,40)            # 먼저 누른 채 n, 함께 h, 떼고 g
                L+=[(x,n),(x+'+'+y,h),('',g)]; base+=[('',n+h+g)]
            C=([(a.close,4),('',24)]*4+[('',120)])*2
            K=r.choices(list(w),list(w.values()),k=12); P=sum([[(k,4),('',20)] for k in K],[]); cnt['시험']+=1
            def alive(M):
                e.load(s0); steps(e,M+C); m,im=still(e,120); f=[]; H=set()
                for p in P+[(k,n) for k in w for n in(4,)]+[('',30)]:
                    steps(e,[p]); H.add(zlib.crc32(e.img[0]))
                return m,im,len(H)
            m,im,h=alive(L); kind=None
            m2,im2,h2=alive(base)
            if h<=2 and h2>3: kind='멈춤'
            elif m is None or m2 is None or im.shape!=im2.shape: cnt['판단못함']+=1
            else:
                d=(im!=im2).any(-1)&m&m2; c=int(d.sum())
                if d.size*a.area<c: cnt['판단못함']+=1                               # 아직 다른 화면. 창이 안 닫혔거나 진행이 달라짐
                elif c>=6: # 움직이는 그림을 빼려고 한참 더 기다린 뒤에도 같은 자리가 그대로인지 본다
                    A=[]
                    for M in(L,base): e.load(s0); steps(e,M+C); e.run(600); A.append(still(e,300))
                    if A[0][0] is not None and A[1][0] is not None: d&=(A[0][1]!=A[1][1]).any(-1)&A[0][0]&A[1][0]
                    if d.sum()>=a.min: kind='잔상'
            if kind:
                cnt[kind]+=1; ys,xs=(0,0) if kind=='멈춤' else (lambda v:(int(v[0].min())//16,int(v[1].min())//32))(np.nonzero(d))
                seen[(kind,ys,xs)]=seen.get((kind,ys,xs),0)+1
                if seen[(kind,ys,xs)]==1:
                    nm=f'combo_{os.path.splitext(os.path.basename(st))[0]}_{seed}_{t}_{kind}'; d0=os.path.join(a.out,nm)
                    e.load(s0); F=[]; steps(e,L+C,F); e.load(s0); G=[]; steps(e,base+C,G); z=[i for i in range(0,len(F),6)]
                    g=[Image.fromarray(np.concatenate([F[i],np.full((F[i].shape[0],4,3),255,np.uint8),G[i]],1)) for i in z if F[i].shape==G[i].shape]
                    if g: Image.fromarray(np.concatenate([im,np.full((im.shape[0],4,3),255,np.uint8),im2],1)).save(d0+'.png') if im.shape==im2.shape else g[-1].save(d0+'.png'); g[0].save(d0+'.gif',save_all=True,append_images=g[1:],duration=100,loop=0)
                    json.dump(dict(mode='combo',core=a.core,rom=a.rom,state=st,pre=a.pre,open=a.open,kind=kind,combo=x+'+'+y,steps=L,close=C,probe=P),open(d0+'_재현.json','w'),ensure_ascii=False,indent=1)
                    out.append((t,int(d.sum()) if kind=='잔상' else 0,kind,' '.join(f'{k or "쉼"}:{n}' for k,n in L)))
        q.put((cnt,out))
    except BaseException: q.put(traceback.format_exc())
def one(job):
    a,mode,st,seed=job
    if mode=='combo':
        q=mp.Queue(); c=mp.Process(target=combo,args=(q,a,st,seed)); c.start(); r=q.get(timeout=3000); c.join()
        if isinstance(r,str): raise RuntimeError(r)
        return st,seed,r[0],r[1]
    ks=keys(a,seed); step=a.hold+a.wait
    V=[(a.rom,p) for p in pokes(a)] if mode=='vary' else [(a.rom,()),(a.ref,())] if mode=='pair' else [(a.rom,())]
    def iso(rom,p,want=None): # 코어는 프로세스마다 하나만 연다
        q=mp.Queue(); c=mp.Process(target=_child,args=(q,(a,rom,st,ks,p,want))); c.start(); r=q.get(timeout=900); c.join()
        if isinstance(r,str): raise RuntimeError(r)
        return r
    R=[iso(r,p)[0] for r,p in V]; n=len(R[0]); why={}
    if mode=='solo':
        f=R[0]
        for i in range(2,n-2): # 1~2프레임만 다른 그림이 끼었다가 그대로 돌아옴
            if f[i]!=f[i-1] and (f[i+1]==f[i-1] or f[i+2]==f[i-1]): why[i]='번쩍임'
        s=0
        for i in range(1,n+1):
            if i==n or f[i]!=f[i-1]:
                if i-s>=a.freeze: why[s]=f'{i-s}프레임 멈춤'
                s=i
        if n and len(set(f[-a.freeze:]))==1: why.setdefault(n-1,'끝까지 멈춤')
    else:
        for i in range(n):
            if len({x[i] for x in R})>1: why[i]='화면 다름'
    G=[]
    for i in sorted(why):
        if G and i-G[-1][1]<=2 and why[i]==G[-1][2]: G[-1][1]=i
        else: G.append([i,i,why[i]])
    if G:
        g=max(G,key=lambda x:x[1]-x[0]); c=(g[0]+g[1])//2; lo,hi=max(0,g[0]-12),min(n,g[0]+36)
        W=set(range(lo,hi))|{c}; P=[iso(r,p,W)[1] for r,p in V]
        name=f'{mode}_{os.path.splitext(os.path.basename(st))[0]}_{seed}'; d=os.path.join(a.out,name)
        def row(i):
            m=[p[i] for p in P]; w=sum(x.width+4 for x in m); o=Image.new('RGB',(w,max(x.height for x in m)),(255,0,255)); x=0
            for q in m: o.paste(q,(x,0)); x+=q.width+4
            return o
        row(c).save(d+'.png'); fr=[row(i) for i in range(lo,hi)]
        fr[0].save(d+'.gif',save_all=True,append_images=fr[1:],duration=100,loop=0)
        json.dump(dict(mode=mode,core=a.core,rom=a.rom,ref=a.ref,state=st,seed=seed,pre=a.pre,open=a.open,poke=[p for _,p in V],hold=a.hold,wait=a.wait,
            keys=ks[:g[1]//step+1],frames=G),open(d+'_재현.json','w'),ensure_ascii=False,indent=1,default=int)
    return st,seed,n*len(V),[(x,y,t,ks[x//step]) for x,y,t in G]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('mode',choices=['vary','pair','solo','combo']);p.add_argument('core');p.add_argument('rom');p.add_argument('state',nargs='+')
    p.add_argument('--ref');p.add_argument('--poke',action='append',default=[]);p.add_argument('--pre',default='',help='값을 바꾸기 전에 누를 단추(메뉴 닫기)');p.add_argument('--open',default='',help='값을 바꾼 뒤 누를 단추(검사할 메뉴 열기)');p.add_argument('--sys')
    p.add_argument('--keys',default='A:10 B:4 X:2 Y:6 UP:4 DOWN:7 LEFT:3 RIGHT:3 L:1 R:1 START:1 SELECT:1')
    p.add_argument('-n',type=int,default=90,help='실행마다 누르는 횟수');p.add_argument('--seeds',type=int,default=8);p.add_argument('--first',type=int,default=0)
    p.add_argument('--hold',type=int,default=4);p.add_argument('--wait',type=int,default=40);p.add_argument('--freeze',type=int,default=1200)
    p.add_argument('--combo',action='append',default=[],help='시험할 조합키. 여러 번');p.add_argument('--close',default='B',help='창을 닫는 단추');p.add_argument('--tries',type=int,default=40,help='combo에서 실행마다 시험 횟수');p.add_argument('--min',type=int,default=6,help='combo에서 잔상으로 볼 최소 점 수');p.add_argument('--area',type=float,default=.25)
    p.add_argument('-o','--out',default='stress');p.add_argument('-j',type=int,default=max(1,(os.cpu_count() or 2)-1))
    a=p.parse_args()
    if a.mode=='vary' and len(pokes(a))<2: p.error('vary는 --poke 값이 두 개 이상 필요합니다')
    if a.mode=='pair' and not a.ref: p.error('pair는 --ref가 필요합니다')
    if a.mode=='combo' and not a.combo: p.error('combo는 --combo START+Y처럼 조합키가 필요합니다')
    os.makedirs(a.out,exist_ok=True); N=bad=err=0; T={}
    with ProcessPoolExecutor(a.j) as x:
        for f in as_completed([x.submit(one,(a,a.mode,s,i)) for s in a.state for i in range(a.first,a.first+a.seeds)]):
            try: st,seed,n,g=f.result()
            except Exception as e: err+=1; print('실행 오류:',str(e).strip().splitlines()[-1]); continue
            if a.mode=='combo': T={k:T.get(k,0)+v for k,v in n.items()}
            else: N+=n
            if g: bad+=1; print(f'후보 {os.path.basename(st)} seed={seed} {len(g)}건 '+('(시험번호,다른 점 수,종류,단추):' if a.mode=='combo' else '(시작,끝,종류,단추):'),g[:4],flush=True)
    print(('조합키 '+', '.join(f'{k} {v}' for k,v in T.items()) if a.mode=='combo' else f'검사 프레임 {N}')+f', 후보가 나온 실행 {bad}/{len(a.state)*a.seeds}, 오류 {err}'); sys.exit(2 if err else 1 if bad else 0)
