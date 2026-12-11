# Self Hosted Photos &#038; Smart Home

[Original post](https://rolanfonseca.com/index.php/projects/self-hosted-photos-smart-home/)

<img width="720" height="720" src="images/Futuristic-Split-Tech-Emblem-1024x1024.png" class="attachment-large size-large" alt="Self Hosted Photos &#038; Smart Home" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal projects · Homelab · Self-hosting<br />
<strong>Tools:</strong> Immich, Home Assistant OS, Proxmox, Docker, GPU passthrough</p>
<h2>Overview</h2>
<p>Alongside my larger homelab projects, I run a few smaller services I use regularly. Each one replaces a cloud service. They also show two different deployment styles: container-based and appliance image.</p>
<h2>Immich: my own photo library</h2>
<p>Immich is an open-source alternative to Google Photos. It gives me automatic phone backup, a timeline, search and face grouping, with the library on my own storage.</p>
<p><strong>How I deployed it</strong></p>
<ul>
<li>Created a dedicated virtual machine and installed Docker</li>
<li>Downloaded the project&#8217;s official Docker Compose file and settings file</li>
<li>Set the storage location, a database password and my time zone</li>
<li>Started it with <code>docker compose up -d</code></li>
<li>Connected the mobile app and turned on automatic upload</li>
</ul>
<p><strong>Updating:</strong> pull the new images, restart the stack, then prune old images. It takes a couple of minutes.</p>
<figure id="attachment_527" aria-describedby="caption-attachment-527" style="width: 1241px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261208_014555-scaled-e1796712904503.png" alt="" width="1241" height="600" class="size-full wp-image-527" /><figcaption id="caption-attachment-527" class="wp-caption-text">[SCREENSHOT: Immich timeline view]</figcaption></figure>
<h2>Home Assistant: smart home hub</h2>
<p>Home Assistant is the central place for device integrations, dashboards and automations. I also use it to watch parts of my own infrastructure.</p>
<p><strong>How I deployed it</strong></p>
<ul>
<li>Downloaded the official Home Assistant OS virtual machine image</li>
<li>Imported it into Proxmox as a new VM</li>
<li>Completed onboarding in the browser, then added integrations and dashboards</li>
<li>Included the VM in my daily backup schedule</li>
</ul>
<figure id="attachment_528" aria-describedby="caption-attachment-528" style="width: 1250px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261208_015152-scaled-e1796712952792.png" alt="" width="1250" height="600" class="size-full wp-image-528" /><figcaption id="caption-attachment-528" class="wp-caption-text">[SCREENSHOT: Home Assistant dashboard]</figcaption></figure>
<h2>Why two deployment styles?</h2>
<ul>
<li><strong>Container (Immich):</strong> easy to update, easy to move, configuration lives in two files</li>
<li><strong>Appliance image (Home Assistant):</strong> the project supports it directly, with built-in add-ons and updates</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Use each project&#8217;s recommended install method; it makes upgrades painless</li>
<li>One VM per service keeps backups and recovery simple</li>
<li>Pin versions, and read release notes before big updates</li>
<li>Self-hosting only pays off if backups come with it</li>
</ul>
