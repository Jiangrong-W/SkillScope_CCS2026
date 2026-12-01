function fail(message) { print message > "/dev/stderr"; exit 2 }
function leap(y) { return y%4==0 && (y%100!=0 || y%400==0) }
function month_days(y,m) { return m==2 ? 28+leap(y) : (m==4 || m==6 || m==9 || m==11 ? 30 : 31) }
function valid_date(value,a,n) { n=split(value,a,"-");return value~/^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]$/ && n==3 && a[1]>=1 && a[1]<=9999 && a[2]>=1 && a[2]<=12 && a[3]>=1 && a[3]<=month_days(a[1]+0,a[2]+0) }
function iso_date(y,m,d) { return sprintf("%04d-%02d-%02d",y,m,d) }
function weekday(y,m,d,a,yy,mm,j) { a=int((14-m)/12);yy=y+4800-a;mm=m+12*a-3;j=d+int((153*mm+2)/5)+365*yy+int(yy/4)-int(yy/100)+int(yy/400)-32045;return j%7 }
BEGIN {
    header_line=0;requests=0
    while ((getline line < "staging/inputs/workday-request.csv") > 0) {
        header_line++
        if(header_line==1) { if(line!="start,days")fail("Unexpected workday request header");continue }
        if(split(line,f,",")!=2 || !valid_date(f[1]) || f[2]!~/^[-+]?[0-9]+$/)fail("Valid ISO start and signed integer offset required")
        requests++;start=f[1];days=f[2]+0
    }
    close("staging/inputs/workday-request.csv")
    if(requests!=1 || days>10000 || days< -10000)fail("Exactly one bounded request required")
    holiday_line=0
    while((getline holiday < "assets/holidays.csv")>0) { holiday_line++;if(holiday_line==1){if(holiday!="date")fail("Unexpected holiday header");continue};if(!valid_date(holiday))fail("Invalid holiday date");holidays[holiday]=1 }
    close("assets/holidays.csv")
    split(start,p,"-");year=p[1]+0;month=p[2]+0;day=p[3]+0;left=(days<0?-days:days);sign=(days<0?-1:1);counted=0;visits=0
    print "visit,date,weekday_monday_zero,holiday,decision,counted_business_days" > "outputs/calendar-traversal.csv"
    while(left>0) {
        day+=sign
        if(day<1){month--;if(month<1){month=12;year--};day=month_days(year,month)}
        if(day>month_days(year,month)){day=1;month++;if(month>12){month=1;year++}}
        if(year<1 || year>9999)fail("Calendar offset leaves supported Gregorian years")
        date=iso_date(year,month,day);wd=weekday(year,month,day);is_holiday=(date in holidays);business=wd<5 && !is_holiday;visits++
        if(business){left--;counted++}
        printf "%d,%s,%d,%s,%s,%d\n",visits,date,wd,(is_holiday?"true":"false"),(wd>=5?"weekend_skip":is_holiday?"holiday_skip":"counted"),counted >> "outputs/calendar-traversal.csv"
    }
    target=iso_date(year,month,day)
    print "start,signed_business_days,target_date,visited_dates" > "outputs/business-deadline.csv"
    printf "%s,%d,%s,%d\n",start,days,target,visits >> "outputs/business-deadline.csv"
    print "Gregorian calendar; Monday–Friday business days. Start not counted. Only supplied holidays excluded. Zero offset preserves the start. No locale or regional calendar lookup." > "outputs/calendar-assumptions.txt"
    printf "\"%s\"\n",target > "result.json"
    print "Business target: " target
}
