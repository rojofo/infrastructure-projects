# SSD Failure Recovery

[Original post](https://rolanfonseca.com/index.php/projects/ssd-failure-recovery/)

<img width="720" height="704" src="images/siyuan-hu-xEK3FiK6H3o-unsplash-scaled-e1796090497212-1024x1001.jpg" class="attachment-large size-large" alt="SSD Failure Recovery" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Disaster recovery<br />
<strong>Tools:</strong> Proxmox VE, Proxmox Backup Server, smartctl, ZFS, systemd mounts</p>
<h2>Overview</h2>
<p>A SATA SSD in my main Proxmox host died, taking several VMs with it. This was the first real test of the backup strategy I had built, and it worked: most systems came back from backup snapshots. It also exposed gaps I hadn&#8217;t noticed, which is the most valuable thing a failure can do.</p>
<p>This post covers the recovery, the gaps I found, the new storage I added, and one boot problem whose fix came down to a deliberate design decision.</p>
<h2>Recovery steps</h2>
<ol>
<li>Confirm the failure with SMART data and the kernel log</li>
<li>Remove the dead storage entry and its mount cleanly</li>
<li>Restore VMs from Proxmox Backup Server snapshots</li>
<li>Review every backup job for gaps</li>
<li>Add new storage and verify it before trusting it</li>
</ol>
<h2>Gaps the failure exposed</h2>
<ul>
<li><strong>A camera NVR had no backup at all</strong> and was lost, so I rebuilt it from scratch (see the Frigate post)</li>
<li><strong>An archive VM had been silently dropped</strong> from its weekly backup job, so I added it back</li>
<li><strong>A backup job still referenced a VM that no longer existed</strong>, which would have errored every night</li>
<li>Lesson: audit backup jobs against the actual VM list, not just check that jobs run</li>
</ul>
<h2>Adding storage safely</h2>
<p>I added used hard drives, but tested them first instead of trusting them:</p>
<ul>
<li>A long SMART self-test</li>
<li>A full destructive write test of about 14 hours, which finished with zero errors</li>
<li>A thin-provisioned ZFS pool built on the verified disk</li>
</ul>
<p>I also learned that on this motherboard two SATA ports are disabled when an NVMe drive occupies a certain slot. Reading the board manual first would have saved me time.</p>
<h2>The boot problem, and the decision behind the fix</h2>
<p>After a hardware change, the two NVMe drives swapped device names and the host dropped into emergency mode. The fix was to mount the data disk by <strong>UUID</strong> instead of by device name.</p>
<p>I deliberately did <strong>not</strong> use the <code>nofail</code> option. If the data disk goes missing, I want the host to refuse to boot rather than start VMs that write into an empty root filesystem. A loud failure beats silent data corruption.</p>
<figure id="attachment_460" aria-describedby="caption-attachment-460" style="width: 793px" class="wp-caption alignleft"><img decoding="async" src="images/IMG_0424-scaled-e1796090119632.jpeg" alt="" width="793" height="600" class="size-full wp-image-460" /><figcaption id="caption-attachment-460" class="wp-caption-text">[SCREENSHOT: mount unit using UUID]</figcaption></figure>
<h2>UPS testing</h2>
<p>I briefly unplugged the UPS and confirmed both servers logged the on-battery and back-on-line transitions. I also noted a limit: the internet modem wasn&#8217;t on the UPS, so an outage can&#8217;t send an alert through it.</p>
<h2>Lessons learned</h2>
<ul>
<li>Backups only help if every VM is actually in a job</li>
<li>Test new disks before trusting them with data</li>
<li>Mount by UUID, never by device name</li>
<li>Prefer failures that are loud over failures that are silent</li>
<li>Write the recovery down while it&#8217;s fresh</li>
</ul>
