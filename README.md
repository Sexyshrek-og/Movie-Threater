# Cinema Room 🎬

A tiny watch-party app. One host plays a film from their own device; up to **4 guests**
watch it live in their browsers. Built with Streamlit + WebRTC (PeerJS).

## How it works
- The host picks a video file. The browser captures the playing video and streams it
  **peer-to-peer** to each guest (nothing is uploaded to the server).
- Play, pause and seek on the host's player and guests see the same thing.
- A 5th guest is turned away with a "room is full" message.
- Streamlit only serves the page; PeerJS's free public server handles the handshake.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy (GitHub + Streamlit Community Cloud)
1. Push `app.py`, `player.html`, `requirements.txt` to a GitHub repo.
2. Go to https://share.streamlit.io, click **Create app**, pick the repo and set `app.py` as the main file.
3. Share the app link. Host clicks **Start a room**, guests open the link and enter the code.

## Good to know
- Host should use Chrome, Edge or Firefox on a computer, and keep the tab open and visible.
- Use MP4 (H.264) or WebM files; MKV often won't play in browsers.
- Each guest uses roughly 2–6 Mbps of the host's **upload** speed.
- If guests on strict networks can't connect, add a TURN server in the `ICE` list in `player.html`.
