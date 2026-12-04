#!/usr/bin/env python3
"""Assemble approved MØNO scene media into a real MP4 with FFmpeg."""
from __future__ import annotations
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path
from typing import Any

def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, check=True, text=True, capture_output=True)

def asset(value: str | None, base: Path) -> Path | None:
    if not value: return None
    p=Path(value); p=(base/p if not p.is_absolute() else p).resolve()
    if not p.is_file(): raise FileNotFoundError(f"Missing media asset: {p}")
    return p

def esc(p: Path) -> str:
    return str(p.resolve()).replace("\\","\\\\").replace(":","\\:").replace("'","\\'")

def render(manifest: Path, output: Path) -> None:
    manifest=manifest.resolve(); data: dict[str,Any]=json.loads(manifest.read_text(encoding="utf-8"))
    base=manifest.parent; w=int(data.get("width",1080)); h=int(data.get("height",1920)); fps=int(data.get("fps",30))
    if w<360 or h<360 or w%2 or h%2 or fps not in (24,25,30,50,60): raise ValueError("Invalid output dimensions or FPS.")
    scenes=data.get("scenes",[])
    if not scenes: raise ValueError("No scenes found in manifest.")
    output=output.resolve(); output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="nova-mono-") as td:
        tmp=Path(td); parts=[]; total=0.0
        for n,s in enumerate(scenes,1):
            src=asset(s.get("file"),base); dur=float(s.get("duration",4)); kind=s.get("type","video")
            if dur<0.5 or dur>60 or kind not in ("image","video"): raise ValueError(f"Invalid scene {n}.")
            part=tmp/f"part{n:02}.mp4"; scale=f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1"
            if kind=="image":
                vf=scale+f",zoompan=z='min(zoom+0.0006,1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={fps},format=yuv420p"
                cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-loop","1","-framerate",str(fps),"-i",str(src),"-t",str(dur),"-vf",vf,"-an","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",str(part)]
            else:
                vf=scale+f",fps={fps},trim=duration={dur},setpts=PTS-STARTPTS,format=yuv420p"
                cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-i",str(src),"-t",str(dur),"-vf",vf,"-an","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",str(part)]
            run(cmd); parts.append(part); total+=dur; print(f"Prepared scene {n}/{len(scenes)}: {src.name}")
        concat=tmp/"concat.txt"; concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts),encoding="utf-8")
        silent=tmp/"picture.mp4"; run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(silent)])
        aud=data.get("audio",{}); voice=asset(aud.get("voice"),base); music=asset(aud.get("music"),base); subs=asset(data.get("subtitles"),base)
        cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-i",str(silent)]
        if voice: cmd+=["-i",str(voice)]
        if music: cmd+=["-stream_loop","-1","-i",str(music)]
        filters=[]; labels=[]; idx=1
        if voice: filters.append(f"[{idx}:a]aresample=48000,apad,volume=1.0[v]"); labels.append("[v]"); idx+=1
        if music:
            vol=float(aud.get("music_volume",0.10))
            if not 0<=vol<=1: raise ValueError("music_volume must be between 0 and 1.")
            filters.append(f"[{idx}:a]aresample=48000,apad,volume={vol}[m]"); labels.append("[m]")
        amap=""
        if len(labels)==2: filters.append(labels[0]+labels[1]+"amix=inputs=2:duration=longest:dropout_transition=2,alimiter=limit=0.95[aout]"); amap="[aout]"
        elif labels: filters.append(labels[0]+"alimiter=limit=0.95[aout]"); amap="[aout]"
        if filters: cmd+=["-filter_complex",";".join(filters)]
        if subs: cmd+=["-vf",f"subtitles='{esc(subs)}'"]
        cmd+=["-map","0:v:0"]
        if amap: cmd+=["-map",amap]
        cmd+=["-t",f"{total:.3f}","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p"]
        cmd+=(["-c:a","aac","-b:a","192k","-ar","48000"] if amap else ["-an"])
        cmd+=["-movflags","+faststart",str(output)]; run(cmd)
    probe=run(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_name,width,height","-of","json",str(output)])
    print(json.dumps({"status":"rendered","output":str(output),"expected_duration":round(total,2),"probe":json.loads(probe.stdout)},ensure_ascii=False,indent=2))

def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument("--manifest",required=True); ap.add_argument("--output",default="outputs/mono-reel.mp4"); a=ap.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"): print("FFmpeg and ffprobe are required.",file=sys.stderr); return 2
    try: render(Path(a.manifest),Path(a.output)); return 0
    except (ValueError,FileNotFoundError,json.JSONDecodeError,subprocess.CalledProcessError) as e:
        print(f"Render failed: {e}",file=sys.stderr)
        if isinstance(e,subprocess.CalledProcessError) and e.stderr: print(e.stderr[-2500:],file=sys.stderr)
        return 1
if __name__=="__main__": raise SystemExit(main())
