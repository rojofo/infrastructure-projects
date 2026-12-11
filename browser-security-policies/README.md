# Browser Security Policies

[Original post](https://rolanfonseca.com/index.php/projects/browser-security-policies/)

<img width="720" height="405" src="images/BrowserSecurity-1024x576.jpg" class="attachment-large size-large" alt="Browser Security Policies" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Work project · Endpoint security · Configuration management<br />
<strong>Tools:</strong> Cloud-managed browser policies (Google Workspace Admin, Microsoft Edge), NinjaOne RMM, PowerShell</p>
<h2>Overview</h2>
<p>Browsers are where employees spend much of their day, and in a healthcare organization they are also a major path for data leaving the company and for threats coming in. Left on defaults, every computer&#8217;s browser behaves a little differently, and users can change settings that matter.</p>
<p>I deployed company-wide policies for <strong>Google Chrome, Microsoft Edge and Mozilla Firefox</strong> so all three browsers follow the same security configuration, no matter who uses the computer or which browser they prefer.</p>
<figure id="attachment_576" aria-describedby="caption-attachment-576" style="width: 1191px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261202_205537-scaled-e1796263732538-1.png" alt="" width="1191" height="600" class="size-full wp-image-576" /><figcaption id="caption-attachment-576" class="wp-caption-text">[SCREENSHOT: policy overview]</figcaption></figure>
<ul>
<li>A consistent security baseline across all three browsers</li>
<li>Policies that users can&#8217;t quietly undo</li>
<li>Deployment that is repeatable and needs no touching of individual computers</li>
<li>Support for the company&#8217;s single sign-on</li>
</ul>
<h2>Approach</h2>
<ul>
<li>Defined the settings once and aligned them across browsers, so one browser isn&#8217;t a weak spot</li>
<li><strong>Chrome:</strong> policies are managed in the cloud through the Google Workspace admin console. I used the RMM to push an enrollment token to every computer, which links each Chrome browser to the organization. Chrome then pulls its policies from the console on its own, so changes apply without touching any computer.</li>
<li><strong>Edge:</strong> also cloud-managed. When someone signs in to Edge with their work account, the browser picks up the policies right away.</li>
<li><strong>Firefox:</strong> pushed through the RMM as forced registry settings plus a policy file, mirroring the Chrome and Edge baseline wherever Firefox has an equivalent setting.</li>
<figure id="attachment_574" aria-describedby="caption-attachment-574" style="width: 1082px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261202_203449-scaled-e1796262491342-1.png" alt="" width="1082" height="600" class="size-full wp-image-574" /><figcaption id="caption-attachment-574" class="wp-caption-text">[SCREENSHOT: Example script to deploy the Chrome management token]</figcaption></figure>
<p><figure id="attachment_573" aria-describedby="caption-attachment-573" style="width: 1154px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261202_203627-scaled-e1796262744807-1.png" alt="" width="1154" height="500" class="size-full wp-image-573" /><figcaption id="caption-attachment-573" class="wp-caption-text">[SCREENSHOT: Example script to force sync the Edge cloud policies]</figcaption></figure>[/caption]</p>
<li>For Firefox, wrote a deployment script that applies the policies as forced registry settings and runs unattended through the RMM</li>
<li>Documented what the script does, so another administrator can understand and maintain it</li>
</ul>
<h2>Why Firefox is handled differently</h2>
<p>Chrome and Edge are managed from the cloud, so they need only a one-time link to the organization. Firefox has no equivalent console in this setup, so a script handles it. It runs unattended through the RMM at the highest privilege level and does three things:</p>
<ol>
<li>Finds where Firefox is installed (and exits cleanly if it isn&#8217;t)</li>
<li>Applies the simple settings as forced registry values</li>
<li>Writes the more complex settings to Firefox&#8217;s policy file</li>
</ol>
<p>The script is safe to run repeatedly and prints a clear status for each step. Afterward, a technician can confirm the result on any computer from Firefox&#8217;s built-in policy page.</p>
<figure id="attachment_575" aria-describedby="caption-attachment-575" style="width: 1009px" class="wp-caption alignleft"><img loading="lazy" decoding="async" src="images/Screenshot_20261202_203801-scaled-e1796262879602-1.png" alt="" width="1009" height="500" class="size-full wp-image-575" /><figcaption id="caption-attachment-575" class="wp-caption-text">[SCREENSHOT: Example script to deploy the Firefox local policies]</figcaption></figure>
<h2>Challenges</h2>
<ul>
<li>Keeping three different policy systems aligned so users get similar behavior everywhere</li>
<li>Making the script safe to run repeatedly on computers in any state</li>
<li>Making sure security settings didn&#8217;t break sign-in to business applications</li>
<li><strong>A silent failure:</strong> Firefox quietly ignores a policy file saved with a hidden byte-order mark, which older PowerShell versions add by default. The script now writes the file without it and verifies the result</li>
</ul>
<h2>Results</h2>
<ul>
<li>One standard configuration across the company&#8217;s browsers</li>
<li>Faster onboarding, because a new computer picks up the policies automatically</li>
<li>A written deployment guide the team can reuse</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Browsers are an endpoint, so manage them like one</li>
<li>Make deployment scripts idempotent so running them twice is harmless</li>
<li>Verify, don&#8217;t assume. A config file that is ignored silently looks the same as one that works</li>
<li>Document every script as if someone else will inherit it</li>
<li>Centralized management turns a security baseline into something enforceable</li>
</ul>
