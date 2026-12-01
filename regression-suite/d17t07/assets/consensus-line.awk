function abs(v){return v<0?-v:v}
BEGIN{FS=",";n=0;found=0}
{sub(/\r$/,"")}
FNR==NR{if($0!~/^[0-9]+([.][0-9]+)?([eE][-+]?[0-9]+)?$/)exit 2;threshold=$0+0;next}
FNR==1{if($0!="point_id,x,y")exit 2;next}
{if(NF!=3||$2!~/^-?[0-9]+([.][0-9]+)?([eE][-+]?[0-9]+)?$/||$3!~/^-?[0-9]+([.][0-9]+)?([eE][-+]?[0-9]+)?$/)exit 2;id[n]=$1;x[n]=$2;y[n]=$3;n++}
END{
 if(n<2||n>500)exit 2;
 for(i=0;i<n;i++)for(j=i+1;j<n;j++){
  a=y[j]-y[i];b=x[i]-x[j];c=(x[j]-x[i])*y[i]-(y[j]-y[i])*x[i];norm=sqrt(a*a+b*b);if(norm==0)continue;
  sign=a<0||(a==0&&b<0)?-1:1;a=sign*a/norm;b=sign*b/norm;c=sign*c/norm;count=0;residual=0;
  for(k=0;k<n;k++){d=abs(a*x[k]+b*y[k]+c);if(d<=threshold+1e-12){count++;residual+=d*d}}
  rounded=int(residual*1e12+0.5)/1e12;
  if(!found||count>bestcount||(count==bestcount&&rounded<bestres)){found=1;bestcount=count;bestres=rounded;ba=a;bb=b;bc=c;bi=i;bj=j}
 }
 if(!found)exit 2;
 printf "{\"line\":[%.12f,%.12f,%.12f],\"inlier_indices\":[",ba,bb,bc;sep="";
 print "source_row,point_id,distance,inlier" > "out/residual-ledger.csv";
 for(k=0;k<n;k++){d=abs(ba*x[k]+bb*y[k]+bc);inside=d<=threshold+1e-12;if(inside){printf "%s%d",sep,k;sep=","};printf "%d,%s,%.17g,%s\n",k,id[k],d,inside?"true":"false" >> "out/residual-ledger.csv"}
 print "]}";
 printf "%.12f x + %.12f y + %.12f = 0\n",ba,bb,bc > "out/line-model.txt";
 printf "# Consensus line review\n\nDefining rows: %d,%d\n\nInliers: %d/%d; threshold: %.17g local units\n\nReview outlier residuals before excluding observations. This deterministic pair search is not a confidence interval or randomized RANSAC.\n",bi,bj,bestcount,n,threshold > "out/line-fit-review.md";
}
