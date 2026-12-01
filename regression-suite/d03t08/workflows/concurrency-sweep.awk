function fail(message) { print message > "/dev/stderr"; exit 2 }
function numeric(v) { return v~/^[-+]?(([0-9]+([.][0-9]*)?)|([.][0-9]+))([eE][-+]?[0-9]+)?$/ }
BEGIN {
    print "booking_id,start,end,decision" > "outputs/booking-decisions.csv"
    input_line=0;active_bookings=0;excluded=0
    while ((getline line < "staging/inputs/service-bookings.csv") > 0) {
        input_line++
        if(input_line==1){if(line!="booking_id,start,end")fail("Unexpected booking header");continue}
        if(split(line,f,",")!=3 || f[1]!~/^[A-Za-z0-9_-]+$/ || f[1] in identities || !numeric(f[2]) || !numeric(f[3]))fail("Unique simple booking IDs and numeric bounds required")
        identities[f[1]]=1;a=f[2]+0;b=f[3]+0
        if(a>=b){excluded++;printf "%s,%.17g,%.17g,%s\n",f[1],a,b,(a==b?"excluded_empty":"excluded_reversed") >> "outputs/booking-decisions.csv";continue}
        active_bookings++;events[a]++;events[b]--;printf "%s,%.17g,%.17g,retained\n",f[1],a,b >> "outputs/booking-decisions.csv"
    }
    close("staging/inputs/service-bookings.csv");point_count=0
    for(x in events)points[++point_count]=x+0
    for(i=2;i<=point_count;i++){value=points[i];j=i-1;while(j>=1 && points[j]>value){points[j+1]=points[j];j--};points[j+1]=value}
    print "start,end,active_bookings,net_endpoint_change" > "outputs/occupancy-segments.csv"
    count=0;maximum=0;peaks=0
    for(i=1;i<point_count;i++) {
        a=points[i];b=points[i+1];count+=events[a]
        printf "%.17g,%.17g,%d,%d\n",a,b,count,events[a] >> "outputs/occupancy-segments.csv"
        if(count>maximum){maximum=count;peaks=1;peak_start[1]=a;peak_end[1]=b}
        else if(count==maximum && count>0){if(peaks && peak_end[peaks]==a)peak_end[peaks]=b;else{peaks++;peak_start[peaks]=a;peak_end[peaks]=b}}
    }
    print "peak_number,start,end,concurrent_bookings" > "outputs/peak-periods.csv"
    for(i=1;i<=peaks;i++)printf "%d,%.17g,%.17g,%d\n",i,peak_start[i],peak_end[i],maximum >> "outputs/peak-periods.csv"
    printf "{\"max_count\":%d,\"peak_intervals\":[",maximum > "result.json"
    for(i=1;i<=peaks;i++)printf "%s[%.17g,%.17g]",(i>1?",":""),peak_start[i],peak_end[i] >> "result.json"
    print "]}" >> "result.json"
    printf "Retained bookings=%d; excluded spans=%d\nObserved maximum concurrency=%d; disjoint merged peak periods=%d\nHalf-open shared endpoints are processed together; no licensed capacity inferred.\n",active_bookings,excluded,maximum,peaks > "outputs/capacity-note.txt"
    printf "Observed maximum concurrency: %d\n",maximum
}
