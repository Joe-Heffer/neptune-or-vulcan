# Feasibility Results <span class="nv-badge nv-badge-sim">Sim</span>

Run date: **30 December 2026**. All numbers on this page come from simulated mock universes built on the visible matter, radii, and quoted errors of 131 SPARC galaxies. **Measured galaxy velocities (`Vobs`) were not opened.**

Source file: [`results/2026-12-30-feasibility.txt`](https://github.com/Joe-Heffer/neptune-or-vulcan/blob/main/results/2026-12-30-feasibility.txt).

## Headline detection rates

Every method is calibrated to give **5% false alarms** on the hardest null case: **slaved dark matter halos** ($s = 0$, where dark matter exists but is completely determined by visible matter). Separating a modified law from any halo was easy (100% detection at 5% false alarms for both neural networks).

<figure class="nv-figure">
  <svg class="nv-chart" viewBox="0 0 720 264" role="img" aria-labelledby="feas-det-title feas-det-desc">
    <title id="feas-det-title">Detection rate at 5 percent false alarms on slaved universes</title>
    <desc id="feas-det-desc">Attention transformer detects s=1 in 84% and s=0.5 in 29% of mock universes; Simple REML fit detects s=1 in 20% and s=0.5 in 10%; Pooling without attention detects s=1 in 17% and s=0.5 in 7%.</desc>
    <g class="nv-grid">
      <line x1="210" y1="32" x2="210" y2="212" />
      <line x1="306" y1="32" x2="306" y2="212" />
      <line x1="402" y1="32" x2="402" y2="212" />
      <line x1="498" y1="32" x2="498" y2="212" />
      <line x1="594" y1="32" x2="594" y2="212" />
      <line x1="690" y1="32" x2="690" y2="212" />
    </g>
    <g class="nv-legend" transform="translate(210, 14)">
      <rect x="0" y="-8" width="12" height="9" rx="1.5" class="nv-bar-primary" />
      <text x="18" y="0">Detects s = 1</text>
      <rect x="128" y="-8" width="12" height="9" rx="1.5" class="nv-bar-accent" />
      <text x="146" y="0">Detects s = 0.5</text>
      <line x1="268" y1="-4" x2="282" y2="-4" class="nv-ref-line" />
      <text x="288" y="0">5% false-alarm baseline</text>
    </g>
    <line x1="234" y1="32" x2="234" y2="212" class="nv-ref-line" />

    <text x="196" y="59" text-anchor="end" class="nv-label-strong">Transformer (attention)</text>
    <text x="196" y="75" text-anchor="end" class="nv-label-sub">400 universes / case</text>
    <rect x="210" y="45" width="403.2" height="16" rx="2" class="nv-bar-primary" />
    <text x="621" y="58" class="nv-val-strong">84%</text>
    <rect x="210" y="65" width="139.2" height="16" rx="2" class="nv-bar-accent" />
    <text x="357" y="78" class="nv-val">29%</text>

    <text x="196" y="121" text-anchor="end" class="nv-label-strong">Simple REML fit</text>
    <text x="196" y="137" text-anchor="end" class="nv-label-sub">40 universes / case</text>
    <rect x="210" y="107" width="96" height="16" rx="2" class="nv-bar-muted" />
    <text x="314" y="120" class="nv-val-strong">20%</text>
    <rect x="210" y="127" width="48" height="16" rx="2" class="nv-bar-accent-soft" />
    <text x="266" y="140" class="nv-val">10%</text>

    <text x="196" y="183" text-anchor="end" class="nv-label-strong">Pooling (no attention)</text>
    <text x="196" y="199" text-anchor="end" class="nv-label-sub">400 universes / case</text>
    <rect x="210" y="169" width="81.6" height="16" rx="2" class="nv-bar-muted" />
    <text x="300" y="182" class="nv-val-strong">17%</text>
    <rect x="210" y="189" width="33.6" height="16" rx="2" class="nv-bar-accent-soft" />
    <text x="252" y="202" class="nv-val">7%</text>

    <g class="nv-axis" transform="translate(0, 232)">
      <text x="210" text-anchor="middle">0%</text>
      <text x="306" text-anchor="middle">20%</text>
      <text x="402" text-anchor="middle">40%</text>
      <text x="498" text-anchor="middle">60%</text>
      <text x="594" text-anchor="middle">80%</text>
      <text x="690" text-anchor="middle">100%</text>
    </g>
    <text x="450" y="254" text-anchor="middle" class="nv-axis-title">Detection rate at 5% false alarms on slaved-halo universes</text>
  </svg>
  <figcaption>
    <strong>Figure 1.</strong> Detection power against slaved dark matter halos (<em>s</em> = 0) at a fixed 5% false-alarm rate. Networks trained for 6,000 steps (~8 min on 2 CPU cores for attention, ~6 min for pooling).
  </figcaption>
</figure>

| Method | Null = `law` ($s=1$ / $s=0.5$) | Null = `law+field` ($s=1$ / $s=0.5$) | Null = `slaved` ($s=1$ / $s=0.5$) |
| :--- | :---: | :---: | :---: |
| Transformer (attention) | 100% / 100% | 100% / 100% | **84%** / **29%** |
| Simple REML fit | — | — | 20% / 10% |
| Pooling (no attention) | 100% / 100% | 100% / 100% | 17% / 7% |

## Recovered *s* across universe families

Points show the median estimate of $s$ across test universes; horizontal bars span the 16th–84th percentile range. Notice how the simple REML fit shoots far above $1.0$ on slaved halos ($1.54$) because its average mean law cannot represent them, while the pooling network compresses `slaved` ($0.37$) and `halo s=1` ($0.54$) together.

<figure class="nv-figure">
  <svg class="nv-chart" viewBox="0 0 720 398" role="img" aria-labelledby="feas-rec-title feas-rec-desc">
    <title id="feas-rec-title">Recovered s medians and 16 to 84 percent intervals by universe family and method</title>
    <desc id="feas-rec-desc">Dot and whisker plot showing median and 16th to 84th percentile estimates of s for law, law+field, slaved, halo s=0.5, and halo s=1 across Attention, Pooling, and Simple REML fit.</desc>
    <!-- Alternating subtle row bands -->
    <rect x="175" y="34" width="505" height="62" class="nv-band" />
    <rect x="175" y="158" width="505" height="62" class="nv-band" />
    <rect x="175" y="282" width="505" height="62" class="nv-band" />

    <!-- Vertical gridlines: s = 0, 0.5, 1.0, 1.5, 2.0 -->
    <g class="nv-grid">
      <line x1="195.2" y1="34" x2="195.2" y2="344" />
      <line x1="296.2" y1="34" x2="296.2" y2="344" />
      <line x1="397.2" y1="34" x2="397.2" y2="344" />
      <line x1="498.2" y1="34" x2="498.2" y2="344" />
      <line x1="599.2" y1="34" x2="599.2" y2="344" />
    </g>

    <!-- Truth markers per row -->
    <line x1="195.2" y1="34" x2="195.2" y2="220" class="nv-ref-line" opacity="0.65" />
    <line x1="296.2" y1="220" x2="296.2" y2="282" class="nv-ref-line" opacity="0.65" />
    <line x1="397.2" y1="282" x2="397.2" y2="344" class="nv-ref-line" opacity="0.65" />

    <!-- Legend -->
    <g class="nv-legend" transform="translate(175, 16)">
      <line x1="0" y1="-4" x2="16" y2="-4" class="nv-whisker nv-whisker-primary" />
      <circle cx="8" cy="-4" r="4" class="nv-dot-primary" />
      <text x="23" y="0">Attention</text>

      <line x1="96" y1="-4" x2="112" y2="-4" class="nv-whisker nv-whisker-muted" />
      <circle cx="104" cy="-4" r="4" class="nv-dot-muted" />
      <text x="119" y="0">Pooling</text>

      <line x1="184" y1="-4" x2="200" y2="-4" class="nv-whisker nv-whisker-accent" />
      <circle cx="192" cy="-4" r="4" class="nv-dot-accent" />
      <text x="207" y="0">Simple REML fit</text>

      <line x1="316" y1="-4" x2="332" y2="-4" class="nv-ref-line" />
      <text x="339" y="0">True s in each row</text>
    </g>

    <!-- Group 1: law (true s=0) -->
    <text x="160" y="61" text-anchor="end" class="nv-group-label">law</text>
    <text x="160" y="77" text-anchor="end" class="nv-label-sub">true s = 0</text>
    <!-- Attention: 0.00 (0.00-0.00) -->
    <circle cx="195.2" cy="49" r="4.2" class="nv-dot-primary" />
    <text x="207" y="53" class="nv-val">0.00</text>
    <!-- Pooling: 0.00 (0.00-0.00) -->
    <circle cx="195.2" cy="65" r="4.2" class="nv-dot-muted" />
    <text x="207" y="69" class="nv-val">0.00</text>
    <!-- Simple: 0.05 (0.03-0.22) -->
    <line x1="201.3" y1="81" x2="239.6" y2="81" class="nv-whisker nv-whisker-accent" />
    <circle cx="205.3" cy="81" r="4.2" class="nv-dot-accent" />
    <text x="247" y="85" class="nv-val">0.05 (0.03–0.22)</text>

    <!-- Group 2: law+field (true s=0) -->
    <text x="160" y="123" text-anchor="end" class="nv-group-label">law+field</text>
    <text x="160" y="139" text-anchor="end" class="nv-label-sub">true s = 0</text>
    <!-- Attention: 0.00 -->
    <circle cx="195.2" cy="117" r="4.2" class="nv-dot-primary" />
    <text x="207" y="121" class="nv-val">0.00</text>
    <!-- Pooling: 0.00 -->
    <circle cx="195.2" cy="137" r="4.2" class="nv-dot-muted" />
    <text x="207" y="141" class="nv-val">0.00</text>

    <!-- Group 3: slaved (true s=0) -->
    <text x="160" y="185" text-anchor="end" class="nv-group-label">slaved halo</text>
    <text x="160" y="201" text-anchor="end" class="nv-label-sub">true s = 0</text>
    <!-- Attention: 0.11 (0.06-0.24) -->
    <line x1="207.3" y1="173" x2="243.7" y2="173" class="nv-whisker nv-whisker-primary" />
    <circle cx="217.4" cy="173" r="4.2" class="nv-dot-primary" />
    <text x="251" y="177" class="nv-val">0.11 (0.06–0.24)</text>
    <!-- Pooling: 0.37 (0.23-0.55) -->
    <line x1="241.7" y1="189" x2="306.3" y2="189" class="nv-whisker nv-whisker-muted" />
    <circle cx="269.9" cy="189" r="4.2" class="nv-dot-muted" />
    <text x="314" y="193" class="nv-val">0.37 (0.23–0.55)</text>
    <!-- Simple: 1.54 (1.26-1.96) -->
    <line x1="449.7" y1="205" x2="591.1" y2="205" class="nv-whisker nv-whisker-accent" />
    <circle cx="506.3" cy="205" r="4.2" class="nv-dot-accent" />
    <text x="598" y="209" class="nv-val-strong">1.54</text>

    <!-- Group 4: halo s=0.5 -->
    <text x="160" y="247" text-anchor="end" class="nv-group-label">halo (s = 0.5)</text>
    <text x="160" y="263" text-anchor="end" class="nv-label-sub">true s = 0.5</text>
    <!-- Attention: 0.26 (0.12-0.69) -->
    <line x1="219.4" y1="235" x2="334.6" y2="235" class="nv-whisker nv-whisker-primary" />
    <circle cx="247.7" cy="235" r="4.2" class="nv-dot-primary" />
    <text x="342" y="239" class="nv-val">0.26</text>
    <!-- Pooling: 0.43 (0.29-0.57) -->
    <line x1="253.8" y1="251" x2="310.3" y2="251" class="nv-whisker nv-whisker-muted" />
    <circle cx="282.1" cy="251" r="4.2" class="nv-dot-muted" />
    <text x="318" y="255" class="nv-val">0.43</text>
    <!-- Simple: 1.64 (1.39-2.04) -->
    <line x1="476.0" y1="267" x2="607.3" y2="267" class="nv-whisker nv-whisker-accent" />
    <circle cx="526.5" cy="267" r="4.2" class="nv-dot-accent" />
    <text x="615" y="271" class="nv-val">1.64</text>

    <!-- Group 5: halo s=1 -->
    <text x="160" y="309" text-anchor="end" class="nv-group-label">halo (s = 1)</text>
    <text x="160" y="325" text-anchor="end" class="nv-label-sub">true s = 1.0</text>
    <!-- Attention: 0.95 (0.47-1.16) -->
    <line x1="290.1" y1="297" x2="429.5" y2="297" class="nv-whisker nv-whisker-primary" />
    <circle cx="387.1" cy="297" r="4.2" class="nv-dot-primary" />
    <text x="437" y="301" class="nv-val-strong">0.95 (0.47–1.16)</text>
    <!-- Pooling: 0.54 (0.40-0.70) -->
    <line x1="276.0" y1="313" x2="336.6" y2="313" class="nv-whisker nv-whisker-muted" />
    <circle cx="304.3" cy="313" r="4.2" class="nv-dot-muted" />
    <text x="344" y="317" class="nv-val">0.54 (0.40–0.70)</text>
    <!-- Simple: 1.91 (1.65-2.26) -->
    <line x1="528.5" y1="329" x2="651.7" y2="329" class="nv-whisker nv-whisker-accent" />
    <circle cx="581.0" cy="329" r="4.2" class="nv-dot-accent" />
    <text x="659" y="333" class="nv-val">1.91</text>

    <!-- X axis -->
    <g class="nv-axis" transform="translate(0, 366)">
      <text x="195.2" text-anchor="middle">0.0</text>
      <text x="296.2" text-anchor="middle">0.5</text>
      <text x="397.2" text-anchor="middle">1.0</text>
      <text x="498.2" text-anchor="middle">1.5</text>
      <text x="599.2" text-anchor="middle">2.0</text>
    </g>
    <text x="427" y="389" text-anchor="middle" class="nv-axis-title">Estimated hidden-difference strength, s (median and 16–84% interval)</text>
  </svg>
  <figcaption>
    <strong>Figure 2.</strong> Distribution of recovered <em>s</em> across test universes (400 per case for neural networks; 40 per case for the simple REML fit). Dashed vertical segments indicate true <em>s</em> for each row. Simple REML was not run on <code>law+field</code> in this comparison.
  </figcaption>
</figure>

## Stress tests

This is the main current weakness. When the attention network is evaluated on **slaved universes** ($s = 0$) with shifts never seen during training, false alarms jump well above the 5% nominal rate—and above the **10% Stage 1 stop-rule limit**.

<figure class="nv-figure">
  <svg class="nv-chart" viewBox="0 0 720 250" role="img" aria-labelledby="feas-stress-title feas-stress-desc">
    <title id="feas-stress-title">False alarm rates on slaved universes under distribution shift</title>
    <desc id="feas-stress-desc">Nominal false alarm rate is 5%. Under halo mass tied to galaxy size it rises to 19%, under doubled non-circular motions to 23%, and under catalogue errors 1.5 times too small to 38%. The Stage 1 gate is 10%.</desc>
    <g class="nv-grid">
      <line x1="245" y1="30" x2="245" y2="196" />
      <line x1="331" y1="30" x2="331" y2="196" />
      <line x1="417" y1="30" x2="417" y2="196" />
      <line x1="503" y1="30" x2="503" y2="196" />
      <line x1="589" y1="30" x2="589" y2="196" />
      <line x1="675" y1="30" x2="675" y2="196" />
    </g>

    <g class="nv-legend" transform="translate(245, 14)">
      <line x1="0" y1="-4" x2="16" y2="-4" class="nv-ref-line" />
      <text x="22" y="0">5% nominal</text>
      <line x1="112" y1="-4" x2="128" y2="-4" class="nv-ref-line-danger" />
      <text x="134" y="0">10% Stage 1 gate (must stay below)</text>
    </g>

    <!-- 5% nominal line and 10% gate line -->
    <line x1="288" y1="30" x2="288" y2="196" class="nv-ref-line" />
    <line x1="331" y1="30" x2="331" y2="196" class="nv-ref-line-danger" />

    <!-- Row 1: Nominal -->
    <text x="230" y="56" text-anchor="end" class="nv-label-strong">In-distribution slaved</text>
    <rect x="245" y="42" width="43" height="20" rx="2" class="nv-bar-primary" />
    <text x="296" y="56" class="nv-val-strong">5%</text>

    <!-- Row 2: Size -->
    <text x="230" y="98" text-anchor="end" class="nv-label-strong">Halo mass depends on size</text>
    <rect x="245" y="84" width="163.4" height="20" rx="2" class="nv-bar-accent" />
    <text x="416" y="98" class="nv-val-strong">19%  (est. 0.20)</text>

    <!-- Row 3: Wiggles -->
    <text x="230" y="140" text-anchor="end" class="nv-label-strong">Non-circular motions 2&times;</text>
    <rect x="245" y="126" width="197.8" height="20" rx="2" class="nv-bar-accent" />
    <text x="451" y="140" class="nv-val-strong">23%  (est. 0.21)</text>

    <!-- Row 4: Errors -->
    <text x="230" y="182" text-anchor="end" class="nv-label-strong">Catalogue errors 1.5&times; too small</text>
    <rect x="245" y="168" width="326.8" height="20" rx="2" class="nv-bar-danger" />
    <text x="580" y="182" class="nv-val-strong">38%  (est. 0.31)</text>

    <g class="nv-axis" transform="translate(0, 218)">
      <text x="245" text-anchor="middle">0%</text>
      <text x="331" text-anchor="middle">10%</text>
      <text x="417" text-anchor="middle">20%</text>
      <text x="503" text-anchor="middle">30%</text>
      <text x="589" text-anchor="middle">40%</text>
      <text x="675" text-anchor="middle">50%</text>
    </g>
    <text x="460" y="240" text-anchor="middle" class="nv-axis-title">False-alarm rate on slaved universes (300 universes / stress test)</text>
  </svg>
  <figcaption>
    <strong>Figure 3.</strong> Attention network evaluated under out-of-distribution perturbations not seen during training. Underestimated catalogue errors look indistinguishable from hidden halo scatter. On pure <code>law</code> universes, false alarms stayed at 0% (1.5&times; errors) and 1% (2&times; non-circular motions).
  </figcaption>
</figure>

| Stress test (attention, 300 universes) | `law` ($s=0$) | `slaved` ($s=0$) | `halo` ($s=1$) |
| :--- | :---: | :---: | :---: |
| Halo mass also set by galaxy size | — | est. `0.20` (`0.10–0.52`), **19%** false alarms | est. `1.04` (`0.55–1.21`), **88%** detected |
| Non-circular motions doubled | est. `-0.00`, **1%** false alarms | est. `0.21` (`0.09–0.57`), **23%** false alarms | est. `1.03` (`0.62–1.21`), **90%** detected |
| Catalogue errors 1.5&times; too small | est. `-0.00`, **0%** false alarms | est. `0.31` (`0.12–0.74`), **38%** false alarms | est. `1.08` (`0.67–1.22`), **94%** detected |

!!! warning "Why this blocks unblinding"
    An underestimated error bar or unmodelled galaxy-size dependence mimics hidden information. The training simulator must span far broader error models, halo shapes, and selection effects—and be tested against a full hierarchical Bayesian fit—before any measured velocity is opened.

## Raw output

??? note "Verbatim output: results/2026-12-30-feasibility.txt"
    ```text
    Networks: 6,000 steps, 400 test universes per case (300 for stress tests). 30 December 2026.

    attention 0 5 s loss 0.12
    attention 1000 84 s loss -0.77
    attention 2000 166 s loss -1.236
    attention 3000 248 s loss -1.224
    attention 4000 334 s loss -1.463
    attention 5000 412 s loss -1.696
    attention 5999 495 s loss -1.891
    attention  law         estimate -0.00  16-84% -0.00-0.00
    attention  law+field   estimate 0.00  16-84% -0.00-0.00
    attention  slaved      estimate 0.11  16-84% 0.06-0.24
    attention  halo s=0.5  estimate 0.26  16-84% 0.12-0.69
    attention  halo s=1    estimate 0.95  16-84% 0.47-1.16
    attention  5% false alarms on law: detects s=1 in 1.00, s=0.5 in 1.00
    attention  5% false alarms on law+field: detects s=1 in 1.00, s=0.5 in 1.00
    attention  5% false alarms on slaved: detects s=1 in 0.84, s=0.5 in 0.29

    pooling 0 4 s loss 0.129
    pooling 1000 56 s loss -0.801
    pooling 2000 112 s loss 0.403
    pooling 3000 165 s loss -0.793
    pooling 4000 219 s loss -1.242
    pooling 5000 274 s loss -1.455
    pooling 5999 356 s loss -1.529
    pooling    law         estimate 0.00  16-84% -0.00-0.00
    pooling    law+field   estimate 0.00  16-84% -0.00-0.00
    pooling    slaved      estimate 0.37  16-84% 0.23-0.55
    pooling    halo s=0.5  estimate 0.43  16-84% 0.29-0.57
    pooling    halo s=1    estimate 0.54  16-84% 0.40-0.70
    pooling    5% false alarms on law: detects s=1 in 1.00, s=0.5 in 1.00
    pooling    5% false alarms on law+field: detects s=1 in 1.00, s=0.5 in 1.00
    pooling    5% false alarms on slaved: detects s=1 in 0.17, s=0.5 in 0.07

    Stress tests (attention network, retrained with the same seed)
    halo mass also set by galaxy size: slaved s=0 estimate 0.20 (0.10-0.52), above threshold 0.19
    halo mass also set by galaxy size: halo s=1 estimate 1.04 (0.55-1.21), above threshold 0.88
    catalogue errors 1.5x too small: law s=0 estimate -0.00, above threshold 0.00
    catalogue errors 1.5x too small: slaved s=0 estimate 0.31 (0.12-0.74), above threshold 0.38
    catalogue errors 1.5x too small: halo s=1 estimate 1.08 (0.67-1.22), above threshold 0.94
    non-circular motions doubled: law s=0 estimate -0.00, above threshold 0.01
    non-circular motions doubled: slaved s=0 estimate 0.21 (0.09-0.57), above threshold 0.23
    non-circular motions doubled: halo s=1 estimate 1.03 (0.62-1.21), above threshold 0.90

    Simple fit, 40 test universes per case
    law s estimate 0.05 (0.03-0.22)
    slaved s estimate 1.54 (1.26-1.96)
    halo s=0.5 s estimate 1.64 (1.39-2.04)
    halo s=1 s estimate 1.91 (1.65-2.26)
    5% false alarms on slaved: detects s=1 0.20, s=0.5 0.10
    ```
