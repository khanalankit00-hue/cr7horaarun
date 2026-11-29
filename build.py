#!/usr/bin/env python3
"""
ONE command to rebuild the game after you add sounds:      python3 build.py      (Windows: python build.py)

 1. scans sounds/ghost, sounds/character, sounds/fun, sounds/caught, sounds/power
 2. embeds every clip into game/assets/audio-data.js
 3. writes   CR7_Horaa_RUNS.html   (single file - double-click to play on PC)
 4. copies the game into android/app/src/main/assets  (for the APK build)
Needs Python 3. ffmpeg is optional (used to shrink big / non-mp3 clips).
"""
import os,json,base64,subprocess,tempfile,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); SND=os.path.join(HERE,'sounds'); GAME=os.path.join(HERE,'game')
CATS={'ghost':56,'character':56,'fun':80,'caught':56,'power':56}     # folder -> bitrate if it has to be re-encoded
EXT=('.mp3','.wav','.ogg','.m4a','.aac','.flac','.opus')
HAVE=bool(shutil.which('ffmpeg') and shutil.which('ffprobe'))
def probe(f):
    o=subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name,channels,bit_rate','-of','json',f],capture_output=True,text=True).stdout
    s=json.loads(o)['streams'][0]; return s['codec_name'],int(s['channels']),int(s.get('bit_rate') or 0)
out={};total=0
for cat,br in CATS.items():
    d=os.path.join(SND,cat); os.makedirs(d,exist_ok=True)
    for fn in sorted(os.listdir(d)):
        if not fn.lower().endswith(EXT): continue
        f=os.path.join(d,fn); name=os.path.splitext(fn)[0].lower().replace(' ','-')
        raw=True
        if HAVE:
            codec,ch,bps=probe(f)
            if not(codec=='mp3' and ch==1 and 0<bps<=96000):
                t=tempfile.mktemp(suffix='.mp3'); subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ac','1','-ar','32000','-b:a',f'{br}k',t],check=True)
                data=open(t,'rb').read(); os.remove(t); raw=False
        if raw: data=open(f,'rb').read()
        mime='audio/mpeg' if fn.lower().endswith('.mp3') or not raw else 'audio/'+fn.rsplit('.',1)[1].lower()
        out[f'{cat}/{name}']=f'data:{mime};base64,'+base64.b64encode(data).decode(); total+=len(data)
        print(f'  {cat}/{name}: {len(data)//1024} KB')
if not HAVE: print('  (ffmpeg not found: clips embedded as they are - prefer small mp3 files)')
js=os.path.join(GAME,'assets','audio-data.js'); open(js,'w').write('window.GAME_AUDIO='+json.dumps(out)+';')
print(f'{len(out)} clips, {total//1024} KB')
# single-file game
s=open(os.path.join(GAME,'index.html'),encoding='utf8').read()
s=s.replace('<script src="assets/audio-data.js"></script>','<script>'+open(js).read()+'</script>')
imgs={}
for n in ['hero_front','ghost_front','hero_face','ghost_face','hero_head','ghost_head']:
    e='jpg' if n.endswith('face') else 'png'
    imgs[n]='data:image/%s;base64,%s'%('jpeg' if e=='jpg' else 'png',base64.b64encode(open(os.path.join(GAME,'assets',f'{n}.{e}'),'rb').read()).decode())
old="i.src='assets/'+n+(n.endsWith('face')?'.jpg':'.png');"; assert old in s
s=s.replace(old,"i.src=EMB[n];").replace("['hero_front','ghost_front'","const EMB="+json.dumps(imgs)+";\n['hero_front','ghost_front'",1)
open(os.path.join(HERE,'CR7_Horaa_RUNS.html'),'w',encoding='utf8').write(s)
print('wrote CR7_Horaa_RUNS.html  (double-click it to play)')
# android project
A=os.path.join(HERE,'android','app','src','main','assets')
if os.path.isdir(os.path.join(HERE,'android')):
    shutil.rmtree(A,ignore_errors=True); os.makedirs(A)
    shutil.copy(os.path.join(GAME,'index.html'),A); shutil.copytree(os.path.join(GAME,'assets'),os.path.join(A,'assets'))
    print('updated android/app/src/main/assets  (raise versionCode in android/app/build.gradle before building an update)')
