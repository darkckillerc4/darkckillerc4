<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/header.svg">
    <img src="assets/header-light.svg" alt="darkckillerc4: a terminal running a live packet capture demo and a Rust build, beside a radar sweep" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark/releases/latest"><img alt="MiniWireshark latest release" src="https://img.shields.io/github/v/release/darkckillerc4/MiniWireshark?style=for-the-badge&label=MiniWireshark&color=4ea1ff&labelColor=14243b"></a>
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=darkckillerc4&style=for-the-badge&color=b48cff&label=views">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/whoami.svg">
    <img src="assets/whoami-light.svg" alt="A terminal introducing darkckillerc4: networks, packets, capture engines and Windows graphics. Measure it, test it, say only what you can show" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#-ls-projects">Projects</a> · <a href="#-man-packet">How it works</a> · <a href="#-cat-rules">How I build</a> · <a href="#-git-log---stat">Stats</a> · <a href="#-contact">Say hi</a>
</p>

### `$ tail -f now.log`

```diff
+ shipping   MiniWireshark 6.0 · the new Modern UX is merged
+ building   FRAMESPOOL · a lossless capture engine in Rust
! digging    packets, protocols, Windows graphics internals
```

### `$ ls ~/projects`

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/card-miniwireshark.svg">
    <img src="assets/card-miniwireshark-light.svg" alt="MiniWireshark: a network monitor that explains a network in plain English" width="100%">
  </picture></a>
</p>

<details>
<summary><b>👀 Peek at the MiniWireshark dashboard</b> (demo data)</summary>
<br>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/dark-dash.png">
    <img src="https://raw.githubusercontent.com/darkckillerc4/MiniWireshark/main/docs/assets/screens/light-dash.png" alt="MiniWireshark dashboard showing simulated demo data" width="92%">
  </picture>
</p>
</details>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/card-framespool.svg">
    <img src="assets/card-framespool-light.svg" alt="FRAMESPOOL: a Rust capture, replay and editing engine for Windows 11, in the works" width="100%">
  </picture>
</p>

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
    <img src="assets/principles-light.svg" alt="How I build: measured, tested, private, honest" width="100%">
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
  <img alt="SQLite" src="https://img.shields.io/badge/SQLite-1f3a5f?style=flat-square&logo=sqlite&logoColor=white">
</p>

### `$ git log --stat`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/stats.svg">
    <img width="49%" alt="GitHub stats" src="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/output/stats-light.svg">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=darkckillerc4&hide_border=true&background=00000000&ring=4ea1ff&fire=b48cff&currStreakLabel=4ea1ff&sideLabels=8b949e&dates=8b949e&currStreakNum=8b949e&sideNums=8b949e&stroke=30363d">
    <img width="49%" alt="Contribution streak" src="https://streak-stats.demolab.com?user=darkckillerc4&hide_border=true&background=00000000&ring=0969da&fire=8250df&currStreakLabel=0969da&sideLabels=57606a&dates=57606a&currStreakNum=57606a&sideNums=57606a&stroke=d0d7de">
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

### `$ contact`

<p align="center">
  <a href="https://github.com/darkckillerc4/MiniWireshark/issues/new/choose"><img alt="Report a bug" src="https://img.shields.io/badge/found_a_bug%3F-tell_me-4ea1ff?style=for-the-badge&labelColor=14243b"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/discussions"><img alt="Discussions" src="https://img.shields.io/badge/questions%3F-discussions-b48cff?style=for-the-badge&labelColor=14243b"></a>
  <a href="https://github.com/darkckillerc4/MiniWireshark/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/darkckillerc4/MiniWireshark?style=for-the-badge&label=star_it&color=e3b341&labelColor=14243b"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/darkckillerc4/darkckillerc4/main/assets/footer.svg">
    <img src="assets/footer-light.svg" alt="End of capture, 0 packets dropped" width="100%">
  </picture>
</p>
