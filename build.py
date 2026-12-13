#!/usr/bin/env python3
"""
REBUILD THE GAME after you add / change sounds or streamers:     python3 build.py     (Windows: double-click build.bat)

  sounds/ghost, sounds/caught        global clips (ghost lines, game-over)
  characters/<id>/                               ONE FOLDER PER PLAYABLE STREAMER (sold in the shop)
        character.json   {"name":"CR7 HORAA","price":0,"accent":"#ffd23f","order":1}
        outfits/<id>/    outfit.json + front.png + look.json (an outfit only this streamer can wear; sold in the shop's OUTFITS tab)
        images/          face.jpg (badge photo), head.png (glued on the 3D head), front.png (home-screen cut-out) - all optional
        model/look.json  3D look: colours, hairStyle (bun|short|long|cap), outfit (jacket|tee), scale
        voice/*.mp3      replies 1-2 s after the ghost speaks
        power/*.mp3      shouts when he grabs a power-up
  legal/privacy.txt, legal/terms.txt   the Privacy Policy and Terms (shown in the game AND written to privacy.html / terms.html)
  -> writes index.html (the whole game in ONE file), game/assets/*.js, and copies the game into android/
Needs Python 3. ffmpeg is optional (shrinks big / non-mp3 clips).
"""
import os,json,base64,subprocess,tempfile,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); SND=os.path.join(HERE,'sounds'); CHR=os.path.join(HERE,'characters'); GAME=os.path.join(HERE,'game'); AS=os.path.join(GAME,'assets')
EXT=('.mp3','.wav','.ogg','.m4a','.aac','.flac','.opus'); IMGX=('.png','.jpg','.jpeg','.webp')
HAVE=bool(shutil.which('ffmpeg') and shutil.which('ffprobe'))
def probe(f):
    o=subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name,channels,bit_rate','-of','json',f],capture_output=True,text=True).stdout
    s=json.loads(o)['streams'][0]; return s['codec_name'],int(s['channels']),int(s.get('bit_rate') or 0)
audio={};total=0
def add_folder(prefix,d,br):
    global total
    if not os.path.isdir(d): return 0
    n=0
    for fn in sorted(os.listdir(d)):
        if not fn.lower().endswith(EXT): continue
        f=os.path.join(d,fn); name=os.path.splitext(fn)[0].lower().replace(' ','-'); raw=True
        if HAVE:
            codec,ch,bps=probe(f)
            if not(codec=='mp3' and ch==1 and 0<bps<=96000):
                t=tempfile.mktemp(suffix='.mp3'); subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ac','1','-ar','32000','-b:a',f'{br}k',t],check=True)
                data=open(t,'rb').read(); os.remove(t); raw=False
        if raw: data=open(f,'rb').read()
        mime='audio/mpeg' if (fn.lower().endswith('.mp3') or not raw) else 'audio/'+fn.rsplit('.',1)[1].lower()
        audio[f'{prefix}/{name}']=f'data:{mime};base64,'+base64.b64encode(data).decode(); total+=len(data); n+=1
    print(f'  {prefix}: {n} clip(s)'); return n
for cat,br in {'ghost':56,'caught':56}.items(): add_folder(cat,os.path.join(SND,cat),br)
def img(d,names):
    for n in names:
        for e in IMGX:
          for base in (os.path.join(d,'images'),d):
            f=os.path.join(base,n+e)
            if os.path.exists(f):
                m={'.png':'png','.jpg':'jpeg','.jpeg':'jpeg','.webp':'webp'}[e]
                return f'data:image/{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
    return None
chars=[]
if os.path.isdir(CHR):
    for cid in sorted(os.listdir(CHR)):
        d=os.path.join(CHR,cid)
        if not os.path.isdir(d): continue
        cj=os.path.join(d,'character.json'); c=json.load(open(cj,encoding='utf8')) if os.path.exists(cj) else {}
        c.update(id=cid); c.setdefault('name',cid.upper()); c.setdefault('price',0); c.setdefault('accent','#ffd23f'); c.setdefault('order',99)
        lj=os.path.join(d,'model','look.json')
        if os.path.exists(lj): c['look']=json.load(open(lj,encoding='utf8'))
        c['face']=img(d,['face']); c['head']=img(d,['head']); c['front']=img(d,['front'])
        od=os.path.join(d,'outfits'); outs=[]
        if os.path.isdir(od):
            for oid in sorted(os.listdir(od)):
                o=os.path.join(od,oid)
                if not os.path.isdir(o): continue
                oj=os.path.join(o,'outfit.json'); oc=json.load(open(oj,encoding='utf8')) if os.path.exists(oj) else {}
                oc.update(id=oid); oc.setdefault('name',oid.replace('-',' ').upper()); oc.setdefault('price',0); oc.setdefault('order',99)
                lj2=os.path.join(o,'look.json')
                if os.path.exists(lj2): oc['look']=json.load(open(lj2,encoding='utf8'))
                oc['front']=img(o,['front']); oc['torso_front']=img(o,['torso_front']); oc['torso_back']=img(o,['torso_back']); outs.append(oc)
        outs.sort(key=lambda x:(x['order'],x['id'])); c['outfits']=outs
        print(f' character {cid} ({c["name"]}, {c["price"]} coins):'); add_folder(f'char/{cid}/voice',os.path.join(d,'voice'),56); add_folder(f'char/{cid}/power',os.path.join(d,'power'),56); add_folder(f'char/{cid}/fun',os.path.join(d,'fun'),80)
        chars.append(c)
chars.sort(key=lambda c:(c['order'],c['id']))
os.makedirs(AS,exist_ok=True)
# --- legal pages: legal/privacy.txt + legal/terms.txt -> in-game pages AND standalone privacy.html / terms.html
import html as _h
legal={}
for k in ('privacy','terms'):
    f=os.path.join(HERE,'legal',k+'.txt'); legal[k]=open(f,encoding='utf8').read() if os.path.exists(f) else ''
open(os.path.join(AS,'legal-data.js'),'w',encoding='utf8').write('window.GAME_LEGAL='+json.dumps(legal)+';')
def legal_html(txt):
    out=[];lines=txt.strip().split('\n')
    out.append('<h1>'+_h.escape(lines[0])+'</h1>')
    for l in lines[1:]:
        if l.startswith('# '): out.append('<h2>'+_h.escape(l[2:])+'</h2>')
        elif l.strip(): out.append('<p>'+_h.escape(l).replace('https://ankitkhanal7.com.np','<a href="https://ankitkhanal7.com.np">ankitkhanal7.com.np</a>')+'</p>')
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+_h.escape(lines[0])+' - Nepali Streamer Runs</title><style>body{font:16px/1.6 system-ui,sans-serif;max-width:760px;margin:0 auto;padding:24px;background:#0f1424;color:#e9ecf5}h1{color:#ffd23f}h2{color:#8fe6ff;margin-top:1.6em}a{color:#ffd23f}</style></head><body>'+''.join(out)+'<p><a href="index.html">&larr; Back to the game</a></p></body></html>'
for k,name in (('privacy','privacy.html'),('terms','terms.html')):
    if legal[k]: open(os.path.join(HERE,name),'w',encoding='utf8').write(legal_html(legal[k]))
open(os.path.join(AS,'audio-data.js'),'w').write('window.GAME_AUDIO='+json.dumps(audio)+';')
open(os.path.join(AS,'characters-data.js'),'w').write('window.GAME_CHARS='+json.dumps(chars)+';')
print(f'{len(audio)} clips ({total//1024} KB), {len(chars)} characters')
# --- single-file website
s=open(os.path.join(GAME,'index.html'),encoding='utf8').read()
for js in ['audio-data.js','characters-data.js','legal-data.js']:
    tag=f'<script src="assets/{js}"></script>'; assert tag in s,tag
    s=s.replace(tag,'<script>'+open(os.path.join(AS,js)).read()+'</script>')
imgs={}
for n in ['hero_front','ghost_front','hero_face','ghost_face','hero_head','ghost_head','creator_face','ad_site']:
    e='jpg' if (n.endswith('face') or n=='ad_site') else 'png'
    imgs[n]='data:image/%s;base64,%s'%('jpeg' if e=='jpg' else 'png',base64.b64encode(open(os.path.join(AS,f'{n}.{e}'),'rb').read()).decode())
old="i.src='assets/'+n+((n.endsWith('face')||n==='ad_site')?'.jpg':'.png');"; assert old in s
s=s.replace(old,"i.src=EMB[n];").replace("['hero_front','ghost_front'","const EMB="+json.dumps(imgs)+";\n['hero_front','ghost_front'",1)
open(os.path.join(HERE,'index.html'),'w',encoding='utf8').write(s)
print('wrote index.html  (the whole game: upload this ONE file, or double-click it)')
A=os.path.join(HERE,'android','app','src','main','assets')
if os.path.isdir(os.path.join(HERE,'android')):
    shutil.rmtree(A,ignore_errors=True); os.makedirs(A)
    shutil.copy(os.path.join(GAME,'index.html'),A)
    for _n in ('privacy.html','terms.html'):
        if os.path.exists(os.path.join(HERE,_n)): shutil.copy(os.path.join(HERE,_n),A)
    shutil.copytree(AS,os.path.join(A,'assets'))
    print('copied the game into android/app/src/main/assets  (raise versionCode in android/app/build.gradle before building an update)')
