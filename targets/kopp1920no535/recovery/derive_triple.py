from pathlib import Path as P
s=P('variable.cpp').read_text().replace('int gap;', 'int gap[3];')
s=s.replace('int pivot=5*k.gap;', '''int piv[3]={k.gap[0]*5,k.gap[1]*5,k.gap[2]*5};
  sort(piv,piv+3);
  int ins[3]={5,5,5};
  assert(add==15);
  int a1=piv[0],a2=piv[1]+5,a3=piv[2]+10;''')
s=s.replace('o<pivot?t[o]:(o<pivot+add?26:t[o-add])','o<a1?t[o]:o<a1+5?26:o<a2?t[o-5]:o<a2+5?26:o<a3?t[o-10]:o<a3+5?26:t[o-15]')
s=s.replace('k.gap=pick(steps);','for(int j=0;j<3;j++)k.gap[j]=pick(steps);')
s=s.replace('int op=pick(16)','int op=pick(18)')
s=s.replace('if(op>=13)p.gap=op==13?pick(steps):(p.gap+steps+pick(7)-3)%(steps);','''if(op>=13){
    int j=pick(3);p.gap[j]=op<=14?pick(steps):(p.gap[j]+steps+pick(9)-4)%steps;
   }''')
s=s.replace('5*best.gap<<endl','5*best.gap[0]<<","<<5*best.gap[1]<<","<<5*best.gap[2]<<endl')
P('triple.cpp').write_text(s)
