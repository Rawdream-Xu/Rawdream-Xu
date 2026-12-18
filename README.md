<!--
  Profile README · github.com/Rawdream-Xu
  所有图形由 tools/build_assets.py 生成（python tools/build_assets.py），改文案/配色后重跑即可。
  解剖图版由 tools/build_atlas.py 处理，图号/图注/来源见 assets/atlas/sources.json。
-->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="Guanghua_Xu — AI for Science · Agentic Research · BioAI" src="./assets/hero-dark.svg">
  </picture>
</p>

## `$ whoami`

```console
guanghua@rawdream:~$ whoami
Guanghua_Xu  # 人体解剖学与组织胚胎学 博士在读 · 南方医科大学 · Guangzhou, CN

guanghua@rawdream:~$ cat ~/about.md
白天看切片、做点肠道多组学分析；晚上写 Agent、MCP 和能复现的科研流水线。
Anatomist by training, tool-builder by night: evidence in, testable decisions out.

guanghua@rawdream:~$ echo $MOTTO
"每天没事干，写点污染环境的赛博垃圾。"    # 但每一行都跑得动，每一条都敢复现
```

> **Evidence first. Then the model. Then the decision.**
> 先有证据，再谈模型，最后才做决定。

## `$ cat research/interests.md`

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/interests-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/interests-light.svg">
    <img alt="研究方向：人体解剖学、组织胚胎学、影像学和骨生物力学；AI Agents for Science、Bayesian Experimental Design、MCP & Agent Skills、Single-cell & Spatial、Digital Pathology、Evidence Synthesis" src="./assets/interests-dark.svg">
  </picture>
</p>

## `$ cat anatomy/atlas.md`

> **Atlas** · Henry Gray, *Anatomy of the Human Body*, 20th ed. — Lea & Febiger, Philadelphia, 1918 · Public Domain
>
> 图版扫描件取自 [Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Gray%27s_Anatomy_plates)，仅裁去空白边距；线条图为适配深浅主题重新上色。图注为 1918 年原书原文，中文为译注。

<table>
  <tr>
    <td align="center" width="33%">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas/fig112-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="./assets/atlas/fig112-light.png">
        <img src="./assets/atlas/fig112-light.png" alt="Fig. 112 – The thorax from in front" height="210">
      </picture>
      <br>
      <sub><b>Fig. 112</b> · 解剖学</sub><br>
      <sub>The thorax from in front. (Spalteholz.)<br>胸廓（前面观）</sub>
    </td>
    <td align="center" width="33%">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas/fig17-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="./assets/atlas/fig17-light.png">
        <img src="./assets/atlas/fig17-light.png" alt="Fig. 17 – Human embryo, length 2 mm, dorsal view" height="210">
      </picture>
      <br>
      <sub><b>Fig. 17</b> · 胚胎学</sub><br>
      <sub>Human embryo, length 2 mm. Dorsal view, with the amnion laid open. X 30. (After Graf Spee.)<br>2 mm 人胚，背面观，羊膜已打开。×30</sub>
    </td>
    <td align="center" width="33%">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas/fig77-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="./assets/atlas/fig77-light.png">
        <img src="./assets/atlas/fig77-light.png" alt="Fig. 77 – Transverse section of body of human fibula, decalcified" height="210">
      </picture>
      <br>
      <sub><b>Fig. 77</b> · 组织学</sub><br>
      <sub>Transverse section of body of human fibula, decalcified. X 250.<br>人腓骨体横断面（脱钙）。×250</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas/fig73-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="./assets/atlas/fig73-light.png">
        <img src="./assets/atlas/fig73-light.png" alt="Fig. 73 – Transverse section of compact tissue bone" width="240">
      </picture>
      <br>
      <sub><b>Fig. 73</b> · 组织学</sub><br>
      <sub>Transverse section of compact tissue bone. Magnified. (Sharpey.)<br>骨密质横断面，放大</sub>
    </td>
    <td align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas/fig1132-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="./assets/atlas/fig1132-light.png">
        <img src="./assets/atlas/fig1132-light.png" alt="Fig. 1132 – Section of cortex of human kidney" width="240">
      </picture>
      <br>
      <sub><b>Fig. 1132</b> · 组织学</sub><br>
      <sub>Section of cortex of human kidney.<br>人肾皮质切片</sub>
    </td>
    <td align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas/fig376-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="./assets/atlas/fig376-light.png">
        <img src="./assets/atlas/fig376-light.png" alt="Fig. 376 – Diagram of a sarcomere" width="240">
      </picture>
      <br><br><br><br>
      <sub><b>Fig. 376</b> · 生理学</sub><br>
      <sub>Diagram of a sarcomere. (After Schäfer.) A. In moderately extended condition. B. In a contracted condition. …<br>肌节示意图：A 中度舒张，B 收缩</sub>
    </td>
  </tr>
</table>

<details>
<summary>📖 更多图版：骨细胞 · 胎儿 · 肾小管 · 胚胎断面 · Corti 器</summary>

<table>
  <tr>
    <td align="center" width="33%">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/atlas/fig76-dark.png">
        <source media="(prefers-color-scheme: light)" srcset="./assets/atlas/fig76-light.png">
        <img src="./assets/atlas/fig76-light.png" alt="Fig. 76 – Nucleated bone cells and their processes" height="210">
      </picture>
      <br>
      <sub><b>Fig. 76</b> · 组织学</sub><br>
      <sub>Nucleated bone cells and their processes, contained in the bone lacunæ and their canaliculi respectively. …<br>骨细胞及其突起，分别位于骨陷窝与骨小管内</sub>
    </td>
    <td align="center" width="33%">
      <img src="./assets/atlas/fig30.png" alt="Fig. 30 – Fetus of about eight weeks, enclosed in the amnion" height="210">
      <br>
      <sub><b>Fig. 30</b> · 胚胎学</sub><br>
      <sub>Fetus of about eight weeks, enclosed in the amnion. Magnified a little over two diameters. …<br>约八周的胎儿，包于羊膜内</sub>
    </td>
    <td align="center" width="33%">
      <img src="./assets/atlas/fig1128.png" alt="Fig. 1128 – Scheme of renal tubule and its vascular supply" height="210">
      <br>
      <sub><b>Fig. 1128</b> · 解剖学</sub><br>
      <sub>Scheme of renal tubule and its vascular supply.<br>肾小管及其血供示意图</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="./assets/atlas/fig1111.png" alt="Fig. 1111 – Transverse section of human embryo eight and a half to nine weeks old" height="210">
      <br>
      <sub><b>Fig. 1111</b> · 胚胎学</sub><br>
      <sub>Transverse section of human embryo eight and a half to nine weeks old. (From model by Keibel.)<br>8.5–9 周人胚横断面（据 Keibel 模型）</sub>
    </td>
    <td align="center">
      <img src="./assets/atlas/fig932.png" alt="Fig. 932 – Organ of Corti, lamina reticularis and subjacent structures" width="240">
      <br><br><br>
      <sub><b>Fig. 932</b> · 组织学</sub><br>
      <sub>Organ of Corti: The lamina reticularis and subjacent structures. (Schematic.) …<br>Corti 器：网状板及其下方结构（示意图）</sub>
    </td>
    <td></td>
  </tr>
</table>

</details>

## `$ ls ~/projects`

<p>
  <a href="https://github.com/Rawdream-Xu/methodfork">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-methodfork-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/card-methodfork-light.svg">
      <img alt="methodfork — turn expert advice into a testable decision" src="./assets/card-methodfork-dark.svg">
    </picture>
  </a>
</p>

<p>
  <a href="https://github.com/Rawdream-Xu/BioSpark_AI-For-Bios_WeChat-OA-Automation-Pipeline">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-biospark-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/card-biospark-light.svg">
      <img alt="BioSpark — automated daily life-science content pipeline with a human-review gate" src="./assets/card-biospark-dark.svg">
    </picture>
  </a>
</p>

<details>
<summary>🔱 常驻 Fork（上游项目）</summary>

| 上游 | 简介 |
| --- | --- |
| [PantheonOS](https://github.com/Rawdream-Xu/PantheonOS) | 可进化、分布式的数据科学 Agent 框架与 harness |
| [PathTogether](https://github.com/Rawdream-Xu/PathTogether) | 协作式数字病理切片阅片器 + 插件宿主 |
| [paper-fetch](https://github.com/Rawdream-Xu/paper-fetch) | 论文 PDF 下载链：合法来源优先、正式版优先、PDF 身份核验 |
| [research-slide-workflow](https://github.com/Rawdream-Xu/research-slide-workflow) | 证据感知的科研 PPT 工作流：真实文献 + 可编辑幻灯片 + 可复现质检 |
| [digitalfly](https://github.com/Rawdream-Xu/digitalfly) | 基于 Google 开源果蝇全脑的 Digital Fly |

</details>

## `$ cat stack.json`

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,javascript,css,bash,nodejs,git,github,githubactions,linux,vscode&theme=dark&perline=10" alt="Python, JavaScript, CSS, Bash, Node.js, Git, GitHub, GitHub Actions, Linux, VS Code">
</p>

<p align="center"><sub>主力 Python / JavaScript，脚本用 Shell；工具链：MCP · Zotero · Node.js · GitHub Actions</sub></p>

## `$ git log --stat`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Rawdream-Xu&show_icons=true&hide_border=true&bg_color=00000000&title_color=22d3ee&icon_color=a78bfa&text_color=c7d2e3&rank_icon=github">
    <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api?username=Rawdream-Xu&show_icons=true&hide_border=true&bg_color=00000000&title_color=0891b2&icon_color=7c3aed&text_color=334155&rank_icon=github">
    <img height="170" alt="GitHub statistics for Rawdream-Xu" src="https://github-readme-stats.vercel.app/api?username=Rawdream-Xu&show_icons=true&hide_border=true&bg_color=00000000&title_color=22d3ee&icon_color=a78bfa&text_color=c7d2e3&rank_icon=github">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Rawdream-Xu&layout=compact&hide_border=true&bg_color=00000000&title_color=22d3ee&text_color=c7d2e3&langs_count=8">
    <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Rawdream-Xu&layout=compact&hide_border=true&bg_color=00000000&title_color=0891b2&text_color=334155&langs_count=8">
    <img height="170" alt="Most used languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Rawdream-Xu&layout=compact&hide_border=true&bg_color=00000000&title_color=22d3ee&text_color=c7d2e3&langs_count=8">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg">
    <img alt="" src="./assets/divider-dark.svg">
  </picture>
</p>

## `$ exit`

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=Rawdream-Xu&label=PROFILE%20VIEWS&color=22d3ee&style=flat-square&labelColor=0b1224" alt="profile views">
</p>

<p align="center"><sub>赛博到此一游 · 每天没事干，写点污染环境的赛博垃圾。</sub></p>

<!-- 想加学术主页 / 联系方式时取消注释并填上：
<p align="center">
  <a href="https://orcid.org/0000-0000-0000-0000">ORCID</a> ·
  <a href="https://scholar.google.com/citations?user=XXXX">Google Scholar</a> ·
  <a href="mailto:you@example.com">Email</a>
</p>
-->
