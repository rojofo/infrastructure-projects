# Self hosted NetBird &#8211; Zero Trust SD Networking &#038; VPN

[Original post](https://rolanfonseca.com/index.php/projects/self-hosted-netbird-zero-trust-sd-networking-vpn/)

<img width="400" height="400" src="images/icon.webp" class="attachment-large size-large" alt="Self hosted NetBird &#8211; Zero Trust SD Networking &#038; VPN" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Networking · Zero Trust<br />
<strong>Tools:</strong> NetBird (self-hosted), small cloud VPS, exit node, DNS</p>
<h2>Overview</h2>
<p>I needed secure access to my home network from anywhere, plus a way to send all my traffic through my home connection when travelling or on public Wi-Fi. I had been using WireGuard, but it conflicted with router-level encryption I also wanted, so I moved to NetBird, a mesh VPN built on Zero Trust ideas: devices only reach what a policy explicitly allows.</p>
<p>I chose to <strong>self-host</strong> the NetBird control plane instead of using the vendor&#8217;s managed cloud. It costs a few dollars a month and keeps my connection metadata under my own control.</p>
<figure id="attachment_477" aria-describedby="caption-attachment-477" style="width: 1090px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261201_234456-scaled-e1796187069905.png" alt="" width="1090" height="500" class="size-full wp-image-477" /><figcaption id="caption-attachment-477" class="wp-caption-text">SCREENSHOT: NetBird peers dashboard</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Remote access without opening the home network to the internet</li>
<li>A full-traffic exit node for travel and public networks</li>
<li>Control over my own data by self-hosting</li>
<li>DNS that resolves internal names and doesn&#8217;t leak queries</li>
</ul>
<h2>Architecture (high level)</h2>
<ul>
<li>A small cloud VPS runs the management server</li>
<li>A device on my home network is the <strong>exit node</strong></li>
<li>Phones and laptops join as peers</li>
<li>Access is controlled by <strong>groups and policies</strong>, not per-device rules</li>
</ul>
<figure id="attachment_478" aria-describedby="caption-attachment-478" style="width: 1090px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261201_234804-scaled-e1796187127616.png" alt="" width="1090" height="500" class="size-full wp-image-478" /><figcaption id="caption-attachment-478" class="wp-caption-text">SCREENSHOT: access policy and groups page</figcaption></figure>
<h2>Steps</h2>
<ol>
<li>Deploy the management server on a small VPS</li>
<li>Enroll the home exit node and approve its routes</li>
<li>Enroll client devices and place them in groups</li>
<li>Configure DNS: internal names go to my local resolver, with split DNS for the rest</li>
<li>Test that traffic actually leaves through the home connection, and check for DNS leaks</li>
</ol>
<h2>Cost decision</h2>
<p>The VPS had been covered by cloud credits that were about to run out. I compared providers and settled on the smallest plan that met my needs (2 vCPUs and at least 20 GB of storage), saving a few dollars a month and staying with the same provider to keep migration simple.</p>
<h2>Notes</h2>
<ul>
<li>IPv6 traffic is blocked on exit nodes to prevent leaks</li>
<li>Traffic appears to come from the home connection, which is what I want for safety on untrusted networks</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Self-hosting the control plane is cheap and keeps data private</li>
<li>Test for DNS leaks, not just connectivity</li>
<li>Group-based policies scale better than per-device rules</li>
<li>Decide hosting costs before credits run out</li>
</ul>
