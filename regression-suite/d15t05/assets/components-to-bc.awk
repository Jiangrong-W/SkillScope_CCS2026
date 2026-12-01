NF!=4 {print "Invalid component count" > "/dev/stderr";exit 2}
{for(i=1;i<=4;i++)if($i!~/^[0-9]+$/){print "Decimal integers required" > "/dev/stderr";exit 2}
 if($1==0){print "Positive modulus required" > "/dev/stderr";exit 2}
 print "n=" $1 ";e=" $2 ";d=" $3 ";s=" $4 ";v=m(s,e,n);v;v==d"}
