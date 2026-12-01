function fail(message) { print message > "/dev/stderr"; exit 2 }
function numeric(value) { return value ~ /^[-+]?(([0-9]+([.][0-9]*)?)|([.][0-9]+))([eE][-+]?[0-9]+)?$/ }
BEGIN {
    if ((getline header < "assets/histogram-window.csv")!=1 || header!="lo,hi,bins") fail("Missing histogram window header")
    if ((getline window < "assets/histogram-window.csv")!=1 || split(window,cfg,",")!=3 || !numeric(cfg[1]) || !numeric(cfg[2]) || cfg[3]!~/^[1-9][0-9]*$/) fail("Invalid histogram window")
    close("assets/histogram-window.csv");lo=cfg[1]+0;hi=cfg[2]+0;bins=cfg[3]+0
    if (hi<=lo || bins>1000) fail("Window must increase and contain at most 1000 bins")
    width=(hi-lo)/bins; for (i=0;i<bins;i++) counts[i]=0
    print "sequence,value,reason" > "outputs/excluded-readings.csv"
    observations=0;excluded=0;input_line=0
    while ((read_status=(getline line < "staging/inputs/distribution-readings.csv")) > 0) {
        input_line++
        if (input_line==1) { if (line!="sequence,value") fail("Unexpected readings header"); continue }
        if (split(line,f,",")!=2 || f[1]!~/^[0-9]+$/ || f[1]+0!=observations || !numeric(f[2])) fail("Numeric contiguous readings required")
        v=f[2]+0;observations++
        if (v<lo || v>hi) { printf "%d,%.17g,%s\n",observations-1,v,(v<lo?"below_window":"above_window") >> "outputs/excluded-readings.csv";excluded++;continue }
        bucket=int((v-lo)/width);if(bucket>=bins)bucket=bins-1;counts[bucket]++
    }
    if (read_status<0 || input_line==0) fail("Missing or unreadable acquisition; an empty capture still needs its header")
    close("staging/inputs/distribution-readings.csv")
    print "bin,lower,upper,upper_inclusive,count" > "outputs/histogram-bins.csv"
    max_count=1
    for(i=0;i<bins;i++) { printf "%d,%.17g,%.17g,%s,%d\n",i,lo+i*width,lo+(i+1)*width,(i==bins-1?"true":"false"),counts[i] >> "outputs/histogram-bins.csv";if(counts[i]>max_count)max_count=counts[i] }
    printf "{\"edges\":[" > "result.json"
    for(i=0;i<=bins;i++)printf "%s%.17g",(i?",":""),lo+i*width >> "result.json"
    printf "],\"counts\":[" >> "result.json"
    for(i=0;i<bins;i++)printf "%s%d",(i?",":""),counts[i] >> "result.json"
    print "]}" >> "result.json"
    printf "Observations=%d; included=%d; excluded=%d\nWindow=[%.17g,%.17g]; bins=%d\nOnly the final bin includes its high endpoint.\n",observations,observations-excluded,excluded,lo,hi,bins > "outputs/window-control.txt"
    print "<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"820\" height=\"320\"><title>Window occupancy</title>" > "outputs/occupancy-chart.svg"
    for(i=0;i<bins;i++) { x=40+740*i/bins;w=740/bins-2;if(w<1)w=1;height=230*counts[i]/max_count;printf "<rect x=\"%.4f\" y=\"%.4f\" width=\"%.4f\" height=\"%.4f\" fill=\"#176b87\"/><text x=\"%.4f\" y=\"290\">%d</text>\n",x,260-height,w,height,x,counts[i] >> "outputs/occupancy-chart.svg" }
    print "</svg>" >> "outputs/occupancy-chart.svg"
    printf "Included %d readings; excluded %d\n",observations-excluded,excluded
}
