# AI Gateway on AWS Bedrock

[Original post](https://rolanfonseca.com/index.php/projects/ai-gateway-on-aws-bedrock/)

<img width="720" height="453" src="images/Screenshot_20261210_023159-1024x644.png" class="attachment-large size-large" alt="AI Gateway on AWS Bedrock" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Work project · Cloud · AI · Identity<br />
<strong>Tools:</strong> AWS (EC2, IAM, Bedrock), Claude models, Docker, Docker Compose, PostgreSQL, Microsoft Entra ID (single sign-on)</p>
<h2>Overview</h2>
<p>At work Staff and IT wanted to use AI coding and productivity tools, but we needed the AI traffic to stay inside our own cloud account rather than flow to a third party. I built a <strong>gateway</strong> that lets staff sign in with their normal work account and use Claude Code (terminal) and Claude Desktop with Amazon Bedrock as the model provider.</p>
<p>Without a gateway, every user would need their own cloud credentials and hand-built configuration. With it, a user installs the app, clicks sign in, and starts working.</p>
<figure id="attachment_570" aria-describedby="caption-attachment-570" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/bedrock-gateway-architecture-e1796888050673.png" alt="" width="1100" height="534" class="size-full wp-image-570" /><figcaption id="caption-attachment-570" class="wp-caption-text">[SCREENSHOT: General architecture diagram]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Give staff AI tools through our own AWS account</li>
<li>Sign users in with existing work accounts, with no cloud keys on user machines</li>
<li>Make onboarding a one-step process</li>
<li>Track usage per user for cost visibility</li>
<li>Keep it cheap: about $21 a month in fixed cost, plus usage</li>
</ul>
<h2>Architecture (high level)</h2>
<ul>
<li>A small cloud server running the gateway in containers</li>
<li>A database for sessions and usage records</li>
<li>Single sign-on through the company&#8217;s Microsoft identity platform</li>
<li>Claude models served through Bedrock</li>
</ul>
<h2>What I did</h2>
<ol>
<li><strong>Planned the separation.</strong> The gateway is for productivity and development, kept apart from our clinical AI workload, with separate logs and maintenance.</li>
<li><strong>Built the server</strong> and connected it to the company&#8217;s sign-in system.</li>
<li><strong>Built a custom container image.</strong> No ready-made gateway image existed, because the gateway ships inside the Claude Code command-line tool. I wrote a Dockerfile that installs it and runs the gateway.</li>
<li><strong>Wrote the configuration and an update script</strong> so a rebuild takes about a minute.</li>
<li><strong>Connected the apps:</strong> documented how to point Claude Desktop and Claude Code at the gateway, plus a plan to push those settings to all computers.</li>
<li><strong>Documented everything</strong>, including disaster recovery (a 30 to 45 minute rebuild), user management and monitoring.</li>
</ol>
<h2>Problems solved</h2>
<ul>
<li><strong>No pre-built image:</strong> I built and maintained my own</li>
<li><strong>Throttled requests:</strong> model calls returned &#8220;too many tokens per day&#8221; errors because the account&#8217;s applied quotas were far below normal. I opened a support case with AWS and worked it through</li>
</ul>
<h2>Results</h2>
<ul>
<li>A working, documented gateway that routes Claude Code and Claude Desktop through our own AWS account</li>
<li>Sign-in with existing work credentials, with nothing to configure per user beyond one URL</li>
<li>Per-user usage records and a clear path to spend limits</li>
<li>A fixed monthly cost of roughly $21 plus pay-as-you-go model usage</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Check cloud service quotas on day one. Defaults aren&#8217;t guaranteed</li>
<li>Document design trade-offs as you make them</li>
<li>Pre-built images aren&#8217;t always available, and a short Dockerfile is often enough</li>
<li>Plan for disaster recovery before you need it</li>
</ul>
