# Minecraft Server Relay Proxy

[Original post](https://rolanfonseca.com/index.php/projects/minecraft-server-relay-proxy/)

<img width="720" height="720" src="images/Icon.png" class="attachment-large size-large" alt="Minecraft Server Relay Proxy" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Networking · Cloud<br />
<strong>Tools:</strong> HAProxy, socat, systemd, small cloud VM</p>
<h2>Overview</h2>
<p>I host a game server at home for friends. Rather than exposing my home network directly to the internet, I put a small cloud VM in front of it as the public entry point. <br />Players connect to the relay, and the relay forwards their traffic home.</p>
<p>It was a short project but a good exercise in comparing options on paper before building, then measuring what actually happened.</p>
<h2>Goals</h2>
<ul>
<li>Let friends reach the game server reliably</li>
<li>Avoid exposing the home network directly</li>
<li>Keep the monthly cost low</li>
</ul>
<h2>What I evaluated</h2>
<ul>
<li><strong>A cloud load balancer:</strong> ruled out, because it doesn&#8217;t give the isolation I wanted and costs more</li>
<li><strong>socat:</strong> the simplest possible forwarder</li>
<li><strong>HAProxy:</strong> my final choice, with a built-in stats page for monitoring</li>
<li><strong>Providers:</strong> I compared AWS, Oracle, Hetzner, DigitalOcean, Vultr and others on price and bandwidth, because outbound data costs add up for game traffic</li>
</ul>
<h2>Steps</h2>
<ol>
<li>Create the small cloud VM and open only the ports the game needs</li>
<li>Install HAProxy and configure forwarding</li>
<li>Run the services under systemd so they restart on failure</li>
<li>Enable the stats page for monitoring</li>
<li>Point DNS at the relay and test from outside</li>
</ol>
<figure id="attachment_496" aria-describedby="caption-attachment-496" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/minecraft-relay-architecture-e1796265220647.png" alt="" width="1100" height="485" class="size-full wp-image-496" /><figcaption id="caption-attachment-496" class="wp-caption-text">[SCREENSHOT: diagram of players, public relay, and home game server]</figcaption></figure>
<h2>Problems solved</h2>
<ul>
<li><strong>DNS resolution issues</strong> on the Linux relay, fixed by correcting the resolver configuration</li>
<li><strong>Stats page not loading</strong>, traced to the cloud firewall rules</li>
<li><strong>Slow speeds</strong> when I also routed a VPN through the relay, caused by the double hop. I removed the VPN from the relay and kept it for game traffic only</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Test a design on paper against what the product actually does</li>
<li>Don&#8217;t send everything through one hop when only one service needs it</li>
<li>Measure bandwidth before paying for more</li>
</ul>
