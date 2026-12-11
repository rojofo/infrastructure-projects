# ProxMox HomeLab Tiered Backups

[Original post](https://rolanfonseca.com/index.php/projects/431/)

<img width="600" height="600" src="images/stsmall507x507-pad600x600f8f8f8.jpg" class="attachment-large size-large" alt="ProxMox HomeLab Tiered Backups" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Virtualization · Backup &amp; recovery<br />
<strong>Tools:</strong> Proxmox VE, Proxmox Backup Server (PBS), rsync, LVM, cron, NUT/UPS, Telegram alerts</p>
<h2>Overview</h2>
<p>I run most of my self-hosted services on a Proxmox virtualization platform at home. It started as a way to learn enterprise-style infrastructure on hardware I own, and it grew into the place where my cloud storage, password manager, media server, camera system and local AI services all live. Every host and VM follows a Greek mythology naming convention, which keeps a growing fleet easy to talk about.</p>
<p>Once real data lived on it, the question changed from &#8220;does it work?&#8221; to &#8220;what happens when something fails?&#8221; I built a dedicated backup server on separate hardware and designed a tiered strategy so the most important systems are protected most aggressively, without filling disks with data I can easily re-download.</p>
<figure id="attachment_432" aria-describedby="caption-attachment-432" style="width: 1490px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261126_201740-e1795742993891.png" alt="" width="1490" height="920" class="size-full wp-image-432" /><figcaption id="caption-attachment-432" class="wp-caption-text">SCREENSHOT: Proxmox VE dashboard showing the VM list</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Run services on a proper hypervisor instead of loose machines</li>
<li>Survive any single disk failure with a tested recovery path</li>
<li>Keep backups small and fast by protecting only what matters</li>
<li>Get notified when something breaks, not discover it later</li>
</ul>
<h2>Architecture (high level)</h2>
<ul>
<li><strong>Compute node:</strong> Proxmox VE host running all VMs, with a GPU passed through to one VM for AI and media work</li>
<li><strong>Backup node:</strong> a separate Proxmox Backup Server so one machine failing doesn&#8217;t take the backups with it</li>
<li><strong>Power:</strong> a UPS with graceful-shutdown software on both servers</li>
<li><strong>Alerting:</strong> Telegram notifications for backup and health events</li>
</ul>
<h2>The 3-tier backup design</h2>
<table style="border-collapse:collapse;width:100%;margin:16px 0">
<thead>
<tr>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">Tier</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">What it covers</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">Schedule</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">Retention</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">1 – Critical</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Password manager, home automation, networking VM</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Daily or weekly</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Longest (months)</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">2 – Files</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Cloud storage VM, file server VM</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Daily or weekly</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Medium</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">3 – Bulk</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">GPU/AI VM, game server</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Weekly</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Short (about 4 weeks)</td>
</tr>
</tbody>
</table>
<p><strong>Why tiers?</strong> Not everything deserves the same protection. A password manager needs deep history; a game server can be rebuilt. Each tier lives on a different datastore (fast SSD, boot-drive datastore, large HDD), which also matches each workload&#8217;s size and speed needs. Disks holding easily re-downloadable data (media, offline copies) have backup turned <strong>off</strong>, which keeps nightly jobs small.</p>
<figure id="attachment_433" aria-describedby="caption-attachment-433" style="width: 905px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261126_201532-e1795743041792.png" alt="" width="905" height="1270" class="size-full wp-image-433" /><figcaption id="caption-attachment-433" class="wp-caption-text">SCREENSHOT: PBS datastores list</figcaption></figure>
<figure id="attachment_436" aria-describedby="caption-attachment-436" style="width: 900px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261126_202218-e1795743096572.png" alt="" width="900" height="289" class="size-full wp-image-436" /><figcaption id="caption-attachment-436" class="wp-caption-text">SCREENSHOT: backup job schedule and retention settings</figcaption></figure>
<h2>Custom boot-disk clone script</h2>
<p>The backup server&#8217;s own boot disk was a single point of failure. My first approach, a <code>dd</code> clone, copied everything and took hours. I replaced it with an <strong>rsync + LVM</strong> script that clones to a spare HDD:</p>
<ul>
<li><code>--one-file-system</code> automatically skips the separately mounted datastores</li>
<li>Runs weekly from cron and finishes in minutes</li>
<li>Logs to a file so I can check it quickly</li>
</ul>
<p><strong>Problems I fixed along the way</strong></p>
<ul>
<li>Duplicate LVM physical-volume UUIDs after the dd clone, solved by creating a fresh volume group</li>
<li>rsync wasn&#8217;t installed on the host, so the first runs failed</li>
<li>Cron ran with a minimal <code>PATH</code> and failed silently, solved by setting <code>PATH</code> at the top of the script</li>
</ul>
<h2>Diagnosing a SMART alert</h2>
<p>A small boot SSD reported thousands of ATA errors. Reading the full SMART log showed the errors clustered at boot time, while the drive showed 100% life remaining and passed every self-test. That pointed to <strong>SATA link negotiation (a cable issue)</strong> rather than a failing drive, so the fix was a cable swap, not a replacement.</p>
<h2>Lessons learned</h2>
<ul>
<li>Tier your backups; protect critical systems most</li>
<li>Protect the backup server too, not just the machines it backs up</li>
<li>Exclude easily recreated data to keep backups cheap</li>
<li>Read the whole SMART log before replacing hardware</li>
<li>Writing things down as I go paid off in my next recovery (see the SSD failure post)</li>
</ul>
