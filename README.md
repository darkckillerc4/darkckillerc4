<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/header.svg">
    <img src="assets/header-light.svg" alt="darkckillerc4: a terminal running a live packet capture demo and a Rust build, beside a radar sweep" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark/releases/latest"><img src="assets/color/b-release.svg" alt="Get MiniWireshark" width="200"></a>
  <img src="assets/color/b-framespool.svg" alt="FRAMESPOOL: under development" width="270">
  <br>
  <a href="https://open.spotify.com/user/m9pl4vzn3onh4u3jkz5gwmj33"><img src="assets/color/b-spotify.svg" alt="My Spotify" width="156"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/issues/new/choose"><img src="assets/color/b-bug.svg" alt="Found a bug?" width="156"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/discussions"><img src="assets/color/b-talk.svg" alt="Questions" width="147"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/stargazers"><img src="assets/color/b-star.svg" alt="Star it" width="113"></a>
</p>


<p align="center">
  <img src="assets/color/s-about.svg" alt="What I am into" width="100%">
</p>

<p align="center">
  <img src="assets/color/interests.svg" alt="Into networks, graphics, privacy and craft" width="100%">
</p>

### `$ tail -f now.log`

```diff
+ building   MiniWireshark 6.0 · a new Modern look
+ building   FRAMESPOOL · a capture tool in Rust, early alpha
! digging    packets, protocols, Windows graphics internals
```

<p align="center">
  <img src="assets/color/s-mw.svg" alt="MiniWireshark" width="100%">
</p>

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/card-miniwireshark.svg">
    <img src="assets/card-miniwireshark-light.svg" alt="MiniWireshark: a network monitor that explains a network in plain English" width="100%">
  </picture></a>
</p>

#### Inside MiniWireshark <sub>(demo data)</sub>

<table>
<tr>
<td width="50%" align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/dark-dash.png"><img src="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/light-dash.png" alt="MiniWireshark dashboard with demo data" width="100%"></picture>
<br><sub><b>Dashboard</b>: is anything wrong?</sub>
</td>
<td width="50%" align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/dark-devices.png"><img src="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/light-devices.png" alt="MiniWireshark devices view with demo data" width="100%"></picture>
<br><sub><b>Devices</b>: who is on the network</sub>
</td>
</tr>
<tr>
<td width="50%" align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/dark-map.png"><img src="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/light-map.png" alt="MiniWireshark network map with demo data" width="100%"></picture>
<br><sub><b>Map</b>: how it fits together</sub>
</td>
<td width="50%" align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/dark-packets.png"><img src="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/light-packets.png" alt="MiniWireshark packet view with demo data" width="100%"></picture>
<br><sub><b>Packets</b>: the detail when you want it</sub>
</td>
</tr>
</table>

<p align="center">
  <img src="assets/color/s-fs.svg" alt="FRAMESPOOL" width="100%">
</p>

<p align="center">
  <img src="assets/color/framespool.svg" alt="FRAMESPOOL, early alpha: screen, GPU, replay buffer, edit, export" width="100%">
</p>


<details>
<summary><b>🎬 What FRAMESPOOL is meant to do</b></summary>
<br>

Early alpha: nothing is released yet, and any of this may change.

| Goal | What that means |
|---|---|
| Screenshots | Pick a region or window, mark it up, blank out secrets, copy |
| Recording and replay | Record the screen with app and mic audio, or save the last few seconds after they happen |
| Shrink to fit | Name a file size and have the clip encoded to fit under it |
| Stay local | No cloud and no account |

</details>

### `$ diff miniwireshark framespool`

| | MiniWireshark | FRAMESPOOL |
|---|---|---|
| Does | Explains what your network is doing | Captures and shrinks what your screen is doing |
| Written in | Python | Rust and HLSL |
| Runs on | Windows, Linux, macOS | Windows 11 |
| Stage | Released, 6.0 in progress | Early alpha |
| Source | [Public, MIT](https://github.com/darkckillerc4/MiniWireshark) | Private for now |

<details>
<summary><b>🧠 Problems I have been chewing on</b></summary>
<br>

- **Making a slow language keep up with a wire.** A hand-written packet decoder, checked against a reference decoder.
- **Saying only what is true.** A monitor on a switched network can't see everything, so it has to say what it can't see.
- **Updating safely.** Signed releases, verified before anything is replaced.
- **Getting frames off the GPU** without stalling the thing being recorded.
- **Hitting a file size** without quietly wrecking the video to get there.

</details>

<p align="center">
  <img src="assets/color/s-how.svg" alt="How it works" width="100%">
</p>

<p align="center">
  <img src="assets/color/pipeline.svg" alt="How a packet becomes a sentence in MiniWireshark" width="100%">
</p>

<details>
<summary><b>⚡ Why write a decoder by hand?</b></summary>
<br>

Decoding every packet through a general library is too slow for a live window. MiniWireshark has its own fast path, keeps Scapy as the reference, and a self-test requires the two to agree. One benchmark run on 30 December 2026 decoded about 267,000 packets a second against 5,600 for the reference path. Run `python miniwireshark.py --bench` for your own numbers, or read [Under the hood](https://github.com/darkckillerc4/MiniWireshark/blob/main/docs/UNDER-THE-HOOD.md).

</details>

<p align="center">
  <img src="assets/color/s-build.svg" alt="How I build" width="100%">
</p>

<p align="center">
  <img src="assets/color/rules.svg" alt="Measure it, test it, keep it private, say what is true" width="100%">
</p>

<p align="center">
  <img src="assets/color/timeline.svg" alt="MiniWireshark timeline, 4.0 to 6.0" width="100%">
</p>

<p align="center">
  <img src="assets/color/s-tools.svg" alt="Toolbox" width="100%">
</p>

<p align="center">
  <img src="assets/color/toolbox.svg" alt="Languages, network tools, interface, platforms and shipping" width="100%">
</p>

<p align="center">
  <img src="assets/color/s-stats.svg" alt="Numbers" width="100%">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/stats.svg" alt="Streak and contribution numbers" width="100%">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/activity.svg" alt="Contribution activity graph" width="100%">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/snake-dark.svg">
    <img alt="A snake eating the contribution graph" src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/snake-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/languages.svg" alt="Lines of code by language" width="100%">
</p>

<p align="center">
  <img src="assets/color/s-contact.svg" alt="Say hi" width="100%">
</p>

<p align="center">
  <a href="https://open.spotify.com/user/m9pl4vzn3onh4u3jkz5gwmj33"><img src="assets/color/spotify.svg" alt="My Spotify: click to listen along" width="100%"></a>
</p>

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark/releases/latest"><img src="assets/color/b-release.svg" alt="Get MiniWireshark" width="200"></a>
  <img src="assets/color/b-framespool.svg" alt="FRAMESPOOL: under development" width="270">
  <br>
  <a href="https://open.spotify.com/user/m9pl4vzn3onh4u3jkz5gwmj33"><img src="assets/color/b-spotify.svg" alt="My Spotify" width="156"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/issues/new/choose"><img src="assets/color/b-bug.svg" alt="Found a bug?" width="156"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/discussions"><img src="assets/color/b-talk.svg" alt="Questions" width="147"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/stargazers"><img src="assets/color/b-star.svg" alt="Star it" width="113"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/footer.svg">
    <img src="assets/footer-light.svg" alt="End of capture, 0 packets dropped" width="100%">
  </picture>
</p>
