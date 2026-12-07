import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open(sys.argv[1])).astype(float)
m=a[...,3]>=128
m=nd.binary_fill_holes(m) if False else m
dt=nd.distance_transform_edt(m)
# skeleton via local ridge of dt
mx=nd.maximum_filter(dt,size=3)
ridge=(dt>=mx-0.5)&(dt>8)
ys,xs=np.where(ridge)
print('pixels',m.sum(),'bbox x',xs.min(),xs.max(),'y',np.where(m)[0].min(),np.where(m)[0].max())
print('dt max',dt.max(),'median ridge dt',np.median(dt[ridge]),'p10/p90',np.percentile(dt[ridge],[10,90]))
# ink bbox
yy,xx=np.where(m); print('ink bbox', xx.min(),xx.max()+1,yy.min(),yy.max()+1, 'W',xx.max()+1-xx.min(),'H',yy.max()+1-yy.min())
np.save(sys.argv[2],np.stack([xs,ys,dt[ys,xs]],1))
# area/length estimate of width
from scipy.ndimage import binary_erosion
perim=(m & ~binary_erosion(m)).sum()
print('area/(perim/2) width',m.sum()/(perim/2))
