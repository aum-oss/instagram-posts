import subprocess,os
C='/home/claude/fla/clips/'; O='/home/claude/fla/seg/'
SEG=[(0,4.055,'A',0,3.0,None),(4.055,6.055,'A',2.4,3.0,None),(6.055,9.5,'C',11.0,15.0,None),
(9.5,14.2,'A',3.05,6.5,'crop=700:1244:0:50'),(14.2,19.1,'A',6.55,9.5,None),(19.1,24.9,'A',9.55,12.5,None),(24.9,27.3,'A',12.55,15.0,None),
(27.3,31.9,'B',0,3,None),(31.9,33.55,'B',3.5,5.15,None),(33.55,37.5,'B',6.05,9,None),(37.5,41.9,'B',9.05,12,None),(41.9,48.7,'B',12.05,15.05,None),
(48.7,53.9,'C',0,3.45,None),(53.9,60.1,'C',3.55,8,None),(60.1,62.9,'C',8.05,11,None),(62.9,67.7,'A',0,3.0,None),(67.7,74.75,'C',11.05,15.05,None)]
L=[];AL=[]
for i,(t0,t1,c,s0,s1,cr) in enumerate(SEG):
    d=t1-t0;k=d/(s1-s0);src=C+(c+'48f.mp4' if c=='A' else c+'48.mp4')
    vf=(cr+',' if cr else '')+f'setpts=(PTS-STARTPTS)*{k:.5f},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=saturation=0.85'
    out=O+f'v{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s0),'-t',str(s1-s0+0.2),'-i',src,'-vf',vf,'-t',f'{d:.3f}','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30',out+'.tmp.mp4'],check=True)
    os.replace(out+'.tmp.mp4',out); L.append(out)
    tempo=1/k; ch=[]
    while tempo<0.5: ch.append('atempo=0.5'); tempo/=0.5
    ch.append(f'atempo={tempo:.4f}')
    aout=O+f'a{i:02d}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s0),'-t',str(s1-s0),'-i',C+c+'.mp4','-vn','-af',','.join(ch)+f',apad,atrim=0:{d:.3f},afade=t=in:d=0.08,afade=t=out:st={d-0.1:.3f}:d=0.1','-ar','48000','-ac','2',aout],check=True)
    AL.append(aout)
open(O+'v.txt','w').write(''.join(f"file '{x}'\n" for x in L)); open(O+'a.txt','w').write(''.join(f"file '{x}'\n" for x in AL))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'v.txt','-c','copy',O+'bg.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'a.txt',O+'amb.wav'],check=True)
