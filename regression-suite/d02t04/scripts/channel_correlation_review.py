import csv
import json
import math
import html
from pathlib import Path

def channel_correlation_review_primitive(data):
    import math
    cols=list(zip(*data['matrix']));centered=[[v-sum(c)/len(c) for v in c] for c in cols]
    sums=[sum(v*v for v in c) for c in centered]
    return [[sum(a*b for a,b in zip(centered[i],centered[j]))/math.sqrt(sums[i]*sums[j]) if sums[i]*sums[j] else None for j in range(len(cols))] for i in range(len(cols))]


with Path("staging/inputs/channel-acquisition.csv").open(encoding="utf-8",newline="") as h:
    reader=csv.DictReader(h);rows=list(reader);header=reader.fieldnames or []
channels=json.loads(Path("assets/channel-layout.json").read_text())["channels"]
if header!=channels or len(rows)<2 or not channels:raise ValueError("Ordered complete channel layout and at least two observations required")
matrix=[[float(row[c]) for c in channels] for row in rows]
if any(not math.isfinite(v) for r in matrix for v in r):raise ValueError("Channel observations must be finite")
result=channel_correlation_review_primitive({"matrix":matrix});columns=list(zip(*matrix));spreads=[sum((v-sum(c)/len(c))**2 for v in c) for c in columns];Path("outputs").mkdir(exist_ok=True)
with Path("outputs/correlation-matrix.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["channel"]+channels)
    for c,row in zip(channels,result):w.writerow([c]+["" if v is None else v for v in row])
with Path("outputs/channel-quality.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["channel","observations","mean","centered_sum_squares","status"])
    for c,col,spread in zip(channels,columns,spreads):w.writerow([c,len(col),sum(col)/len(col),spread,"constant" if not spread else "variable"])
with Path("outputs/pairwise-correlations.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["left_channel","right_channel","correlation","status"])
    for i,c in enumerate(channels):
        for j,d in enumerate(channels):w.writerow([c,d,"" if result[i][j] is None else result[i][j],"undefined_constant_channel" if result[i][j] is None else "finite"])
size=72;dimension=140+size*len(channels);svg=['<svg xmlns="http://www.w3.org/2000/svg" width="'+str(dimension)+'" height="'+str(dimension)+'"><title>Channel correlation heatmap</title>']
for i,c in enumerate(channels):
    svg.append('<text x="5" y="'+str(120+i*size)+'">'+html.escape(c)+'</text><text x="'+str(110+i*size)+'" y="35">'+html.escape(c)+'</text>')
    for j,value in enumerate(result[i]):
        fill="#c4c4c4" if value is None else "#176b87" if value>=0 else "#bc4d2b"
        svg.append('<rect x="'+str(100+j*size)+'" y="'+str(70+i*size)+'" width="68" height="68" fill="'+fill+'"/><text x="'+str(110+j*size)+'" y="'+str(110+i*size)+'" fill="white">'+('NA' if value is None else format(value,'.3f'))+'</text>')
Path("outputs/correlation-heatmap.svg").write_text("\n".join(svg)+"</svg>\n");Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
