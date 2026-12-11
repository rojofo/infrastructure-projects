# Phone Line Testing AI Agent

[Original post](https://rolanfonseca.com/index.php/projects/phone-line-testing-ai-agent/)

<img width="720" height="481" src="images/jay-openiano-_Ud30e6Z2SI-unsplash-1024x684.jpg" class="attachment-large size-large" alt="Phone Line Testing AI Agent" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Work project · Automation · AI agents · Reliability<br />
<strong>Tools:</strong> Python, an AI voice-agent telephony service, scheduled jobs (cron), a team chat channel with an automated alert workflow, a small Linux container</p>
<h2>Overview</h2>
<p>After hours, our main phone line forwards calls to the on-call provider. If that routing breaks, patients and staff can&#8217;t reach anyone, and nobody finds out until someone complains.</p>
<p>I built an automated check that <strong>places a real call every day</strong>, navigates the phone menu, waits for a person to answer, asks one confirmation question, and posts the result to a team channel. If no one answers, IT is alerted immediately.</p>
<figure id="attachment_578" aria-describedby="caption-attachment-578" style="width: 536px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261130_202549-2.png" alt="" width="536" height="486" class="size-full wp-image-578" /><figcaption id="caption-attachment-578" class="wp-caption-text">[SCREENSHOT: a PASSED message in the alert channel]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Catch a broken on-call route within a day, not when someone complains</li>
<li>Test the real call path, not just a status page</li>
<li>Make results visible to the whole IT team</li>
<li>Keep cost and maintenance close to zero</li>
<li>Handle no patient data at all</li>
</ul>
<h2>How it works</h2>
<ol>
<li>A scheduled job starts the script at a fixed time each day</li>
<li>The script asks the voice-agent service to place a call with a written set of instructions</li>
<li>The agent stays silent and presses the menu option that reaches the on-call line</li>
<li>It waits for a human to speak, then asks a single confirmation question</li>
<li>It thanks the person and hangs up</li>
<li>The script polls for the finished call, reads the transcript and posts <strong>PASSED</strong> or <strong>FAILED</strong> with the full transcript</li>
</ol>
<h2>Version 1.2: the update that mattered</h2>
<p>Early versions could report success when only the automated menu had answered. Version 1.2 fixed this in two places:</p>
<ul>
<li><strong>Better instructions for the agent.</strong> It must stay completely silent until a real person speaks, never narrate what it&#8217;s doing, and hang up quietly on voicemail or an automated system.</li>
<li><strong>Stricter human detection.</strong> The check now passes only if the agent actually asked its confirmation question to a real person. Before, a call duration or transcript check could be satisfied by the menu alone, which created false positives.</li>
</ul>
<h2>Reliability details</h2>
<ul>
<li><strong>Failure paths are alerts too:</strong> if the call can&#8217;t start or doesn&#8217;t finish in time, the team gets an error message instead of silence</li>
<li><strong>Idempotent and simple:</strong> system packages only, no extra frameworks</li>
<li><strong>Cost:</strong> a few dollars a month in total</li>
<li><strong>Maintenance:</strong> a documented procedure for when the phone menu changes</li>
</ul>
<h2>Problems solved</h2>
<ul>
<li>AI voice agents like to talk. The instructions had to force silence until a human spoke</li>
<li>The menu itself sounds like a person, which caused false passes</li>
<li>Making the alert readable: each message includes status, duration and transcript</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Test the real path, end to end</li>
<li>A passing check must prove the thing you care about, not a proxy for it</li>
<li>Make failures loud and successes quiet but visible</li>
<li>Write the runbook for the person who maintains it next, including what to change when the phone menu changes</li>
<li>Tight prompts and strict checks are what make AI agents trustworthy in operations</li>
</ul>
