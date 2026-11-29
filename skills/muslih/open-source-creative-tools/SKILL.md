---
name: "open-source-creative-tools"
description: "Use when automating or setting up OBS Studio (recording/streaming via obs-websocket), GIMP or Krita (batch image edits, scripting), or Jellyfin (self-hosted media server API)."
---

# OBS Studio · GIMP · Krita · Jellyfin

Sources (all open source): github.com/obsproject/obs-studio (GPL-2.0), github.com/obsproject/obs-websocket, gitlab.gnome.org/GNOME/gimp (GitHub mirror GNOME/gimp, GPL-3.0), invent.kde.org/graphics/krita (mirror KDE/krita, GPL-3.0), github.com/jellyfin/jellyfin (GPL-2.0).
These are desktop/server apps: run commands on the user's machine (device bash / Desktop Commander), not in the cloud workspace.

## OBS Studio — recording & live streaming
Install: obsproject.com, `winget install OBSProject.OBSStudio`, `brew install --cask obs`, Flatpak `com.obsproject.Studio`.
CLI launch flags: `obs --startrecording --minimize-to-tray --scene "Main" --profile "Work" --collection "Default"`, also `--startstreaming`, `--startvirtualcam`, `--portable`.
Remote control: obs-websocket v5 is built in (OBS 28+): Tools → WebSocket Server Settings → enable, port 4455, set password (user enters it; never ask in chat).
```python
# pip install obsws-python
import obsws_python as obs
cl = obs.ReqClient(host='localhost', port=4455, password=PASSWORD)
cl.set_current_program_scene('Main')
cl.start_record(); ...; cl.stop_record()
print(cl.get_record_status().output_active)
```
Other requests: StartStream/StopStream, SetInputSettings (change text/source), SaveReplayBuffer, GetSceneList, SetInputMute.
Tips: record MKV (crash-safe) then Remux to MP4; encoder NVENC/QSV/Apple VT if available; 1080p30, CBR 6000 kbps for streaming; Arabic text sources need an Arabic font.

## GIMP 3 — photo editing, batch processing
Install: gimp.org, `winget install GIMP.GIMP.3`, `brew install --cask gimp`, Flatpak `org.gimp.GIMP`.
Batch (headless):
```bash
gimp-console-3.0 -i --batch-interpreter=python-fu-eval -b - <<'EOF'
from gi.repository import Gimp, Gio
import glob
for p in glob.glob('/path/in/*.jpg'):
    img = Gimp.file_load(Gimp.RunMode.NONINTERACTIVE, Gio.File.new_for_path(p))
    img.scale(1080, int(img.get_height()*1080/img.get_width()))
    Gimp.file_save(Gimp.RunMode.NONINTERACTIVE, img, Gio.File.new_for_path(p.replace('/in/','/out/')), None)
    img.delete()
EOF
```
For simple resize/convert jobs, prefer ImageMagick or Python Pillow (faster, no GUI). Plug-ins go in `~/.config/GIMP/3.0/plug-ins/<name>/<name>.py` (executable).

## Krita — digital painting & illustration
Install: krita.org, `winget install KDE.Krita`, `brew install --cask krita`, Flatpak `org.kde.krita`.
CLI export: `krita input.kra --export --export-filename output.png` ; animation: `--export-sequence`.
Python scripting: Tools → Scripts → Scripter, or plugins in `pykrita/`:
```python
from krita import Krita
app = Krita.instance()
doc = app.openDocument('/path/art.kra')
doc.setBatchmode(True)
doc.exportImage('/path/art.png', InfoObject())
doc.close()
```

## Jellyfin — self-hosted media server (own media only)
Install (Docker):
```bash
docker run -d --name jellyfin -p 8096:8096 \
  -v /srv/jellyfin/config:/config -v /srv/jellyfin/cache:/cache \
  -v /srv/media:/media:ro --restart unless-stopped jellyfin/jellyfin:latest
```
Then open http://SERVER:8096 for the setup wizard. Libraries: Movies/Shows/Music folders with naming like `Movies/Title (2020)/Title (2020).mkv`. Hardware transcoding: pass `/dev/dri` (Intel/AMD) or NVIDIA runtime.
API: create key in Dashboard → API Keys (user creates it), header `Authorization: MediaBrowser Token="<key>"`:
```bash
curl -H "Authorization: MediaBrowser Token=\"$JF_KEY\"" http://SERVER:8096/Library/Refresh -X POST
curl -H "Authorization: MediaBrowser Token=\"$JF_KEY\"" "http://SERVER:8096/Items?Recursive=true&IncludeItemTypes=Movie&Limit=20"
```
Security: put behind a reverse proxy with HTTPS (Caddy/Nginx) before exposing to the internet; don't open 8096 publicly.

## Legal note
All five are legal open-source software (GPL/MPL/Unlicense). Use them with content the user owns or has rights to.