# Self Hosted God&#8217;s Eye View

[Original post](https://rolanfonseca.com/index.php/projects/self-hosted-gods-eye-view/)

<img width="512" height="512" src="images/gods-eye-view.png" class="attachment-large size-large" alt="Self Hosted God&#8217;s Eye View" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Homelab · Self-hosting · Open source<br />
<strong>Tools:</strong> Proxmox, Debian, Docker Compose, Caddy (reverse proxy), CesiumJS-based web app, AI voice/chat integration</p>
<h2>Overview</h2>
<p>God&#8217;s Eye View is an open-source project that shows live public data on a 3D globe in the browser: aircraft, satellites, earthquakes, cameras, weather and more. It also has voice and chat control through an AI provider.</p>
<p>I wanted to run it on my own infrastructure instead of opening a hosted demo, and to learn how a modern JavaScript app behaves when it sits behind a reverse proxy. I deployed it on a dedicated virtual machine and wrote a full rebuild-and-troubleshoot guide as I went.</p>
<figure id="attachment_503" aria-describedby="caption-attachment-503" style="width: 1217px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261202_221151-scaled-e1796267988471.png" alt="" width="1217" height="600" class="size-full wp-image-503" /><figcaption id="caption-attachment-503" class="wp-caption-text">[SCREENSHOT: the globe with aircraft and satellite layers on]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Run the app on its own VM, isolated from my other services</li>
<li>Reach it over HTTPS through a reverse proxy</li>
<li>Enable the AI voice and chat features</li>
<li>Know the real disk and resource footprint</li>
<li>Document the build so it can be recreated from scratch</li>
</ul>
<h2>Architecture</h2>
<ul>
<li><strong>Dedicated VM</strong> on Proxmox running Debian 13</li>
<li><strong>Docker Compose</strong> running the app in a container</li>
<li><strong>Caddy</strong> as the reverse proxy in front of it</li>
<li><strong>Public data feeds</strong> pulled from the internet, plus an AI provider for voice and chat</li>
<li>Secrets kept in a protected settings file and never recorded in documentation</li>
</ul>
<h2>Steps</h2>
<ol>
<li>Sized the project before installing by testing a clone and measuring dependencies</li>
<li>Created the VM and installed Debian and Docker from the official repository</li>
<li>Cloned the project and built the container</li>
<li>Tested access privately first, before putting anything in front of it</li>
<li>Installed the reverse proxy and put the app behind it</li>
<li>Added the AI provider key and verified voice and chat</li>
<li>Ran a verification checklist and wrote the deployment guide</li>
</ol>
<figure id="attachment_504" aria-describedby="caption-attachment-504" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261202_221746-e1796268011400.png" alt="" width="1100" height="186" class="size-full wp-image-504" /><figcaption id="caption-attachment-504" class="wp-caption-text">[SCREENSHOT: container status and the app running]</figcaption></figure>
<h2>Measured footprint</h2>
<table style="border-collapse:collapse;width:100%;margin:16px 0">
<thead>
<tr>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">Component</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">Size</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Docker image</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">about 1.5 GB</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Dependencies volume</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">about 0.5 GB</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Build cache</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">about 1.7 GB</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Source with history</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">about 0.4 GB</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left"><strong>Total</strong></td>
<td style="border:1px solid #ccc;padding:8px;text-align:left"><strong>about 4.1 GB</strong></td>
</tr>
</tbody>
</table>
<p>My estimate beforehand was 1-2 GB. The difference came from the build cache and a full-history clone, a good reminder to measure instead of guess.</p>
<h2>Problems solved</h2>
<ul>
<li><strong>Chat failed behind the proxy.</strong> The cause wasn&#8217;t the AI provider. The app has its own request checks that reject some proxied traffic, so I adjusted how the proxy forwards requests and the problem went away.</li>
<li><strong>Directive name differences between proxy versions.</strong> The installed version spelled one setting differently from current docs.</li>
<li><strong>A feature hidden when accessed through the proxy.</strong> I traced it to the same request checks and documented it.</li>
<li><strong>Keeping the API key out of the shell history.</strong> I entered it with a silent prompt and set tight file permissions.</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Read the app&#8217;s security notes before putting it behind a proxy</li>
<li>Measure real disk use after the build</li>
<li>Test privately first, then expose</li>
<li>Document the fixes as well as the steps. The fixes are the valuable part</li>
<li>Set a spending limit with any AI provider before adding its key</li>
</ul>
