# Frigate NVR Rebuild

[Original post](https://rolanfonseca.com/index.php/projects/frigate-nvr-rebuild/)

<img width="450" height="128" src="images/frigate.png" class="attachment-large size-large" alt="Frigate NVR Rebuild" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Home security / video<br />
<strong>Tools:</strong> Frigate (open-source NVR), Docker Compose, RTSP/ffmpeg, Reolink camera</p>
<h2>Overview</h2>
<p>My camera recorder was lost in an SSD failure because it had never been added to the backup plan. Instead of rebuilding the same thing the same way, I treated it as a chance to rebuild it properly: on separate disks, with detection and face recognition, and with backups from day one.</p>
<p>I chose <strong>Frigate</strong>, an open-source NVR, over alternatives like Viseron and UniFi Protect. The deciding factors were cost and avoiding vendor lock-in. I accepted its trade-offs: fewer user-permission controls and no native iOS app. In practice I use it from my phone through a home-screen shortcut and it works well.</p>
<figure id="attachment_547" aria-describedby="caption-attachment-547" style="width: 711px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261210_010256-e1796882834488.png" alt="" width="711" height="600" class="size-full wp-image-547" /><figcaption id="caption-attachment-547" class="wp-caption-text">[SCREENSHOT: Frigate live view]</figcaption></figure>
<h2>Architecture</h2>
<ul>
<li>A dedicated VM with a <strong>system disk</strong> and a separate <strong>recordings disk</strong> on bulk storage</li>
<li>The camera streams over RTSP: a low-resolution sub stream for detection, the main stream for recording</li>
<li>Event-based recording with short retention to save space</li>
<li>Face recognition enabled through Frigate&#8217;s built-in features</li>
</ul>
<h2>Steps</h2>
<ol>
<li>Build the VM and a Docker Compose stack</li>
<li>Keep camera credentials in an environment file referenced from the config</li>
<li>Test both streams with <code>ffprobe</code> <strong>before</strong> first start, so a wrong login isn&#8217;t retried in a loop</li>
<li>Configure detection and event-based recording</li>
<li>Enable face recognition and check the model cache and resource use</li>
<li>Add the VM to the weekly backup job</li>
</ol>
<figure id="attachment_548" aria-describedby="caption-attachment-548" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261210_010431-scaled-e1796882892911.png" alt="" width="1100" height="504" class="size-full wp-image-548" /><figcaption id="caption-attachment-548" class="wp-caption-text">[SCREENSHOT: Frigate metrics page]</figcaption></figure>
<h2>Problems solved</h2>
<ul>
<li><strong>HTTP-FLV stream failed</strong>, so I switched to RTSP</li>
<li><strong>401 errors</strong> traced to a camera user that didn&#8217;t exist with the right role</li>
<li><strong>A mistake worth sharing:</strong> <code>ffprobe</code> printed the full URL, including the password, in its error output. I rotated the password immediately and now mask command output before sharing it</li>
<li><strong>Camera following:</strong> Frigate&#8217;s tracking isn&#8217;t supported by this camera model, so I re-enabled the camera&#8217;s own tracking instead</li>
</ul>
<h2>Result</h2>
<p>Resource use is comfortable (about a quarter of the VM&#8217;s CPU and roughly 2.5 GiB of RAM), recordings go to the large disk, and the system is now covered by backups.</p>
<h2>Lessons learned</h2>
<ul>
<li>Test streams once before starting the container</li>
<li>Never paste raw command output without checking it for secrets</li>
<li>Keep recordings off the OS disk</li>
<li>A VM without a backup job is a future incident</li>
</ul>
