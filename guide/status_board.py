#!/usr/bin/env python3
"""검수 현황표. 현황.json 하나를 고치고 다시 실행하면 현황표.html과 현황표.md가 갱신된다.
   status_board.py 현황.json          (파일이 없으면 본보기를 만든다)
found=확정된 한글판 결함 수, fixed=최종 롬으로 다시 시험해 사라진 수. 판정 전 후보는 세지 않는다."""
import sys,os,json,html,datetime as D
STAGES=['대기','자동 검사 중','후보 판정 중','키 조합 시험 중','수정 중','재시험 중','끝남']
EX=dict(title='스트레스 검수 현황',games=[dict(name='게임 이름',platform='SFC',stage='수정 중',found=2,fixed=1,defects='목록을 넘길 때 글자 깨짐(고침). START를 누른 채 Y를 누르면 멈춤(원인 찾음)',note='수정판 시험 중'),dict(name='다른 게임',platform='GBA',stage='대기',found=0,fixed=0,defects='',note='')])
p=sys.argv[1] if len(sys.argv)>1 else '현황.json'
if not os.path.exists(p): json.dump(EX,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1); print('본보기를 만들었습니다:',p)
d=json.load(open(p,encoding='utf-8')); G=d['games']
for g in G:
    if g['stage'] not in STAGES: sys.exit(f"{g['name']}: 단계는 {', '.join(STAGES)} 중 하나")
    if not 0<=g['fixed']<=g['found']: sys.exit(f"{g['name']}: 고침이 찾음보다 많습니다")
    if g['stage']=='끝남' and g['fixed']<g['found'] and not g.get('note'): sys.exit(f"{g['name']}: 못 고친 결함의 이유를 note에 적으세요")
bad=[g for g in G if g['found']]; F=sum(g['found'] for g in G); X=sum(g['fixed'] for g in G); done=sum(g['stage']=='끝남' for g in G)
now=(D.datetime.now(D.timezone.utc)+D.timedelta(hours=9)).strftime('%Y-%m-%d %H:%M'); top=[('문제 확인한 게임',len(bad)),('찾은 결함',F),('수정한 결함',X),('검사 끝난 게임',f'{done} / {len(G)}')]
out=os.path.join(os.path.dirname(os.path.abspath(p)),'현황표'); c=lambda s:str(s).replace('|','/').replace('\n',' ')
m=[f"# {d['title']}",'',f'{now} 기준(한국 시간)','',' · '.join(f'{k} **{v}**' for k,v in top),'','| 게임 | 기종 | 찾음 | 고침 | 결함 내용 | 상태 |','|---|---|---|---|---|---|']
m+=['| '+' | '.join(c(x) for x in(g['name'],g['platform'],g['found'],g['fixed'],g['defects'],g.get('note') or g['stage']))+' |' for g in bad]
m+=['','**단계별 게임**','']+[f"- {s}({len(l)}): "+', '.join(l) for s in STAGES[::-1] if (l:=[c(g['name']) for g in G if g['stage']==s])]
open(out+'.md','w',encoding='utf-8').write('\n'.join(m)+'\n')
e=lambda s:html.escape(str(s))
h=f'''<!DOCTYPE html><html lang=ko><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{e(d['title'])}</title><style>
:root{{color-scheme:light dark}}body{{font:16px/1.6 "Noto Sans KR","Malgun Gothic",sans-serif;max-width:1000px;margin:auto;padding:24px 16px;word-break:keep-all;overflow-wrap:anywhere}}h1{{margin:0}}
.t{{display:flex;flex-wrap:wrap;gap:8px 36px;margin:20px 0}}.t b{{display:block;font-size:36px;line-height:1.2}}.w{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:640px}}th,td{{text-align:left;vertical-align:top;border-bottom:1px solid #8886;padding:8px 12px 8px 0}}th{{white-space:nowrap}}td.n{{font-weight:700;font-size:20px}}</style>
<h1>{e(d['title'])}</h1><p>{now} 기준(한국 시간)</p><div class=t>'''+''.join(f'<div>{k}<b>{v}</b></div>' for k,v in top)+'</div><div class=w><table><tr><th>게임<th>찾음<th>고침<th>결함 내용<th>상태</tr>'
h+=''.join(f"<tr><td><b>{e(g['name'])}</b> {e(g['platform'])}<td class=n>{g['found']}<td class=n>{g['fixed']}<td>{e(g['defects'])}<td>{e(g.get('note') or g['stage'])}</tr>" for g in bad)+'</table></div><h2>단계별 게임</h2>'
h+=''.join(f"<p><b>{s} {len(l)}</b><br>{', '.join(l)}</p>" for s in STAGES[::-1] if (l:=[e(g['name']) for g in G if g['stage']==s]))+'</html>'
open(out+'.html','w',encoding='utf-8').write(h); print('\n'.join(m))
