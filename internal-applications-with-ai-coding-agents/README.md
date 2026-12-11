# Internal Applications with AI Coding Agents

[Original post](https://rolanfonseca.com/index.php/projects/internal-applications-with-ai-coding-agents/)

<img width="720" height="480" src="images/juanjo-jaramillo-mZnx9429i94-unsplash-1024x683.jpg" class="attachment-large size-large" alt="Internal Applications with AI Coding Agents" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Work project · Software development<br />
<strong>Tools:</strong> Docker, databases, back end, front end, JavaScript, HTML, self-hosted Git, AI coding agents</p>
<h2>Overview</h2>
<p>Off-the-shelf software rarely fits how a specific healthcare operation actually works. I develop internal applications for the company that fill those gaps: tools that assist with sending providers to visit patients, and that keep track of patients and the times of their visits.</p>
<p>These are full applications, with a database, a back end, a front end and containerized deployment. I build them with AI coding agents such as Claude Code or OpenCode, and I review, test and take responsibility for everything that ships.</p>
<figure id="attachment_471" aria-describedby="caption-attachment-471" style="width: 901px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261130_212735-e1796092314754.png" alt="" width="901" height="450" class="size-full wp-image-471" /><figcaption id="caption-attachment-471" class="wp-caption-text">[SCREENSHOT: example app screen]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Tools shaped around the company&#8217;s real workflows</li>
<li>Less manual coordination of provider visits</li>
<li>Reliable records of visits and times</li>
<li>Self-hosted and maintainable by a small team</li>
</ul>
<h2>What I built</h2>
<ul>
<li>Web applications with a database, back end and front end</li>
<li>Provider-to-patient visit routing</li>
<li>Tracking of patients and visit times</li>
<li>Docker containers for repeatable deployment</li>
</ul>
<h2>Supporting infrastructure</h2>
<p>I run a self-hosted Git server so source code, history and review live inside our own infrastructure instead of a public service. That keeps the code private and gives the team proper version control.</p>
<h2>How I work</h2>
<ol>
<li>Start from the workflow with the people who use it</li>
<li>Use an AI coding agent to speed up drafting and iteration</li>
<li>Review and test the output, with particular attention to anything touching data</li>
<li>Package in containers, deploy and monitor</li>
</ol>
<h2>Lessons learned</h2>
<ul>
<li>Small purpose-built tools beat forcing a workflow into generic software</li>
<li>AI agents speed up development, but human review and testing are non-negotiable</li>
<li>Version control inside your own infrastructure matters for sensitive projects</li>
<li>Keep patient data out of demos and screenshots</li>
</ul>
