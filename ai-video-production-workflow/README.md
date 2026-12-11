# AI Video Production Workflow

[Original post](https://rolanfonseca.com/index.php/projects/ai-video-production-workflow/)

<img width="720" height="405" src="images/scewc-2024-nim-agent-blueprint-press-featured-1024x576.jpg" class="attachment-large size-large" alt="AI Video Production Workflow" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · AI agents · Automation · Media<br />
<strong>Tools:</strong> Claude Code, HyperFrames (HTML to video), GSAP, SVG, Node.js, a local speech-to-text tool, YuE (local AI music), FFmpeg</p>
<h2>Overview</h2>
<p>I built a repeatable way to turn a voice recording into a finished 1080p video using <strong>code instead of a timeline editor</strong>. Each video is one generated HTML page. An AI coding agent plans the scenes, writes the code and checks the result, and I make the decisions and approve the output.</p>
<p>The point of the project is the workflow: skills, tools and checks that make an AI agent produce consistent work every time.</p>
<figure id="attachment_517" aria-describedby="caption-attachment-517" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/contact-sheet-e1796609771237.jpg" alt="" width="1100" height="448" class="size-full wp-image-517" /><figcaption id="caption-attachment-517" class="wp-caption-text">[SCREENSHOT: contact sheet of a batch of scenes]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>A consistent look across videos, driven by a design system in code</li>
<li>Scenes timed to the audio</li>
<li>No stock footage and no AI-generated images: everything is vector animation</li>
<li>Music kept separate from the voice, so it can be swapped later</li>
<li>A full re-render in minutes after any change</li>
</ul>
<h2>Architecture</h2>
<table style="border-collapse:collapse;width:100%;margin:16px 0">
<thead>
<tr>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Layer</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Tool</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Job</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Orchestrator</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Claude Code with a project <strong>skill</strong></td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Plans, writes code, runs commands, reviews, fixes</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Timing</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Local speech-to-text (CPU)</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Word-level timestamps for the audio</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Video engine</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">HyperFrames</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Renders an HTML page frame by frame</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Animation</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">GSAP</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">One paused master timeline</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Drawing</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">SVG built by Node.js scripts</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Reusable illustration kits</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Music</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">YuE (local, GPU)</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Instrumental background tracks</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Utilities</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">FFmpeg</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Loop, fade, normalize, thumbnails, contact sheets</td>
</tr>
</tbody>
</table>
<h2>The pipeline</h2>
<ol>
<li><strong>Load the skill.</strong> A saved skill holds the house style, API notes, gotchas and my preferences, so every video starts from the same rules.</li>
<li><strong>Time the audio.</strong> Transcribe locally and store word timestamps inside the project.</li>
<li><strong>Plan scenes.</strong> Cut at natural pauses and pick one visual idea per scene.</li>
<li><strong>Generate the page.</strong> Node scripts assemble the HTML from reusable parts, never edited by hand.</li>
<li><strong>Build and check in batches.</strong> Each batch is rendered to still frames, joined into one contact sheet for quick review, then fixed and rebuilt.</li>
<li><strong>Run the final gate.</strong> A full check runs the linter, a runtime pass, a text-overlap audit and a contrast audit. The rule is zero errors.</li>
<li><strong>Add the music.</strong> Generate, verify, level against the voice, and add as a separate track.</li>
<li><strong>Render and verify.</strong> Render at 1080p, then confirm codec, duration and audio levels.</li>
<li><strong>Review and iterate.</strong> I watch, give notes, and the agent applies them. Preferences are saved back into the skill.</li>
</ol>
<p><img decoding="async" src="images/Screenshot_20261206_211053-scaled-e1796609618850.png" alt="" width="1272" height="600" class="alignleft size-full wp-image-515" /><br />
<figure id="attachment_516" aria-describedby="caption-attachment-516" style="width: 1272px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261206_211139-scaled-e1796609654573.png" alt="" width="1272" height="600" class="size-full wp-image-516" /><figcaption id="caption-attachment-516" class="wp-caption-text">[SCREENSHOT: the final check passing]</figcaption></figure></p>
<h2>Problems solved</h2>
<ul>
<li><strong>Missing animations:</strong> the final check caught captions whose entrance animation targeted the wrong ids, so they would have shown without animating</li>
<li><strong>Unwanted vocals in generated music:</strong> each track is transcribed to catch accidental singing before use. When generation kept failing, I looped one verified clean track instead of generating more</li>
<li><strong>Music level:</strong> it is normalized against this video&#8217;s narration level, not a fixed number</li>
<li><strong>Slow checks on long videos:</strong> longer timeouts, plus a no-audio preview mode for fast iteration</li>
<li><strong>Non-deterministic renders:</strong> replaced randomness with seeded noise so every render matches</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Put taste and rules in a skill, and the agent stays consistent across projects</li>
<li>Review in batches with contact sheets. A whole scene set takes seconds to scan</li>
<li>Automated checks catch what the agent misses</li>
<li>Verify AI output (for example, music for vocals) before trusting it</li>
<li>Humans decide; the agent does the labor</li>
<li>Everything reproducible means any change is a text edit and a re-render</li>
</ul>
