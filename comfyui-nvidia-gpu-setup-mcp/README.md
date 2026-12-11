# ComfyUI Nvidia GPU Setup &#038; MCP

[Original post](https://rolanfonseca.com/index.php/projects/comfyui-nvidia-gpu-setup-mcp/)

<img width="720" height="720" src="images/comfyui.webp" class="attachment-large size-large" alt="ComfyUI Nvidia GPU Setup &#038; MCP" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Local AI · Linux<br />
<strong>Tools:</strong> ComfyUI, ComfyUI-Manager, PyTorch (CUDA 13), SageAttention 2.2, Triton, uv, CUDA toolkit, Node.js, MCP server, Fedora Linux</p>
<h2>Overview</h2>
<p>ComfyUI is a node-based tool for image, video and audio generation. I wanted a complete, fast installation on my workstation (Fedora Linux, RTX 5070 Ti with 16 GB of VRAM) that <strong>AI agents can drive through MCP</strong>, so I can ask an agent to build and run a workflow instead of wiring nodes myself.</p>
<p>The catch: the 5070 Ti uses NVIDIA&#8217;s newest architecture (Blackwell), so prebuilt packages didn&#8217;t exist for several pieces, and some had to be compiled from source. An AI coding agent did most of the typing, but I directed the work and documented it.</p>
<figure id="attachment_521" aria-describedby="caption-attachment-521" style="width: 1229px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261206_221231-scaled-e1796613287599.png" alt="" width="1229" height="550" class="size-full wp-image-521" /><figcaption id="caption-attachment-521" class="wp-caption-text">[SCREENSHOT: ComfyUI running with a workflow open]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>A clean ComfyUI install that doesn&#8217;t touch the system Python</li>
<li>SageAttention for a 2-5x faster attention step</li>
<li>An MCP server so Claude Code and OpenCode can control ComfyUI</li>
<li>Launcher and update scripts that print enough diagnostics to troubleshoot from a copy-paste</li>
</ul>
<h2>Architecture</h2>
<ul>
<li><strong>Isolated Python 3.12 environment</strong> created with <code>uv</code>, because the system Python was too new for the ML ecosystem</li>
<li><strong>PyTorch built for CUDA 13</strong>, which includes Blackwell support</li>
<li><strong>ComfyUI-Manager</strong> for installing and updating custom nodes</li>
<li><strong>SageAttention compiled from source</strong> for this GPU only</li>
<li><strong>comfyui-mcp</strong> running through Node.js, registered in both AI clients</li>
<li><strong>Launcher and updater scripts</strong> with desktop shortcuts</li>
</ul>
<h2>Steps</h2>
<ol>
<li>Cloned ComfyUI and created the isolated environment</li>
<li>Installed PyTorch and confirmed the GPU&#8217;s architecture was in the supported list</li>
<li>Installed ComfyUI&#8217;s dependencies and verified the web UI loaded</li>
<li>Installed ComfyUI-Manager</li>
<li>Installed the CUDA toolkit from NVIDIA&#8217;s repository and compiled SageAttention</li>
<li>Installed Node.js and the MCP server, then registered it with the AI clients</li>
<li>Wrote the launcher and updater scripts, plus a 1,500+ line technical guide</li>
</ol>
<h2>Problems solved</h2>
<table style="border-collapse:collapse;width:100%;margin:16px 0">
<thead>
<tr>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Problem</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Cause</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Fix</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Python too new for ML packages</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Newest Fedora ships Python 3.14</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Isolated 3.12 environment with uv</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">No SageAttention for Linux</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Prebuilt packages exist only for Windows</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Compiled from the source repository</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Compiler error</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">System GCC newer than the CUDA compiler supports</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Compiler override flag for the build</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Missing header files</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">CUDA development packages not installed</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Installed the needed dev packages</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Package names not found</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">New version-suffixed naming</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Looked up the real names in the repo</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Fedora&#8217;s new package manager</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Command syntax changed</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Used the new syntax</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Fake import error after build</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Test ran inside the build folder</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Re-tested from a neutral folder</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Double-clicking a script showed nothing</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The file manager ran it in the background</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Desktop launchers that open a terminal</td>
</tr>
</tbody>
</table>
<h2>The update script</h2>
<p>The riskiest part is SageAttention: any PyTorch update can break it. The updater checks whether it still imports. If it doesn&#8217;t, it rebuilds it automatically with the settings that worked before. If it does, it skips the 10-15 minute build.</p>
<h2>Results</h2>
<ul>
<li>A working ComfyUI with a compiled attention accelerator</li>
<li>AI agents that can generate images, manage models and debug workflows through MCP</li>
<li>One-click launch and update, with diagnostics that make support easy</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Brand-new hardware means compiling from source. Plan for it</li>
<li>Isolate the Python environment and the install stays recoverable</li>
<li>Print diagnostics from every script. They turn troubleshooting into copy and paste</li>
<li>Test from a neutral folder, or a false failure can send you down the wrong path</li>
<li>Document as you go. The guide pays for itself the first time something breaks</li>
</ul>
