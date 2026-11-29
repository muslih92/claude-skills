---
name: localsend-transfer
description: Use when sharing files between the user's devices over the local network with LocalSend (no internet/cloud), setting it up, troubleshooting discovery, or scripting transfers via its REST protocol.
---

# LocalSend — AirDrop-like local file sharing

Sources: github.com/localsend/localsend (Apache-2.0, Flutter app; Windows, macOS, Linux, Android, iOS), github.com/localsend/protocol (v2 spec).
Files go device-to-device over the LAN with HTTPS; no account, no internet needed.

## Install
- Windows: `winget install LocalSend.LocalSend` · macOS: `brew install --cask localsend` or App Store · Linux: Flathub `org.localsend.localsend_app`, AppImage/deb from Releases · Android: Play Store/F-Droid · iOS: App Store.

## Use
1. Both devices on the same Wi‑Fi/LAN, app open.
2. Send tab → pick files/folder/text/clipboard → choose nearby device → receiver accepts.
3. Settings: device alias, save folder, Quick Save (auto-accept; only on trusted networks), PIN, encryption (HTTPS default).
- "Share via link": serves files at `https://<ip>:53317` for devices without the app (browser download).

## Troubleshooting discovery
- Same subnet required; guest/corporate Wi‑Fi with client isolation blocks it (e.g. office networks) → use phone hotspot.
- Allow port **53317 TCP+UDP** in firewall (Windows: allow LocalSend on Private network; set network profile to Private).
- Multicast group `224.0.0.167:53317`; if multicast is blocked, use manual send by IP (⊕ icon → enter receiver IP).
- VPN on either device often breaks discovery — pause it.

## Protocol v2 (for scripts/integrations)
Defaults: port 53317, HTTPS with self-signed cert (fingerprint = SHA-256 of cert), UDP multicast discovery 224.0.0.167.
- `GET  /api/localsend/v2/info` → alias, version, deviceModel, deviceType, fingerprint.
- `POST /api/localsend/v2/register` → announce device (HTTP fallback discovery).
- Upload (send to a device):
  1. `POST /api/localsend/v2/prepare-upload` body `{info:{alias,version:"2.1",deviceModel,deviceType,fingerprint,port:53317,protocol:"https",download:false}, files:{"<fileId>":{id,fileName,size,fileType,sha256?,preview?}}}` → returns `{sessionId, files:{fileId: token}}` (receiver must accept; 204 = nothing needed, 403 = rejected, 409 = blocked by other session).
  2. `POST /api/localsend/v2/upload?sessionId=..&fileId=..&token=..` with raw bytes body.
  3. `POST /api/localsend/v2/cancel?sessionId=..`.
- Download API (reverse, share-via-link): `POST /api/localsend/v2/prepare-download` then `GET /api/localsend/v2/download?sessionId=..&fileId=..`.
- Use `curl -k` (self-signed). Example info check: `curl -k https://192.168.1.20:53317/api/localsend/v2/info`.

## Safety
Only accept transfers from known devices; keep Quick Save off on public networks; don't use it to move confidential work files onto personal devices against company policy.
