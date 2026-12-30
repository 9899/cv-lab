from pathlib import Path
import csv, hashlib, io, sys, zipfile
import numpy as np
from PIL import Image
from pyproj import Transformer
import tifffile

classes = ['AnnualCrop','Forest','Residential','SeaLake']
seed = 42
out = Path('data')
(out/'images').mkdir(parents=True,exist_ok=True)
archive=Path(sys.argv[1])
with archive.open('rb') as f:
    assert hashlib.file_digest(f,'md5').hexdigest()=='e2ddcb955c32ff6ff3fa929111dabd9e'
transforms={}
with zipfile.ZipFile(archive) as z:
    candidates=[]
    for label in classes:
        paths=sorted(n for n in z.namelist() if n.startswith('EuroSAT_MS/'+label+'/') and n.endswith('.tif'))
        for name in paths:
            with tifffile.TiffFile(io.BytesIO(z.read(name))) as tif:
                geo=tif.geotiff_metadata
                crs=int(geo['ProjectedCSTypeGeoKey'])
                if crs not in transforms:
                    transforms[crs]=Transformer.from_crs(crs,3035,always_xy=True)
                x,y=geo['ModelTiepoint'][3:5]
                sx,sy=geo['ModelPixelScale'][:2]
                x,y=transforms[crs].transform(x+32*sx,y-32*sy)
                if min(x%25000,y%25000,25000-x%25000,25000-y%25000)<1500:
                    continue
                group=f'{int(x//25000)}_{int(y//25000)}'
                candidates.append((name,label,group,round(x,2),round(y,2)))
        print(label,len(paths),flush=True)
    rng=np.random.default_rng(seed)
    groups=rng.permutation(sorted(set(r[2] for r in candidates)))
    parts=dict(zip(groups,['train']*int(.66*len(groups))+['validation']*int(.17*len(groups))+['test']*len(groups)))
    rows=[]
    seen=set()
    for split,count in [('train',200),('validation',50),('test',50)]:
        for label in classes:
            items=[r for r in candidates if parts[r[2]]==split and r[1]==label]
            used=[]
            for idx in rng.permutation(len(items)):
                name,_,group,x,y=items[idx]
                if used.count(group) >= 5:continue
                bands=tifffile.imread(io.BytesIO(z.read(name)))
                rgb=np.clip(bands[:,:,[3,2,1]].astype(float)*255/3000,0,255).round().astype('uint8')
                key=hashlib.sha256(rgb.tobytes()).digest()
                if key in seen:continue
                used.append(group)
                seen.add(key)
                path=out/'images'/f'{len(rows):04d}.png'
                Image.fromarray(rgb).save(path)
                rows.append([path.as_posix(),label,group,split,x,y,name])
                if len(used)==count:break
            print(split,label,len(used),flush=True)
            assert len(used)==count
with (out/'split.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['path','label','group_id','split','x_m','y_m','source'])
    w.writerows(rows)
