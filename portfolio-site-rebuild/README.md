# Portfolio Site Rebuild

[Original post](https://rolanfonseca.com/index.php/projects/portfolio-site-rebuild/)

<img width="720" height="405" src="images/Neon-Futuristic-Blog-Creation-Workspace-1024x576.png" class="attachment-large size-large" alt="Portfolio Site Rebuild" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Web development · AI-assisted engineering<br />
<strong>Tools:</strong> WordPress, PHP, CSS, JavaScript, headless Chrome, Forgejo, AI coding agents</p>
<h2>Overview</h2>
<p>My portfolio site ran on an older off-the-shelf theme. It looked dated, some layouts broke at certain screen sizes, and it limited what I could publish. I replaced the theme with a custom one, written with AI coding agents as the main implementers and me as the architect and reviewer.</p>
<p>The hard part wasn&#8217;t writing the theme. It was changing a <strong>live production site</strong> without losing a single piece of content. That constraint shaped every decision.</p>
<figure id="attachment_533" aria-describedby="caption-attachment-533" style="width: 1068px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261209_010034-e1796796189845.png" alt="" width="1068" height="1175" class="size-full wp-image-533" /><figcaption id="caption-attachment-533" class="wp-caption-text">[SCREENSHOT:The after of the home page, as no picture of the original was available]</figcaption></figure>
<h2>Goals</h2>
<ol>
<li>A modern, accessible design with a consistent visual system</li>
<li><strong>Keep every piece of existing content intact</strong>, with nothing re-typed by hand</li>
<li>Keep the site public to anyone with the link but out of search results</li>
<li>Make the work maintainable by an AI agent across many sessions</li>
</ol>
<h2>Discovery before writing code</h2>
<p>I reverse-engineered the existing site first. It stored five types of content (projects, experience, certifications, education and badges) in a separate plugin, and the home page was built from seven sections in a fixed order.</p>
<p>The important discovery: the ordering logic was <strong>load-bearing</strong>. It used several layers of sorting that a &#8220;cleaner&#8221; rewrite would have silently changed, altering which items appeared and in what order. My rule became: <strong>don&#8217;t clean what you don&#8217;t understand.</strong> Copy it verbatim, document why, and leave it alone.</p>
<h2>What I built</h2>
<ul>
<li>A custom theme of about 60 files, with the plugin untouched so the theme only reads content, never owns it</li>
<li>A design system defined once as variables: colors, type scale and spacing, with a deep teal base</li>
<li>Self-hosted fonts, with no third-party requests</li>
<li>A scroll-reveal animation layer with safe fallbacks</li>
<li>Privacy layers that keep the site out of search engines without a password</li>
</ul>
<h2>How the work was done</h2>
<ul>
<li><strong>Measure, never assert.</strong> A headless browser read back real computed styles and element sizes, so claims like &#8220;the heading is now 72px&#8221; were facts, not guesses</li>
<li><strong>An executable specification.</strong> A script of 30 automated checks, including a link checker, acts as the gate. A skipped check never counts as a pass</li>
<li><strong>Negative-test every check.</strong> I injected deliberate defects to confirm each check actually fails when it should</li>
<li><strong>Disjoint file ownership.</strong> When several agents worked in parallel, each owned different files, with written handoff notes for anything crossing boundaries</li>
<li><strong>Review the integration, not just the parts.</strong></li>
</ul>
<h2>What went wrong, and what it taught</h2>
<ul>
<li><strong>A regression I introduced:</strong> a blanket CSS rule fixed one heading problem and shrank the page&#8217;s main title to 16px. Measuring caught it. Lesson: scope rules narrowly and measure what you didn&#8217;t mean to touch</li>
<li><strong>Every agent reported success, yet a section shipped unstyled.</strong> One agent wrote markup and assumed another would style it. Lesson: integration is its own phase</li>
<li><strong>A verification tool contradicted itself,</strong> reporting a failure with zero failures. Lesson: check the checkers</li>
<li><strong>A test harness broke its own environment</strong> by replacing a mounted folder, leaving the site blank. Lesson: diagnose from symptoms and copy over mounts instead of replacing them</li>
</ul>
<figure id="attachment_532" aria-describedby="caption-attachment-532" style="width: 1098px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261209_005943-scaled-e1796796152733.png" alt="" width="1098" height="600" class="size-full wp-image-532" /><figcaption id="caption-attachment-532" class="wp-caption-text">[SCREENSHOT: verification output from AI Coding Agent]</figcaption></figure>
<h2>Results</h2>
<ul>
<li>Final state: 28 checks passing, 1 expected failure that depends on a server setting, 0 skipped, with no broken links or anchors</li>
<li>All content preserved, including private drafts</li>
<li>Four rounds of revisions, each reproduced on the live site before fixing</li>
<li>Responsive layouts verified at multiple widths</li>
</ul>
<h2>What I deliberately didn&#8217;t do</h2>
<p>I did not change the site&#8217;s URL structure, because a migration risked breaking links for little benefit. Documenting a limit is better than hiding it.</p>
<h2>Lessons learned</h2>
<ul>
<li>Treat a live site as production: every change reversible and measured</li>
<li>Make the specification executable</li>
<li>Write the handoff down; a single session-state file let work resume without rediscovery</li>
<li>AI agents are strong implementers, but they need constraints, checks and a human who reviews the assembled result</li>
</ul>
