<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/header.svg">
    <img src="assets/header-light.svg" alt="darkckillerc4: a terminal running a live packet capture demo and a Rust build, beside a radar sweep" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=darkckillerc4&style=for-the-badge&color=b48cff&label=views">
  <a href="https://github.com/darkckillerc4?tab=repositories"><img alt="Total stars" src="https://img.shields.io/github/stars/darkckillerc4?affiliations=OWNER&style=for-the-badge&label=total_stars&color=e3b341&labelColor=14243b"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/releases/latest"><img alt="MiniWireshark latest release" src="https://img.shields.io/github/v/release/darkckillerc4/MiniWireshark?style=for-the-badge&label=MiniWireshark&color=4ea1ff&labelColor=14243b"></a>
  <a href="#-ls-projects"><img alt="FRAMESPOOL: alpha, under development" src="https://img.shields.io/badge/FRAMESPOOL-alpha_%C2%B7_under_development-dea584?style=for-the-badge&labelColor=3a2416"></a>
</p>

### `$ tail -f now.log`

```diff
+ building   MiniWireshark 6.0 · a new Modern look
+ building   FRAMESPOOL · a capture tool in Rust, early alpha
! digging    packets, protocols, Windows graphics internals
```

### `$ ls ~/projects`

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
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/card-framespool.svg">
    <img src="assets/card-framespool-light.svg" alt="FRAMESPOOL: a Rust capture, replay and editing tool for Windows 11, early alpha" width="100%">
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/framespool-flow.svg">
    <img src="assets/framespool-flow-light.svg" alt="FRAMESPOOL, early alpha: screen capture, GPU processing, replay buffer, editing and export to a target size" width="100%">
  </picture>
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

### `$ man packet`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/pipeline.svg">
    <img src="assets/pipeline-light.svg" alt="A packet goes from the wire through capture, a custom decoder and analysis to a plain English explanation" width="100%">
  </picture>
</p>

<details>
<summary><b>⚡ Why write a decoder by hand?</b></summary>
<br>

Decoding every packet through a general library is too slow for a live window. MiniWireshark has its own fast path, keeps Scapy as the reference, and a self-test requires the two to agree. One benchmark run on 30 December 2026 decoded about 267,000 packets a second against 5,600 for the reference path. Run `python miniwireshark.py --bench` for your own numbers, or read [Under the hood](https://github.com/darkckillerc4/MiniWireshark/blob/main/docs/UNDER-THE-HOOD.md).

</details>

### `$ cat rules`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/principles.svg">
    <img src="assets/principles-light.svg" alt="How I build: measure it, test it, keep it private, say only what you can show" width="100%">
  </picture>
</p>

### `$ git tag --sort=date`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/timeline.svg">
    <img src="assets/timeline-light.svg" alt="MiniWireshark timeline from 4.0 in October 2026 to 6.0 next" width="100%">
  </picture>
</p>

### `$ which --all tools`

<p align="center">
  <img alt="Python, Rust, Windows, Linux, macOS, Git, GitHub, SQLite" src="https://skillicons.dev/icons?i=python,rust,windows,linux,apple,git,github,sqlite&perline=8">
</p>
<p align="center">
  <img alt="Scapy" src="https://img.shields.io/badge/Scapy-1f3a5f?style=flat-square">
  <img alt="Npcap" src="https://img.shields.io/badge/Npcap-1f3a5f?style=flat-square">
  <img alt="Tkinter" src="https://img.shields.io/badge/Tkinter-1f3a5f?style=flat-square">
  <img alt="egui" src="https://img.shields.io/badge/egui-5a3a24?style=flat-square">
  <img alt="Direct3D 11" src="https://img.shields.io/badge/Direct3D_11-5a3a24?style=flat-square">
  <img alt="HLSL" src="https://img.shields.io/badge/HLSL-5a3a24?style=flat-square">
  <img alt="WASAPI" src="https://img.shields.io/badge/WASAPI-5a3a24?style=flat-square">
</p>

### `$ git log --stat`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/stats.svg">
    <img width="49%" alt="GitHub stats" src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/stats-light.svg">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/streak.svg">
    <img src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/streak-light.svg" alt="Current and longest contribution streak" width="49%">
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/activity.svg">
    <img width="98%" alt="Contribution activity graph" src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/activity-light.svg">
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/snake-dark.svg">
    <img alt="A snake eating the contribution graph" src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/snake-light.svg">
  </picture>
</p>

### `$ cloc ~/projects`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/languages.svg">
    <img width="98%" alt="Lines of code by language" src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/languages-light.svg">
  </picture>
</p>

### `$ whoami`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/whoami.svg">
    <img src="assets/whoami-light.svg" alt="A terminal introducing darkckillerc4: networks, packets, capture engines and Windows graphics" width="100%">
  </picture>
</p>

### `$ contact`

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark/issues/new/choose"><img alt="Report a bug" src="https://img.shields.io/badge/found_a_bug%3F-tell_me-4ea1ff?style=for-the-badge&labelColor=14243b"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/discussions"><img alt="Discussions" src="https://img.shields.io/badge/questions%3F-discussions-b48cff?style=for-the-badge&labelColor=14243b"></a>
  <a href="https://open.spotify.com/user/m9pl4vzn3onh4u3jkz5gwmj33"><img alt="My Spotify" src="https://img.shields.io/badge/My_Spotify-1db954?style=for-the-badge&logo=spotify&logoColor=white"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/footer.svg">
    <img src="assets/footer-light.svg" alt="End of capture, 0 packets dropped" width="100%">
  </picture>
</p>
