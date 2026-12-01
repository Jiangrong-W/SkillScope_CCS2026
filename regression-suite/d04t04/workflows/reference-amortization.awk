function fail(message){print message > "/dev/stderr";exit 2}
function numeric(v){return v~/^[-+]?(([0-9]+([.][0-9]*)?)|([.][0-9]+))([eE][-+]?[0-9]+)?$/}
BEGIN {
    input_line=0;requests=0
    while ((getline line < "staging/inputs/loan-terms.csv") > 0) {
        input_line++
        if(input_line==1){if(line!="principal,monthly_rate,months")fail("Unexpected loan terms header");continue}
        if(split(line,f,",")!=3 || !numeric(f[1]) || !numeric(f[2]) || f[3]!~/^[1-9][0-9]*$/)fail("Numeric principal/rate and positive integer months required")
        requests++;principal=f[1]+0;rate=f[2]+0;months=f[3]+0
    }
    close("staging/inputs/loan-terms.csv")
    if(requests!=1 || principal<0 || rate<0 || rate>10 || months>600 || principal>1e12)fail("One bounded nonnegative loan scenario required")
    print "month,discount_factor,cumulative_discount" > "outputs/discount-factors.csv"
    factor=1;discount_sum=0
    for(month=1;month<=months;month++){factor/=(1+rate);discount_sum+=factor;printf "%d,%.17g,%.17g\n",month,factor,discount_sum >> "outputs/discount-factors.csv"}
    if(discount_sum<=0)fail("Discount factors underflowed")
    payment=(rate==0?principal/months:principal/discount_sum);balance=principal;interest_total=0;principal_total=0;actual_total=0
    print "month,interest,principal,balance,actual_payment,decision" > "outputs/payment-schedule.csv"
    printf "{\"payment\":%.17g,\"schedule\":[",payment > "result.json"
    for(month=1;month<=months;month++){
        interest=balance*rate;principal_part=(month==months?balance:payment-interest);balance-=principal_part;actual=interest+principal_part
        interest_total+=interest;principal_total+=principal_part;actual_total+=actual
        printf "%d,%.17g,%.17g,%.17g,%.17g,%s\n",month,interest,principal_part,balance,actual,(month==months?"final_balance_clear":"regular_payment") >> "outputs/payment-schedule.csv"
        printf "%s{\"month\":%d,\"interest\":%.17g,\"principal\":%.17g,\"balance\":%.17g}",(month>1?",":""),month,interest,principal_part,balance >> "result.json"
    }
    print "]}" >> "result.json"
    if((principal_total-principal)>1e-8*(1+principal) || (principal-principal_total)>1e-8*(1+principal) || balance!=0)fail("Principal schedule did not reconcile")
    print "opening_principal,monthly_rate,months,regular_payment,total_interest,total_actual_payments,ending_balance" > "outputs/loan-summary.csv"
    printf "%.17g,%.17g,%d,%.17g,%.17g,%.17g,%.17g\n",principal,rate,months,payment,interest_total,actual_total,balance >> "outputs/loan-summary.csv"
    printf "Unrounded reference loan schedule\nPrincipal repaid=%.17g; original principal=%.17g; ending balance=0\nRegular payment=%.17g; final actual payment=%.17g\nPolicy=%s; geometric discount factors used for positive-rate stability.\nNo currency-cent posting or transfer was performed.\n",principal_total,principal,payment,actual,(rate==0?"zero_interest_even_principal":"level_payment_final_balance_clear") > "outputs/principal-control.txt"
    printf "Loan schedule months=%d; ending balance=0\n",months
}
