"""Prepare a four-by-four Sudoku workshop answer sheet and clue-consistency ledger, withholding answers for contradictory givens."""
import csv
import json
from pathlib import Path

def _sudoku_workshop_sheet_review_primitive(data):
    grid = [list(row) for row in data['grid']]
    units = [[grid[r][c] for c in range(4)] for r in range(4)] + [[grid[r][c] for r in range(4)] for c in range(4)]
    units += [[grid[r][c] for r in range(rr, rr + 2) for c in range(cc, cc + 2)] for rr in (0, 2) for cc in (0, 2)]
    if any((len([v for v in unit if v]) != len(set((v for v in unit if v))) for unit in units)):
        return {'solved_grid': None}

    def search():
        options = []
        for r in range(4):
            for c in range(4):
                if grid[r][c]:
                    continue
                used = set(grid[r]) | {grid[i][c] for i in range(4)} | {grid[i][j] for i in range(r // 2 * 2, r // 2 * 2 + 2) for j in range(c // 2 * 2, c // 2 * 2 + 2)}
                values = sorted({1, 2, 3, 4} - used)
                if not values:
                    return False
                options.append((len(values), r, c, values))
        if not options:
            return True
        _, r, c, values = min(options)
        for value in values:
            grid[r][c] = value
            if search():
                return True
        grid[r][c] = 0
        return False
    return {'solved_grid': grid if search() else None}

import html
with Path('staging/inputs/workshop-grid.csv').open(newline='',encoding='utf-8') as stream:
    original=[[int(v) for v in row] for row in csv.reader(stream)]
rules=Path('assets/workshop-rules.txt').read_text(encoding='utf-8')
if len(original)!=4 or any(len(r)!=4 or any(v not in range(5) for v in r) for r in original):raise ValueError('Four-by-four clues in 0..4 required')
units=[('row',r,[original[r][c] for c in range(4)]) for r in range(4)]+[('column',c,[original[r][c] for r in range(4)]) for c in range(4)]+[('box',2*(r//2)+c//2,[original[i][j] for i in range(r,r+2) for j in range(c,c+2)]) for r in (0,2) for c in (0,2)]
contradictions=[(kind,index) for kind,index,values in units if len([v for v in values if v])!=len(set(v for v in values if v))]
core=_sudoku_workshop_sheet_review_primitive({'grid':original});board=[r[:] for r in original];solution_count=0
def count_completions():
    global solution_count
    if solution_count>=2:return
    options=[]
    for r in range(4):
        for c in range(4):
            if board[r][c]:continue
            used=set(board[r])|{board[i][c] for i in range(4)}|{board[i][j] for i in range(r//2*2,r//2*2+2) for j in range(c//2*2,c//2*2+2)}
            values=sorted(set(range(1,5))-used)
            if not values:return
            options.append((len(values),r,c,values))
    if not options:solution_count+=1;return
    _,r,c,values=min(options)
    for value in values:
        board[r][c]=value;count_completions()
    board[r][c]=0
if not contradictions:count_completions()
decision='WITHHOLD: CONTRADICTORY CLUES' if contradictions else 'WITHHOLD: NO COMPLETION' if core['solved_grid'] is None else 'REVIEW MULTIPLE COMPLETIONS' if solution_count>1 else 'UNIQUE ANSWER SHEET'
out=Path('out');out.mkdir(exist_ok=True)
with (out/'clue-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['row','column','given','answer','status'])
    for r in range(4):
        for c in range(4):w.writerow([r+1,c+1,original[r][c] or '',core['solved_grid'][r][c] if core['solved_grid'] else '', 'GIVEN' if original[r][c] else 'FILLED' if core['solved_grid'] else 'WITHHELD'])
shown=core['solved_grid'] or original
rows=''.join('<tr>'+''.join('<td class="'+('given' if original[r][c] else 'filled')+'">'+str(v or '')+'</td>' for c,v in enumerate(row))+'</tr>' for r,row in enumerate(shown))
template=Path('assets/answer-sheet-template.html').read_text(encoding='utf-8')
(out/'answer-sheet.html').write_text(template.replace('{{decision}}',html.escape(decision)).replace('{{rows}}',rows).replace('{{rules}}',html.escape(rules)),encoding='utf-8')
(out/'workshop-review.md').write_text(f"# Workshop grid review\n\nDecision: {decision}\n\nContradictory units: {contradictions}; completion count (capped at two): {solution_count}.\n\nThe answer sheet preserves givens and distinguishes filled cells. Multiple completions need instructor review.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
