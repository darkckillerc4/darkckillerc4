<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header.svg">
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
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-miniwireshark.svg">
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
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-framespool.svg">
    <img src="assets/card-framespool-light.svg" alt="FRAMESPOOL: a Rust capture, replay and editing tool for Windows 11, early alpha" width="100%">
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/framespool-flow.svg">
    <img src="assets/framespool-flow-light.svg" alt="FRAMESPOOL, early alpha: screen capture, GPU processing, replay buffer, editing and export to a target size" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/goals.svg">
    <img src="assets/goals-light.svg" alt="What FRAMESPOOL is meant to do: screenshots with markup and blanked-out secrets, recording and instant replay, clips shrunk to a chosen file size, no cloud and no account" width="100%">
  </picture>
</p>

### `$ diff miniwireshark framespool`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/compare.svg">
    <img src="assets/compare-light.svg" alt="Side by side. MiniWireshark explains what your network is doing: Python, runs on Windows, Linux and macOS, released with 6.0 in progress, public under MIT. FRAMESPOOL captures and shrinks what your screen does: Rust and HLSL, Windows 11, early alpha, private for now" width="100%">
  </picture>
</p>

### `$ grep -r HARD ~/projects`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/problems.svg">
    <img src="assets/problems-light.svg" alt="Problems I have been chewing on: making a slow language keep up with a wire, saying only what is true, updating safely, getting frames off the GPU without stalling the app, and hitting a file size without wrecking the video" width="100%">
  </picture>
</p>

### `$ man packet`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline.svg">
    <img src="assets/pipeline-light.svg" alt="A packet goes from the wire through capture, a custom decoder and analysis to a plain English explanation" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark/blob/main/docs/UNDER-THE-HOOD.md"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/decoder.svg">
    <img src="assets/decoder-light.svg" alt="Why write a decoder by hand: one benchmark run on 30 December 2026 decoded about 267,000 packets a second on the custom path against 5,600 with Scapy, about 47 times faster. A self-test requires the two to agree" width="100%">
  </picture></a>
</p>

### `$ cat rules`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/principles.svg">
    <img src="assets/principles-light.svg" alt="How I build: measure it, test it, keep it private, say only what you can show" width="100%">
  </picture>
</p>

### `$ git tag --sort=date`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/timeline.svg">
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
    <source media="(prefers-color-scheme: dark)" srcset="assets/whoami.svg">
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
    <source media="(prefers-color-scheme: dark)" srcset="assets/footer.svg">
    <img src="assets/footer-light.svg" alt="End of capture, 0 packets dropped" width="100%">
  </picture>
</p>
