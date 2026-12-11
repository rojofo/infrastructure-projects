# MoE Frontier Model on one GPU

[Original post](https://rolanfonseca.com/index.php/projects/moe-frontier-model-on-one-gpu/)

<img width="720" height="389" src="images/qwen38-flash-next-6a8e9b421224b719e8aa8490-1024x553.png" class="attachment-large size-large" alt="MoE Frontier Model on one GPU" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Local AI · Performance experiment<br />
<strong>Tools:</strong> InferSSD (open-source, llama.cpp-based engine), llama.cpp, CUDA, NVMe storage, Linux, systemd</p>
<h2>Overview</h2>
<p>Mixture-of-experts (MoE) models are huge on disk but only activate a small slice of their weights for each token. That raises a question: can a frontier-class MoE model run &#8220;kind of usably&#8221; on a single 16 GB consumer GPU if the experts that aren&#8217;t in use live somewhere cheaper?</p>
<p>I tested this with <strong>InferSSD</strong>, an open-source engine that keeps the hottest experts in GPU memory, the next tier in system RAM, and the rest on a fast SSD, streaming them in as needed. It was a proof of concept built to learn how the pieces behave, not a production service.</p>
<p>My test machine: Ryzen 7 5700X, 31 GB of RAM, an RTX 5070 Ti (16 GB), and several NVMe drives on different PCIe paths. That last detail turned out to matter a lot.</p>
<p>This project was briefly performed in a few hours, approximately a month ago approximately as a concept test and unfortunately, no pictures were taken of the project actually running, only documentation. And this article serves as a high level overview of that documentation and the project&#8217;s results. </p>
<h2>Goals</h2>
<ul>
<li>Find out whether a very large MoE model could run at ≥1 token/second on one consumer GPU</li>
<li>Understand where the bottleneck is (SSD, CPU, RAM or GPU)</li>
<li>Find the best model size for this hardware</li>
<li>Keep the whole experiment in one folder so it could be removed cleanly</li>
</ul>
<h2>Architecture</h2>
<ul>
<li><strong>GPU tier:</strong> hot experts cached in VRAM</li>
<li><strong>RAM tier:</strong> a large expert cache using spare system memory</li>
<li><strong>SSD tier:</strong> every other expert, read on demand</li>
<li>A planner measures the machine on first launch (CPU, memory, GPU, storage speed) and picks settings</li>
<li>The server ran inside a memory-capped systemd scope, and the chat endpoint stayed bound to localhost</li>
</ul>
<h2>What I did</h2>
<ol>
<li><strong>Audited the machine</strong> before touching anything: GPU driver, CUDA toolkit, compiler version, storage layout.</li>
<li><strong>Measured each drive</strong> with the engine&#8217;s own probe. The drive on the CPU&#8217;s PCIe lanes read at about 3.75 GB/s; the drive behind the motherboard chipset managed about 1.6 GB/s.</li>
<li><strong>Built the engine</strong> with a compiler version that CUDA accepts (the system&#8217;s newest GCC was rejected).</li>
<li><strong>Phase 1:</strong> ran a 175 GiB model (Qwen3.8-Flash-Next, Q8_0). Decode speed was 2.9 tokens/s on the slower drive and <strong>4.5 tokens/s</strong> on the fast one.</li>
<li><strong>Phase 2:</strong> with a newer engine release, ran a much smaller 35B-class MoE with about 3B active parameters (a Qwen3.8-35B-A3B distill, 21 GiB). Most experts now fit in VRAM and RAM.</li>
<li>Verified every downloaded file against its published checksum before using it.</li>
</ol>
<h2>Results</h2>
<table style="border-collapse:collapse;width:100%;margin:16px 0">
<thead>
<tr>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Run</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Model size</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Drive</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Decode speed</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Phase 1</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">119 GiB (Q4)</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">chipset NVMe</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">1.3 tok/s</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Phase 1</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">175 GiB (Q8)</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">chipset NVMe</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">2.9 tok/s</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Phase 1</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">175 GiB (Q8)</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">CPU-attached NVMe</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">4.5 tok/s</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Phase 2</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">21 GiB (35B-A3B)</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">chipset NVMe</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left"><strong>11.25 tok/s</strong></td>
</tr>
</tbody>
</table>
<h2>Problems solved</h2>
<ul>
<li><strong>Compiler mismatch:</strong> CUDA rejected the newest GCC; installed an older compiler just for the build.</li>
<li><strong>GPU tier refused to start:</strong> the old engine version refused to use the GPU when desktop processes were using it. The newer release fixed this.</li>
<li><strong>Unsupported model geometry:</strong> one model&#8217;s expert dimensions didn&#8217;t fit the GPU cache&#8217;s rules, so it had to run with the GPU tier off.</li>
<li><strong>Model failed to load:</strong> a community conversion carried an extra prediction layer the engine didn&#8217;t expect. I read the file headers, found the cause, and switched to a conversion without it.</li>
<li><strong>Slow downloads:</strong> single-stream downloads were throttled to under 1 MB/s. A resumable, multi-stream script got about 12 MB/s.</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Storage topology matters as much as drive speed. A &#8220;fast&#8221; NVMe behind the chipset was 2.4 times slower than one on CPU lanes.</li>
<li>Huge models stay slow on one GPU: each token needed roughly 0.5-1 GB of expert data, and no link here is fast enough. Small-active models whose hot experts fit in RAM and VRAM are a different regime entirely.</li>
<li>Read file headers before downloading hundreds of gigabytes.</li>
<li>Contain experiments in one folder so cleanup is one command. I removed the whole project when finished.</li>
<li>Benchmark cold and warm runs separately, because a checksum pass warms the cache and flatters the first number.</li>
</ul>
<h2>Takeaway</h2>
<p>A frontier-sized MoE won&#8217;t be fast on one 16 GB GPU, but a 35B-class MoE reached 11 tokens/s and answered coherently. That&#8217;s the practical sweet spot for this hardware.</p>
