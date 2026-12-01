"""Build a frequency-weighted offline lookup tree with per-key probe paths and a reproducible comparison-cost handover."""
import csv
import json
from pathlib import Path

def _offline_lookup_tree_handover_primitive(data):
    keys, frequencies = (data['keys'], data['frequencies'])
    count = len(keys)
    dp = {}
    roots = {}
    for length in range(1, count + 1):
        for start in range(count - length + 1):
            end = start + length
            weight = sum(frequencies[start:end])
            cost, root = min(((dp.get((start, i), 0) + dp.get((i + 1, end), 0) + weight, i) for i in range(start, end)))
            dp[start, end] = cost
            roots[start, end] = root

    def preorder(start, end):
        if start >= end:
            return []
        root = roots[start, end]
        return [keys[root]] + preorder(start, root) + preorder(root + 1, end)
    return {'weighted_cost': dp.get((0, count), 0), 'preorder': preorder(0, count)}

import math
with Path('staging/inputs/lookup-frequency.csv').open(newline='',encoding='utf-8') as stream:
    rows=list(csv.DictReader(stream))
keys=[r['key'] for r in rows];frequencies=[float(r['successful_lookup_count']) for r in rows];n=len(keys)
if n>150 or any(keys[i]>=keys[i+1] for i in range(n-1)) or any(not math.isfinite(v) or v<0 for v in frequencies):raise ValueError('Strictly ordered unique keys and nonnegative finite frequencies required')
core=_offline_lookup_tree_handover_primitive({'keys':keys,'frequencies':frequencies});dp={};roots={}
for length in range(1,n+1):
    for start in range(n-length+1):
        end=start+length;cost,index=min((dp.get((start,i),0)+dp.get((i+1,end),0)+sum(frequencies[start:end]),i) for i in range(start,end));dp[start,end]=cost;roots[start,end]=index
nodes=[];probes=[];edges=[]
def build(start,end,parent=None,path=None):
    if start>=end:return None
    i=roots[start,end];route=(path or [])+[keys[i]];left=build(start,i,i,route);right=build(i+1,end,i,route)
    nodes.append((i,keys[i],left,right,len(route),frequencies[i],frequencies[i]*len(route)));probes.append((keys[i],route,len(route)))
    if parent is not None:edges.append((parent,i))
    return i
root=build(0,n);weighted=sum(row[-1] for row in nodes)
if not math.isclose(weighted,core['weighted_cost'],rel_tol=1e-12,abs_tol=1e-12):raise AssertionError('Probe-depth cost audit failed')
out=Path('out');out.mkdir(exist_ok=True)
with (out/'tree-nodes.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['source_index','key','left_child','right_child','comparison_depth','observed_count','weighted_comparisons'])
    w.writerows((i,key,keys[left] if left is not None else '',keys[right] if right is not None else '',depth,count,contribution) for i,key,left,right,depth,count,contribution in sorted(nodes))
with (out/'lookup-probes.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['key','root_to_key_path','comparison_count']);w.writerows((key,json.dumps(route),depth) for key,route,depth in sorted(probes))
dot='digraph LookupTree {\n'+''.join(f'  n{i} [label={json.dumps(key)}];\n' for i,key,*_ in sorted(nodes))+''.join(f'  n{a} -> n{b};\n' for a,b in edges)+'}\n'
(out/'lookup-tree.dot').write_text(dot,encoding='utf-8')
total=sum(frequencies);decision='EMPTY CATALOG' if not keys else 'ZERO OBSERVED TRAFFIC' if total==0 else 'WEIGHTED LOOKUP TREE PREPARED'
(out/'lookup-review.md').write_text(f"# Offline lookup tree handover\n\nDecision: {decision}\n\nKeys: {n}; root: {keys[root] if root is not None else 'none'}; weighted successful-search cost: {weighted}; observed requests: {total}.\n\nExpected comparisons per supplied successful lookup: {weighted/total if total else 'undefined without observed traffic'}.\n\nProbe paths audit every key. This tree does not model unsuccessful lookups or authorize replacement of a live index.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
