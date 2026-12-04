#!/usr/bin/env python3
"""Generate a 30-second offline MØNO motion-graphics reel; no paid API needed."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, math, subprocess, tempfile, wave, random, argparse
from pathlib import Path

W,H,FPS,DURATION=270,480,12,30
FB='/usr/share/fonts/truetype/lato/Lato-Bold.ttf'
FR='/usr/share/fonts/truetype/lato/Lato-Regular.ttf'
random.seed(8)
FBT=ImageFont.truetype(FB,13); FST=ImageFont.truetype(FR,10)
STARS=[(random.randrange(W),random.randrange(H),random.choice([1,1,1,2]),random.random()*6.28) for _ in range(65)]

def background(scene):
    yy,xx=np.mgrid[0:H,0:W]; q=(yy/H)[...,None]
    a=np.array([5,9,22.])*(1-q)+np.array([13,23,42.])*q
    if scene in (4,5):
        g=np.exp(-(((xx-W*.72)/(W*.48))**2+((yy-H*.55)/(H*.5))**2)*2)*.7
        a=a*(1-g[...,None])+np.array([105,57,25.])[None,None,:]*g[...,None]
    else:
        g=np.exp(-(((xx-W*.48)/(W*.55))**2+((yy-H*.45)/(H*.55))**2)*2)*.35
        a=a*(1-g[...,None])+np.array([20,43,76.])[None,None,:]*g[...,None]
    v=np.clip(1-.42*(((xx-W/2)/(W*.8))**2+((yy-H/2)/(H*.8))**2),.48,1)
    return Image.fromarray(np.uint8(np.clip(a*v[...,None],0,255)),'RGB').convert('RGBA')

BGS=[background(i) for i in range(6)]

def mono(im,cx,cy,s=1,tilt=0,walk=0):
    d=ImageDraw.Draw(im,'RGBA'); r=28*s; top=cy+r*.82
    d.ellipse((cx-19*s,cy+88*s,cx+20*s,cy+95*s),fill=(0,0,0,90))
    d.line((cx,top+14*s,cx,top+66*s),fill=(231,229,218,255),width=max(2,int(4*s)))
    d.line((cx,top+25*s,cx-18*s,top+53*s),fill=(231,229,218,255),width=max(2,int(3*s)))
    d.line((cx,top+25*s,cx+18*s,top+52*s),fill=(231,229,218,255),width=max(2,int(3*s)))
    sw=walk*5*s
    d.line((cx,top+66*s,cx-8*s-sw,top+98*s),fill=(231,229,218,255),width=max(2,int(4*s)))
    d.line((cx,top+66*s,cx+8*s+sw,top+98*s),fill=(231,229,218,255),width=max(2,int(4*s)))
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(238,235,222,255))
    d.arc((cx-r+1,cy-r+1,cx+r-1,cy+r-1),-70,95,fill=(169,163,148,150),width=max(1,int(2*s)))
    d.ellipse((cx-r*.57,cy-r*.68,cx-r*.08,cy-r*.2),fill=(255,253,244,95))
    ey=cy+tilt*2; ex=r*.34; ew=r*.13; eh=r*.36
    for x in (cx-ex,cx+ex): d.ellipse((x-ew,ey-eh/2,x+ew,ey+eh/2),fill=(9,11,16,255))

def label(im,top,bottom=''):
    d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle((12,H-84,W-12,H-20),radius=9,fill=(3,8,17,205),outline=(215,164,92,145),width=1)
    b=d.textbbox((0,0),top,font=FBT); d.text(((W-(b[2]-b[0]))/2,H-76),top,font=FBT,fill=(248,246,238,255))
    if bottom:
        b=d.textbbox((0,0),bottom,font=FST); d.text(((W-(b[2]-b[0]))/2,H-53),bottom,font=FST,fill=(232,188,126,255))

def corridor(d):
    vx,vy=W*.52,H*.34
    for k in range(7):
        x=W*k/6; d.line((vx+(x-vx)*.1,vy,x,H*.92),fill=(115,146,181,48),width=1)
    for k in range(5):
        y=H*(.4+k*.1); d.line((8,y,W-8,y),fill=(130,149,173,22),width=1)

def frame(t):
    sc=min(5,int(t//5)); u=(t-sc*5)/5
    im=BGS[sc].copy(); d=ImageDraw.Draw(im,'RGBA')
    for x,y,r,p in STARS:
        yy=(y-int(t*5*(.3+r*.2)))%H; al=int(40+30*(.5+.5*math.sin(t*1.5+p)))
        d.ellipse((x-r,yy-r,x+r,yy+r),fill=(196,210,231,al))
    if sc==0:
        d.rounded_rectangle((29,64,241,358),radius=18,fill=(2,6,14,195),outline=(109,143,177,120),width=2)
        mono(im,W/2,224,1.05,tilt=.03)
        d.text((43,42),'THE MOMENT IS OVER.',font=FST,fill=(224,185,126,255))
        label(im,'STILL REPLAYING THAT','CONVERSATION?')
    elif sc==1:
        corridor(d); mono(im,W/2,185,.75,tilt=.03)
        for k in range(4):
            yy=130+k*42+math.sin(t*1.5+k)*4; xx=58+(k%2)*155
            d.rounded_rectangle((xx-26,yy-10,xx+26,yy+10),radius=8,outline=(200,211,228,85),width=1)
        label(im,"WISHING YOU'D SAID",'ONE DIFFERENT THING?')
    elif sc==2:
        cx,cy=W*.52,H*.43
        for k in range(16):
            a=k*math.tau/16+t*.22; rr=74+4*math.sin(t+k); x=cx+math.cos(a)*rr; y=cy+math.sin(a)*rr
            d.ellipse((x-2,y-2,x+2,y+2),fill=(246,190,115,220))
        mono(im,W/2,220,.67,tilt=.1*math.sin(t)); label(im,'YOUR MIND IS SEARCHING','FOR AN UNFINISHED ANSWER.')
    elif sc==3:
        corridor(d); mono(im,W/2,190,.74)
        for k in range(3):
            off=(k-1)*12
            d.rounded_rectangle((W/2-43+off,130-off,W/2+43+off,280-off),radius=38,outline=(210,170,113,80),width=1)
        label(im,'YOU REPLAY THE WORDS.','YOU SEARCH FOR CLUES.')
    elif sc==4:
        d.rounded_rectangle((168,78,246,365),radius=45,fill=(244,172,90,25),outline=(255,196,126,180),width=3)
        d.ellipse((173,160,241,230),fill=(255,178,91,34))
        mono(im,105,205,.7,tilt=-.1*u); label(im,"IT DOESN'T MEAN",'YOU DID SOMETHING WRONG.')
    else:
        d.ellipse((176,180,254,258),fill=(255,178,98,80))
        d.rectangle((0,320,W,H),fill=(7,15,28,185))
        for k in range(4): d.line((0,330+k*19,W,330+k*19),fill=(230,171,103,30),width=1)
        mono(im,W*.5,295,.43,walk=.5*math.sin(t*2)); label(im,'LEARN FROM IT.',"DON'T LIVE IN IT.")
    fade=min(1,u/.12,(1-u)/.12)
    if fade<1: im.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(255*(1-fade)))))
    return im.convert('RGB')

def soundtrack(path):
    sr=44100; n=sr*DURATION; t=np.arange(n)/sr; a=np.zeros(n)
    chords=[(110,164.81,220),(98,146.83,196),(87.31,130.81,174.61),(98,146.83,196)]
    for i,c in enumerate(chords):
        m=(t>=i*7.5)&(t<(i+1)*7.5); swell=.5+.5*np.sin(np.pi*np.clip((t-i*7.5)/7.5,0,1))
        pad=sum(np.sin(2*np.pi*f*t)*g for f,g in zip(c,[.035,.021,.014])); a+=pad*swell*m
    a+=np.sin(2*np.pi*52*t)**2*np.exp(-((np.mod(t,1.4))/.16)**2)*.04
    for st,f in [(2.5,659.25),(7.5,587.33),(12.5,523.25),(17.5,659.25),(22.5,783.99),(27,659.25)]:
        dt=np.maximum(0,t-st); env=np.exp(-dt*2)*(t>=st)*(t<st+2.6); a+=.055*np.sin(2*np.pi*f*dt)*env
    fade=np.minimum(1,t/1.5)*np.minimum(1,(DURATION-t)/2); a=np.tanh(a*2.4)*fade*.8
    pcm=np.int16(np.clip(np.stack((a,a*.985),axis=1),-1,1)*32767)
    with wave.open(str(path),'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(pcm.tobytes())

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',default='outputs/mono_reel_001_offline.mp4'); out=Path(ap.parse_args().output); out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); raw=td/'v.mp4'; wav=td/'a.wav'
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',str(raw)]
        p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        for i in range(FPS*DURATION):
            p.stdin.write(frame(i/FPS).tobytes())
            if i%120==0: print(f'{i}/{FPS*DURATION}',flush=True)
        p.stdin.close()
        if p.wait(): raise RuntimeError('video encode failed')
        soundtrack(wav)
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(raw),'-i',str(wav),'-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',str(out)],check=True)
    print(f'RENDERED {out} {out.stat().st_size} bytes')
if __name__=='__main__': main()
