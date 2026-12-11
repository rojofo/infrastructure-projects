# Local AI Inference Stack

[Original post](https://rolanfonseca.com/index.php/projects/local-ai-inference-stack/)

<img width="720" height="313" src="images/images.png" class="attachment-large size-large" alt="Local AI Inference Stack" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Local AI<br />
<strong>Tools:</strong> llama.cpp (CUDA), llama-swap, Open WebUI, PowerShell, Windows, NVIDIA RTX 5070 Ti (16 GB)</p>
<h2>Overview</h2>
<p>I wanted to run large language models entirely on hardware I own: private, usable offline, and free of per-token costs and data-sharing concerns. My desktop has an RTX 5070 Ti with 16 GB of VRAM, enough for capable mid-sized models if the setup is done carefully.</p>
<p>The stack uses llama.cpp to run the models, llama-swap to load and unload them on demand, and Open WebUI as a friendly chat interface. Everything is exposed through an OpenAI-compatible API, so any other tool can plug into it.</p>
<figure id="attachment_466" aria-describedby="caption-attachment-466" style="width: 800px" class="wp-caption alignleft"><img decoding="async" src="images/1775785632831_image-e1796091479640.jpg" alt="" width="800" height="170" class="size-full wp-image-466" /><figcaption id="caption-attachment-466" class="wp-caption-text">[SCREENSHOT: The local model present in llama swap]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Private, offline-capable AI with no cloud dependency</li>
<li>Switch between several models without manual restarts</li>
<li>One standard endpoint that other tools and agents can use</li>
</ul>
<h2>Architecture</h2>
<ul>
<li><strong>llama.cpp</strong>, built with CUDA for the RTX 5070 Ti (Blackwell architecture, compute capability 12.0)</li>
<li><strong>llama-swap</strong>, a proxy that starts the right model when a request arrives and stops the previous one</li>
<li><strong>Open WebUI</strong>, connected through an OpenAI-type connection</li>
<li><strong>A PowerShell startup script</strong> that cleans up stale processes and launches everything in order</li>
</ul>
<figure id="attachment_465" aria-describedby="caption-attachment-465" style="width: 816px" class="wp-caption alignleft"><img decoding="async" src="images/llama_swap_system_flow_public_v2-scaled-e1796091300651.png" alt="" width="816" height="600" class="size-full wp-image-465" /><figcaption id="caption-attachment-465" class="wp-caption-text">[SCREENSHOT: simple diagram, model server → swap proxy → web UI]</figcaption></figure>
<h2>Steps</h2>
<ol>
<li>Build llama.cpp with CUDA support for the new GPU architecture</li>
<li>Define each model and its settings in the llama-swap configuration</li>
<li>Write a startup script to launch and manage both processes</li>
<li>Connect Open WebUI to the OpenAI-compatible endpoint</li>
<li>Test each model and tune context size and GPU offload</li>
</ol>
<h2>Problems I solved</h2>
<ul>
<li><strong>CUDA paths:</strong> the new GPU generation needed the toolkit path set correctly and a library file renamed so it would load</li>
<li><strong>Port conflicts:</strong> Windows&#8217; Hyper-V dynamically reserves port ranges, which kept breaking my chosen port, so I settled on one outside those ranges</li>
<li><strong>YAML quirks:</strong> multi-line command entries made one flag swallow the next, so each command became a single line</li>
<li><strong>VRAM limits:</strong> a model that was slightly too big spilled into system memory and slowed down, so I picked a smaller quantization that fits fully on the GPU</li>
<li><strong>Context size:</strong> raised from the default to a larger window, leaving headroom for the memory cache</li>
</ul>
<h2>How it&#8217;s used</h2>
<ul>
<li>Daily chat and experimentation through Open WebUI</li>
<li>Backend for my self-hosted small AI agents</li>
<li>Works alongside a GPU VM in my homelab for other workloads</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>New GPU generations bring build-flag and path surprises</li>
<li>A swap proxy makes one 16 GB GPU behave like several models</li>
<li>Quantization choice matters as much as model choice</li>
<li>Standard API compatibility lets every tool plug in</li>
</ul>
