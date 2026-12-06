# Street Legends — Multiplayer Racing Prototype

A mobile-friendly browser-based 3D driving prototype hosted by Streamlit.

## Run locally
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Run `pip install -r requirements.txt`
4. Run `streamlit run app.py`

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository.
2. Upload `app.py`, `game.html`, `requirements.txt`, and `.streamlit/config.toml`.
3. Open https://share.streamlit.io/
4. Select the repository, branch, and `app.py`.
5. Deploy.

## Controls
- Desktop: WASD / arrow keys; Space for handbrake.
- Android: on-screen steering, brake, and gas buttons.
- Multiplayer: one player selects CREATE ROOM and shares the displayed Peer code. The other enters it and selects JOIN.

## Important limitations
- This is a starter prototype, not a finished AAA game or a CarX Street clone.
- Three.js and PeerJS are loaded from public CDNs, so the browser needs internet access.
- Multiplayer uses PeerJS/WebRTC signaling and requires both players to be online. Network restrictions may prevent peer connections.
- Streamlit is used as the hosting shell. For a production Android game with high-end graphics, physics, matchmaking, anti-cheat, and reliable multiplayer, build the game in Unity or Unreal Engine and publish it as an Android app.
