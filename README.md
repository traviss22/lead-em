# Lead ’Em

**Aim with your phone. Hunt on the big screen.**

Lead ’Em is a free hunting game that runs in a web browser on your computer or TV. Players use their own phones as the controller: tilt to aim, tap to shoot. There's no app to install and nothing to plug in. Scan the code on the screen and you're hunting.

![Lead ’Em poster](media/poster.jpg)


https://github.com/user-attachments/assets/8ff981dd-ad3f-4815-b407-2e91e686f77e


## The hunts

| Hunt | Weapon |
|---|---|
| Ducks: flooded timber | Shotgun |
| Doves: sunflower field | Shotgun |
| Pheasant: walk-up flush | Shotgun |
| Turkey: call him in | Shotgun + calling |
| Deer: shaky scope, buck fever, and a rare 14-point monster buck | Crossbow or rifle |
| Clays | Shotgun |
| Retriever: arcade mode | Shotgun |
| Quick Draw: sign shooting | Shotgun |

Up to 4 phones can play at once (party mode). Every phone also has a pause button and a "back to menu" button.

![The hunts](media/hunts.jpg)

## Play it

1. Open the game on a computer that's hooked to a TV or big monitor: **https://travissenter.com/games/hunt/**
2. Point your phone camera at the code on the screen and open the link.
3. Tap **Start**. Tilt the phone to aim, tap to shoot. Pull down on the fore-end to pump, call or let down.

**What you need:**
- A computer with a current Chrome, Edge, Firefox or Safari. A desktop or laptop plugged into the TV works best; most smart-TV browsers are too slow.
- A phone with a motion sensor (any recent iPhone or Android). iPhone asks for permission to use motion. Tap **Allow**.
- Both devices online. Phones and the game usually talk directly over your home Wi-Fi.

## How it works

Everything is plain web code. There's no game engine, no server code and no accounts.

- **`src/game.html`**: the whole game. It uses [three.js](https://threejs.org) for the 3D scenes. The animals, birds, guns and sounds are all generated in code, so there are no image or audio files.
- **`src/gun.html`**: the phone controller page. It reads the phone's motion sensor and sends aim and trigger messages.
- **The link:** [PeerJS](https://peerjs.com) (WebRTC). The game registers a short ID and shows it as a QR code (`gun.html#ID`). The phone connects to that ID, and from then on the two talk directly, peer to peer. If a network blocks a direct link, PeerJS falls back to a relay (TURN) server.
- **`build.py`**: inlines the libraries so the game and the phone page each become a single file in `docs/`.

### Phone → game messages (plain text)

| Message | Meaning |
|---|---|
| `a,x,y` | aim, 0–32767 across and down the screen |
| `f` | tap fire |
| `d` / `u` | trigger held / released (draw and let go) |
| `r` | pump, call or let down |
| `p<time>` / `l,ms` | ping echo / measured delay |
| `z` | pause or resume |
| `y` | restart hunt |
| `q` | quit to menu |

**Game → phone:** `s,weapon,shells,max,event,seq` (state), `i,slot` (player number), `P,1`/`P,0` (paused), `full` (4 phones already in).

## Build

You need Python 3, nothing else.

```bash
python3 build.py
```

This writes `docs/index.html` (the game) and `docs/gun.html` (the phone page). For quick testing you can also open `src/game.html` straight from disk.

## Host your own

Any static web host works, as long as it serves **https**, because phones only share their motion sensor with https pages. Upload the two files in `docs/` (`index.html` and `gun.html`) to the same folder. On Apache/cPanel hosts, also upload `docs/.htaccess`. It forces https, compresses the game (about 970 KB down to roughly a quarter of that) and makes sure players always get the newest version.

**GitHub Pages (free):** In your fork, go to Settings → Pages → Deploy from a branch → `main` / `/docs`. A minute later the game is live at `https://traviss22.github.io/lead-em/`.

**Phone page fallback:** When the game is opened from a file or a plain-http address, phones are sent to the hosted controller page named in `PHONE_PAGE_FALLBACK` in `src/game.html` (it points to travissenter.com by default). If you host your own copy, point it at your own `gun.html`.

### Production notes

- **Signaling server:** By default the game uses the free PeerJS Cloud server to find phones. It has no uptime guarantee. For a big audience, run your own with `npm install peer` (or the `peerjs/peerjs-server` Docker image). Then set `window.PEER_OPTS = {host:'your.server', port:443, path:'/', secure:true}` before the game's script runs, in both pages.
- **Relay (TURN):** PeerJS's built-in defaults include free public TURN servers. For reliable play on strict networks (schools, hotels, offices), add your own TURN server through `PEER_OPTS.config.iceServers`.

## Contributing

Bug reports and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

The code is released under the [MIT License](LICENSE). Bundled libraries keep their own licenses. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

**Name and logo:** The MIT License covers the code. It doesn't give anyone the right to use the "Lead ’Em" name or logo. If you publish your own version, please give it a different name.

Made by Travis Senter.
