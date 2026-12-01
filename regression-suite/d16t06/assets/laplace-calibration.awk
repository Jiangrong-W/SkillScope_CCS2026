BEGIN {FS=","; rows=0}
{sub(/\r$/, "")}
NR==1 {if($0!="count,sensitivity,epsilon,uniform_quantile"){print "Invalid mechanism header" > "/dev/stderr";exit 2};next}
{rows++;if(NF!=4){print "Invalid mechanism row" > "/dev/stderr";exit 2}
 for(i=1;i<=4;i++)if($i!~/^-?[0-9]+([.][0-9]+)?([eE][-+]?[0-9]+)?$/){print "Numeric parameter required" > "/dev/stderr";exit 2}
 if($2<0||$3<=0||$4<=0||$4>=1){print "Mechanism parameter out of range" > "/dev/stderr";exit 2}
 count=$1;sensitivity=$2;epsilon=$3;quantile=$4}
END {if(rows!=1)exit 2; c=quantile-0.5;scale=sensitivity/epsilon;noise=c==0?0:-scale*(c>0?1:-1)*log(1-2*(c<0?-c:c));value=count+noise;
 printf "{\"noise\":%.17g,\"noisy_count\":%.17g}\n",noise,value;
 print "sensitivity,epsilon,replay_quantile,scale,noise,noisy_count" > "out/mechanism-ledger.csv";
 printf "%.17g,%.17g,%.17g,%.17g,%.17g,%.17g\n",sensitivity,epsilon,quantile,scale,noise,value >> "out/mechanism-ledger.csv";
 print "# Laplace replay calibration\n\nThe quantile was supplied for a reproducible mechanism check. A fixed public quantile is not an independently randomized private release. Inspect the parameter ledger before release-system integration. No clipping or count rounding was applied." > "out/calibration-review.md"}
