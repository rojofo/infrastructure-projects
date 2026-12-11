# Jellyfin GPU Transcoding

[Original post](https://rolanfonseca.com/index.php/projects/jellyfin-gpu-transcoding/)

<img width="720" height="450" src="images/jellyfin-social-1024x640.webp" class="attachment-large size-large" alt="Jellyfin GPU Transcoding" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Media server · Performance troubleshooting<br />
<strong>Tools:</strong> Jellyfin, Docker, NVIDIA GPU passthrough (NVENC/NVDEC), network file share</p>
<h2>Overview</h2>
<p>My Jellyfin server stuttered when playing 4K HDR movies in a web browser. I didn&#8217;t want to guess, so I measured. The problem turned out to be a mismatch between the files and what the browser can play, and the fix was moving Jellyfin to a VM that has a GPU.</p>
<p>This is a good example of how I troubleshoot: observe, find the real cause, change one thing, and measure again.</p>
<figure id="attachment_482" aria-describedby="caption-attachment-482" style="width: 1162px" class="wp-caption alignleft"><img decoding="async" src="images/1791764143013_image-scaled-e1796260625187.png" alt="" width="1162" height="600" class="size-full wp-image-482" /><figcaption id="caption-attachment-482" class="wp-caption-text">[SCREENSHOT: Jellyfin dashboard showing the transcoding reason]</figcaption></figure>
<h2>Diagnosis</h2>
<ul>
<li><code>top</code> showed ffmpeg using about 390% CPU, with all four vCPUs busy and a load average near 4</li>
<li>The Jellyfin dashboard showed an active playback <strong>transcode</strong>, so the load came from the stream, not a background job</li>
<li>The browser can&#8217;t play 4K HEVC HDR video or TrueHD/DTS audio, so Jellyfin was converting both on the CPU</li>
</ul>
<h2>The fix</h2>
<ol>
<li>Confirm the GPU works inside the AI VM (<code>nvidia-smi</code>)</li>
<li>Share the media folder from the storage VM and mount it at the same paths on the GPU VM</li>
<li>Install Jellyfin on the GPU VM and enable hardware transcoding (NVENC)</li>
<li>Copy the Jellyfin data folder across so libraries and watch history carry over</li>
<li>Play a 4K title and watch CPU and GPU usage</li>
</ol>
<h2>Result</h2>
<table style="border-collapse:collapse;width:100%;margin:16px 0">
<thead>
<tr>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2"></th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">Before</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2">After</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">ffmpeg CPU</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">~390%</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">~40% of one core</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Load average</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">~4</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">~0.1</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Playback</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Stuttering</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Smooth</td>
</tr>
</tbody>
</table>
<p>The GPU encodes far faster than real time, so a single 4K stream is cheap. A caveat I noted: several simultaneous 4K transcodes could slow down, and the GPU is shared with other containers.</p>
<figure id="attachment_580" aria-describedby="caption-attachment-580" style="width: 1199px" class="wp-caption alignleft"><img decoding="async" src="images/1791764537819_image-scaled-e1796260761596-1.png" alt="" width="1199" height="500" class="size-full wp-image-580" /><figcaption id="caption-attachment-580" class="wp-caption-text">[SCREENSHOT: Jellyfin dashboard showing direct play with no conversion]</figcaption></figure>
<h2>Follow-up work</h2>
<p>After a power outage the GPU VM and the storage VM boot at the same time. If Jellyfin starts before the share is ready, a library scan could mark every movie as missing. I planned a boot-order guard so Jellyfin only starts after the media folder is readable.</p>
<h2>Lessons learned</h2>
<ul>
<li>Measure first: <code>top</code> and the dashboard told the whole story</li>
<li>GPU transcoding turns an unusable stream into a cheap one</li>
<li>Clients that direct-play these formats avoid transcoding altogether</li>
<li>Think through boot order and dependencies after outages</li>
</ul>
