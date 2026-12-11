# Self Hosted AI Agents

[Original post](https://rolanfonseca.com/index.php/projects/self-hosted-ai-agents/)

<img width="720" height="720" src="images/hermesagent-1024x1024.webp" class="attachment-large size-large" alt="Self Hosted AI Agents" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · AI agents · Security-minded automation<br />
<strong>Tools:</strong> OpenClaw, Hermes agent, local LLMs (llama.cpp / Ollama), Caddy, WhatsApp approvals</p>
<h2>Overview</h2>
<p>AI agents become far more useful when they can act: run commands, install software, and automate chores. They also become riskier. I wanted to learn how to run agents on my own infrastructure, driven by local models, in a way where I stay in control of anything impactful.</p>
<p>I deployed <strong>OpenClaw</strong> on its own VM and also run the <strong>Hermes</strong> agent, which is my day-to-day AI assistant. It handles email, drafts documents for me, and has its own virtual machine on my server to work in. Both use local language models from my AI stack, so prompts and data stay on hardware I own.</p>
<p><img decoding="async" src="images/Screenshot_20261210_013954-e1796885313689.png" alt="" width="1100" height="812" class="alignleft size-full wp-image-557" /><br />
<figure id="attachment_558" aria-describedby="caption-attachment-558" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261210_014042-e1796885375403.png" alt="" width="1100" height="158" class="size-full wp-image-558" /><figcaption id="caption-attachment-558" class="wp-caption-text">[SCREENSHOT: the agent control interface]</figcaption></figure></p>
<h2>Goals</h2>
<ul>
<li>Agents that can do real work on a machine</li>
<li>Human approval for anything with real impact</li>
<li>Local models for privacy, with no cloud dependency</li>
<li>A setup hardened against prompt injection</li>
</ul>
<h2>Design principles</h2>
<ul>
<li><strong>Approval-gated actions:</strong> the agent asks before running commands, and approval requests are forwarded to my phone through WhatsApp so I can approve from anywhere</li>
<li><strong>Limited reach:</strong> only I can message it, and file access is limited to a workspace folder</li>
<li><strong>Protected configuration:</strong> the agent can&#8217;t modify its own settings or spawn other sessions</li>
<li><strong>Encrypted access:</strong> the interface is only reachable through a TLS reverse proxy</li>
</ul>
<h2>What I learned about prompt injection</h2>
<p>The biggest risk isn&#8217;t a stranger messaging the agent. It&#8217;s <strong>indirect injection</strong>: the agent reads a web page or file containing hidden instructions and acts on them. I learned to think in layers: restrict who can talk to the agent, restrict what it can touch, require approval for actions, and limit what it can change about itself. Sandboxing is the next step I&#8217;d add for further blast-radius control.</p>
<h2>Problems solved</h2>
<ul>
<li><strong>Invalid configuration values:</strong> the agent&#8217;s documentation and my first guesses didn&#8217;t match the real schema, so I validated against error messages instead of assuming</li>
<li><strong>Approvals suddenly stopped:</strong> the VM ran out of disk space, which broke the messaging link. I expanded the virtual disk and grew the partition and filesystem online</li>
<li><strong>Re-linking messaging</strong> after the outage without a second screen</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Convenience and safety trade off, so decide which actions need a human</li>
<li>Read errors literally; configuration schemas are strict</li>
<li>Monitor disk space on small VMs</li>
<li>Local models make agents practical without sharing data with a third party</li>
</ul>
