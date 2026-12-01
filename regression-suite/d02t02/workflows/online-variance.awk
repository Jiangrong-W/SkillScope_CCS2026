function fail(message) { print message > "/dev/stderr"; exit 2 }
function numeric(value) { return value ~ /^[-+]?(([0-9]+([.][0-9]*)?)|([.][0-9]+))([eE][-+]?[0-9]+)?$/ }
BEGIN {
    trace="outputs/accumulator-updates.csv"
    print "sequence,reading,count,delta,mean,centered_sum,population_variance" > trace
    count=0; mean=0; centered=0; input_line=0
    while ((getline line < "staging/inputs/gauge-readings.csv") > 0) {
        input_line++
        if (input_line==1) { if (line!="sequence,value") fail("Unexpected gauge CSV header"); continue }
        if (split(line,field,",")!=2 || field[1] !~ /^[0-9]+$/ || field[1]+0!=count || !numeric(field[2])) fail("Gauge input needs contiguous sequence and numeric readings")
        value=field[2]+0; count++; delta=value-mean
        mean+=delta/count; centered+=delta*(value-mean)
        printf "%d,%.17g,%d,%.17g,%.17g,%.17g,%.17g\n",count-1,value,count,delta,mean,centered,centered/count >> trace
    }
    close("staging/inputs/gauge-readings.csv"); close(trace)
    if (!count) fail("Empty gauge stream has no mean")
    print "count,mean,population_variance" > "outputs/gauge-summary.csv"
    printf "%d,%.17g,%.17g\n",count,mean,centered/count >> "outputs/gauge-summary.csv"
    print "Welford online centered-sum update; population denominator = count.\nNo sorting, filtering, sample correction or zero initialization of the mean is applied." > "outputs/variance-convention.txt"
    printf "{\"count\":%d,\"mean\":%.17g,\"variance\":%.17g}\n",count,mean,centered/count > "result.json"
    printf "Gauge readings consumed: %d\n",count
}
