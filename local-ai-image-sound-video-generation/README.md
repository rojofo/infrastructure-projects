# Local AI Image, Sound &#038; Video Generation

[Original post](https://rolanfonseca.com/index.php/projects/local-ai-image-sound-video-generation/)

<img width="720" height="405" src="images/nvidia-dgx-spark-panels-ari-1024x576.jpg" class="attachment-large size-large" alt="Local AI Image, Sound &#038; Video Generation" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Generative AI · Data sovereignty<br />
<strong>Tools:</strong> ComfyUI, Flux, Qwen image-edit models, AI video models, YuE (music), Qwen TTS (voice), Hyperframes, AI coding agents, MCP servers</p>
<h2>Overview</h2>
<p>I try to run AI models on my own hardware whenever I can, mainly for <strong>data sovereignty</strong>: my prompts, images and ideas stay on machines I control, and I&#8217;m not dependent on a provider&#8217;s pricing, policies or availability. Image and video generation is where this matters most, because the models are demanding and the cloud alternatives are tempting.</p>
<p>My workstation has a 16 GB RTX 5070 Ti, which is enough for serious local image work when the workflow is tuned to fit it.</p>
<figure id="attachment_537" aria-describedby="caption-attachment-537" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261209_194447-scaled-e1796872488607.png" alt="" width="1100" height="530" class="size-full wp-image-537" /><figcaption id="caption-attachment-537" class="wp-caption-text">[SCREENSHOT: ComfyUI workflow graph]</figcaption></figure>
<h2>What I use</h2>
<ul>
<li><strong>ComfyUI</strong> as the main interface: a node graph where prompts, models, LoRAs and settings can be wired together and saved as repeatable workflows</li>
<li><strong>Image models</strong> including Flux, plus the Qwen image-edit family for editing existing images with instructions</li>
<li><strong>Video models</strong> for generating clips from prompts</li>
<li><strong>Hyperframes</strong> with AI agents to assemble videos, so an agent can build a video from a script instead of me editing by hand</li>
<li><strong>AI coding agents</strong> to automate repetitive parts of the pipeline</li>
</ul>
<figure id="attachment_539" aria-describedby="caption-attachment-539" style="width: 550px" class="wp-caption alignleft"><img decoding="async" src="images/Character3D_HQ_v2_00001_-e1796872318344.png" alt="" width="550" height="309" class="size-full wp-image-539" /><figcaption id="caption-attachment-539" class="wp-caption-text">[SCREENSHOT: sample output generated with Z-Image open source model]</figcaption></figure>
<h2>How I work</h2>
<ol>
<li>Experiment in ComfyUI with prompts, models and settings until a result is reliable</li>
<li>Save the working graph as a reusable workflow</li>
<li>Automate repetitive generation through agents and scripts</li>
<li>Keep training and experimentation tools separate from the daily-use workflow</li>
</ol>
<h2>Music and voice</h2>
<ul>
<li><strong>Music:</strong> <strong>YuE</strong>, an open-source music model that runs locally and generates instrumental soundtracks from text prompts. I check every track for stray vocals before using it.</li>
<li><strong>Voice:</strong> <strong>Qwen TTS</strong>, an open-source text-to-speech model. I clone my own voice and also create fully synthetic voices to narrate videos. I only clone my own voice; the synthetic voices are original.</li>
</ul>
<audio class="wp-audio-shortcode" id="audio-535-1" preload="none" style="width: 100%;" controls="controls"><source type="audio/mpeg" src="images/audio_minimax_music3_00001.mp3" /><a href="images/audio_minimax_music3_00001.mp3">https://rolanfonseca.com/wp-content/uploads/2026/12/audio_minimax_music3_00001.mp3</a></audio>
<p>The above sample audio was generated with the open source model Minimax Music 3</p>
<h2>Driven through MCP</h2>
<p>Most of these tools aren&#8217;t something I operate by hand. I connect them to AI agents through <strong>MCP servers</strong>, so an agent can call image, music and voice generation as tools. The agent writes the script, generates the assets, and a video tool assembles them. I describe what I want and review the result.</p>
<p>See also my posts on the ComfyUI build and the code-driven video workflow.</p>
<h2>Consistent characters and style</h2>
<p>I&#8217;ve explored pipelines for generating a consistent synthetic character across many images, training small LoRA adapters on a curated dataset, and matching a generated voice to the visuals. The challenge is keeping identity stable across prompts, which takes careful dataset curation and testing.</p>
<h2>Why local?</h2>
<ul>
<li><strong>Privacy:</strong> nothing leaves my network</li>
<li><strong>Cost:</strong> no per-image fees once the hardware is paid for</li>
<li><strong>Control:</strong> I choose the model, version and settings, and results are reproducible</li>
<li><strong>Learning:</strong> running models locally teaches things a hosted tool hides</li>
</ul>
<h2>Trade-offs I accept</h2>
<ul>
<li>Slower than the best cloud services for the largest models</li>
<li>Time spent on setup and troubleshooting</li>
<li>Only models that fit in 16 GB of VRAM, which pushes me toward efficient, quantized variants</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>A saved workflow beats an ad-hoc prompt</li>
<li>Hardware limits shape model choice more than hype does</li>
<li>Consistency across outputs matters more than any single great image</li>
</ul>
