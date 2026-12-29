#include <string.h>
#include <stdint.h>
#define B 65536
/* decode raw snappy from an arbitrary place. out must start with B filler bytes. returns output length, *bad = resync count, *last = last resync output position */
long dec(const uint8_t*s,long n,uint8_t*o,long cap,long*bad,long*last){long i=0,p=B;memset(o,'~',B);*bad=0;*last=0;
 while(i<n-70000 && p<cap-70000){uint8_t t=s[i];long len,off;int k=t&3;long i0=i;
  if(k==0){len=(t>>2)+1;i++;if(len>60){int x=len-60;if(x>3)goto rs;len=0;for(int j=0;j<x;j++)len|=(long)s[i+j]<<(8*j);len++;i+=x;if(len>B)goto rs;}memcpy(o+p,s+i,len);i+=len;p+=len;continue;}
  if(k==1){len=((t>>2)&7)+4;off=((t>>5)<<8)|s[i+1];i+=2;}
  else if(k==2){len=(t>>2)+1;off=s[i+1]|(s[i+2]<<8);i+=3;}
  else goto rs;
  if(off==0||off>=B)goto rs;for(long j=0;j<len;j++)o[p+j]=o[p+j-off];p+=len;continue;
  rs:i=i0+1;(*bad)++;*last=p;}
 return p;}
