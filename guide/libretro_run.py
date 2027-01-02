#!/usr/bin/env python3
"""화면 없는 libretro 실행기.
  libretro_run.py 코어 게임 "600 START 120 RIGHT+B:30 A" -o 화면.png [--sys BIOS폴더] [--save 파일] [--load 파일] [--opt 이름=값]
입력: 숫자=그만큼 프레임 진행, 버튼=4프레임 누르고 12프레임 놓기, 버튼:30=30프레임 누르기, A+B=동시.
코드에서 쓸 때: from libretro_run import Emu. 프로세스 하나에 에뮬레이터 하나만 연다.
"""
import sys,os,ctypes as C,tempfile,argparse,shutil,atexit
import numpy as np
from PIL import Image
B=dict(B=0,Y=1,SELECT=2,START=3,UP=4,DOWN=5,LEFT=6,RIGHT=7,A=8,X=9,L=10,R=11,L2=12,R2=13,L3=14,R3=15)
class GI(C.Structure): _fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]
class Var(C.Structure): _fields_=[('key',C.c_char_p),('value',C.c_char_p)]
class SI(C.Structure): _fields_=[('name',C.c_char_p),('ver',C.c_char_p),('ext',C.c_char_p),('full',C.c_bool),('block',C.c_bool)]
def find(core):
    if os.path.exists(core): return os.path.abspath(core)
    p=f'/opt/libretro/cores/{core}_libretro.so'
    if os.path.exists(p): return p
    sys.exit(f'코어가 없습니다: {core}. setup_cloud.sh를 먼저 실행하세요.')
class Emu:
    def __init__(s,core,rom,sysdir=None,opts=None):
        L=s.L=C.CDLL(find(core)); s.fmt=0; s.pad=0; s.frame=0; s.img=None; s.touch=None
        s.dir=tempfile.mkdtemp(prefix='lr'); atexit.register(shutil.rmtree,s.dir,True)
        s._sv=s.dir.encode(); s._sy=os.path.abspath(sysdir or s.dir).encode()
        s.opts={k.encode():v.encode() for k,v in (opts or {}).items()}
        def env(c,d):
            c&=0xffff
            if c==9: C.cast(d,C.POINTER(C.c_char_p))[0]=s._sy; return True
            if c==31: C.cast(d,C.POINTER(C.c_char_p))[0]=s._sv; return True
            if c==10: s.fmt=C.cast(d,C.POINTER(C.c_int))[0]; return True
            if c==17: C.cast(d,C.POINTER(C.c_bool))[0]=False; return True
            if c==16: # 코어가 알려 준 설정의 기본값
                v=C.cast(d,C.POINTER(Var)); i=0
                while v[i].key: s.opts.setdefault(v[i].key,v[i].value.split(b'; ',1)[-1].split(b'|')[0]); i+=1
                return True
            if c==15:
                v=C.cast(d,C.POINTER(Var)); x=s.opts.get(v[0].key)
                if x is None: return False
                v[0].value=x; return True
            return False
        def video(d,w,h,p):
            if not d: return
            n=4 if s.fmt==1 else 2
            a=np.frombuffer(C.string_at(d,p*h),np.uint8).reshape(h,p)[:,:w*n].copy()
            s.img=(a,s.fmt)
        def state(port,dev,i,k):
            dev&=0xff
            if port: return 0
            if dev==1: return s.pad if k==256 else (s.pad>>k)&1
            if dev==6 and s.touch: return s.touch[k] if k<2 else 1 if k==2 else 0
            return 0
        V=C.c_void_p;s.cb=dict(environment=C.CFUNCTYPE(C.c_bool,C.c_uint,V)(env),
          video_refresh=C.CFUNCTYPE(None,V,C.c_uint,C.c_uint,C.c_size_t)(video),
          audio_sample=C.CFUNCTYPE(None,C.c_int16,C.c_int16)(lambda a,b:None),
          audio_sample_batch=C.CFUNCTYPE(C.c_size_t,V,C.c_size_t)(lambda d,n:n),
          input_poll=C.CFUNCTYPE(None)(lambda:None),
          input_state=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)(state))
        for k,v in s.cb.items(): getattr(L,'retro_set_'+k)(v)
        L.retro_init(); si=SI(); L.retro_get_system_info(C.byref(si))
        s.rom=open(rom,'rb').read() if os.path.getsize(rom)<1<<28 else None
        g=GI(os.path.abspath(rom).encode(),C.cast(C.c_char_p(s.rom),V) if s.rom else None,len(s.rom) if s.rom else 0,None)
        L.retro_load_game.restype=C.c_bool
        if not L.retro_load_game(C.byref(g)): raise RuntimeError('게임을 열지 못했습니다(BIOS나 형식 확인)')
        for f in('retro_serialize','retro_unserialize'): getattr(L,f).restype=C.c_bool
        for f in('retro_serialize_size','retro_get_memory_size'): getattr(L,f).restype=C.c_size_t
        L.retro_get_memory_data.restype=V
    def run(s,n=1,keys=''):
        s.pad=sum(1<<B[k] for k in keys.split('+') if k)
        for _ in range(n): s.L.retro_run(); s.frame+=1
        s.pad=0
    def play(s,text):
        for t in text.split():
            if t.isdigit(): s.run(int(t)); continue
            k,_,n=t.partition(':'); s.run(int(n or 4),k); s.run(12)
    def array(s):
        a,f=s.img
        if f==1: v=a.reshape(a.shape[0],-1,4); return v[:,:,[2,1,0]].copy()
        v=a.view('<u2').astype(np.uint32)
        r,g,b=((v>>11)&31,(v>>5)&63,v&31) if f==2 else ((v>>10)&31,((v>>5)&31)*2,v&31)
        return np.stack([r*255//31,g*255//(63 if f==2 else 62),b*255//31],-1).astype(np.uint8)
    def shot(s,path): Image.fromarray(s.array()).save(path)
    def memory(s,kind=2):
        """0=게임 안 저장(SRAM), 2=작업 메모리, 3=화면 메모리. 고치면 바로 반영된다."""
        n=s.L.retro_get_memory_size(kind); p=s.L.retro_get_memory_data(kind)
        return np.ctypeslib.as_array(C.cast(p,C.POINTER(C.c_uint8)),(n,)) if n and p else None
    def save(s):
        n=s.L.retro_serialize_size(); b=C.create_string_buffer(n)
        if not s.L.retro_serialize(b,C.c_size_t(n)): raise RuntimeError('상태 저장 실패')
        # 코어의 상태에는 배터리 메모리(SRAM)가 빠지기도 한다. 같이 담지 않으면 정상 롬도 깨지거나 멈춘 것처럼 보인다
        m=s.memory(0); m=m.tobytes() if m is not None else b''
        return b.raw+m+len(m).to_bytes(4,'little')+b'SRM1'
    def load(s,d):
        m=b''
        if d[-4:]==b'SRM1': n=int.from_bytes(d[-8:-4],'little'); m=d[len(d)-8-n:len(d)-8]; d=d[:len(d)-8-n]
        if not s.L.retro_unserialize(d,C.c_size_t(len(d))): raise RuntimeError('상태 불러오기 실패')
        v=s.memory(0)
        if m and v is not None and len(v)==len(m): v[:]=np.frombuffer(m,np.uint8)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('core');p.add_argument('rom');p.add_argument('keys',nargs='?',default='600')
    p.add_argument('-o',default='screen.png');p.add_argument('--sys');p.add_argument('--save');p.add_argument('--load');p.add_argument('--opt',action='append',default=[])
    a=p.parse_args(); e=Emu(a.core,a.rom,a.sys,dict(o.split('=',1) for o in a.opt))
    if a.load: e.run(1); e.load(open(a.load,'rb').read())
    e.play(a.keys); e.shot(a.o)
    if a.save: open(a.save,'wb').write(e.save())
    print(a.o,e.array().shape[1::-1],'프레임',e.frame); sys.stdout.flush(); os._exit(0)
