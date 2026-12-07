import sys, json, numpy as np
from PIL import Image
a=np.array(Image.open(sys.argv[1])); m=a[...,3]>=128
r=np.load(sys.argv[2]); X,Y,D=r[:,0],r[:,1],r[:,2]
yy,xx=np.where(m)
def sel(c): return X[c],Y[c]
L={}
L['ink_top']=yy.min(); L['ink_bot']=yy.max()+1; L['ink_left']=xx.min(); L['ink_right']=xx.max()+1
L['c_top_y']=Y.min(); L['c_top_x']=X[Y<=Y.min()+0.5].mean()
L['c_bot_y']=Y.max(); L['c_bot_x']=X[Y>=Y.max()-0.5].mean()
c=Y<200; L['c_ul_x']=X[c].min(); L['c_ul_y']=Y[c][X[c]<=X[c].min()+0.5].mean()
c=Y>200; L['c_ll_x']=X[c].min(); L['c_ll_y']=Y[c][X[c]<=X[c].min()+0.5].mean()
c=(Y>120)&(Y<240); L['c_mid_x']=X[c].max(); L['c_mid_y']=Y[c][X[c]>=X[c].max()-0.5].mean()
c=(Y>220); L['c_br_x']=X[c].max(); L['c_br_y']=Y[c][X[c]>=X[c].max()-0.5].mean()
c=(Y<200); L['c_tr_x']=X[c].max(); L['c_tr_y']=Y[c][X[c]>=X[c].max()-0.5].mean()
# hook ends from ink caps
c=(xx>270)&(yy<200); L['ink_tophook_end']=yy[c].max()+1; L['tophook_x']=xx[c][yy[c]>=yy[c].max()-1].mean()
c=(xx>270)&(yy>200); L['ink_bothook_end']=yy[c].min(); L['bothook_x']=xx[c][yy[c]<=yy[c].min()+1].mean()
L['stroke_t']=2*np.median(D)+1
for k,v in L.items(): L[k]=float(v)
json.dump(L,open(sys.argv[3],'w'),indent=1); print(json.dumps(L,indent=1))
