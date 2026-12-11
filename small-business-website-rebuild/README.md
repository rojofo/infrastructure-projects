# Small Business Website Rebuild

[Original post](https://rolanfonseca.com/index.php/projects/small-business-website-rebuild/)

<img width="720" height="720" src="images/website-mockup-with-clean-modern-design-layout_994764-186718.webp" class="attachment-large size-large" alt="Small Business Website Rebuild" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Web project · AI-assisted development · Accessibility<br />
<strong>Tools:</strong> AI coding agents, automated testing, accessibility checks</p>
<h2>Overview</h2>
<p>I rebuilt a small professional-services website from scratch using AI coding agents. The goal wasn&#8217;t just a new look. The old site had a structural problem that made it hard to maintain, so the rebuild changed how the site&#8217;s content is produced as well as how it looks.</p>
<p>The core idea: write the content once, in one source, and generate everything else from it.</p>
<figure id="attachment_509" aria-describedby="caption-attachment-509" style="width: 860px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261206_204852-scaled-e1796608264889.png" alt="" width="860" height="600" class="size-full wp-image-509" /><figcaption id="caption-attachment-509" class="wp-caption-text">[SCREENSHOT: The after of the home page]</figcaption></figure>
<p>Unfortunately there were no available pictures of the website before its rebuilding process took place.</p>
<h2>Goals</h2>
<ul>
<li>A fast, clear site that explains the services in plain language</li>
<li>One source of truth for content</li>
<li>Full support for two languages</li>
<li>Accessibility that is tested, not assumed</li>
<li>Claims on the site that I can back up</li>
</ul>
<h2>What I did</h2>
<ol>
<li><strong>Diagnosed the structural problem first.</strong> Instead of restyling, I found the underlying cause of the site&#8217;s bugs and rebuilt the structure around that.</li>
<li><strong>One source, two outputs.</strong> The same content source produces both the website and the downloadable version, so they can&#8217;t drift apart.</li>
<li><strong>A claim ledger.</strong> Every factual statement on the site is listed with its evidence. If I can&#8217;t support it, it doesn&#8217;t ship.</li>
<li><strong>Bilingual support</strong> built into the structure, not bolted on, so both languages stay in sync.</li>
<li><strong>A tested accessibility suite</strong> that runs automatically and fails the build when something regresses.</li>
<li><strong>Agent supervision.</strong> I assigned each agent clear ownership of specific files and checked the output rather than trusting it.</li>
</ol>
<h2>Problems solved</h2>
<ul>
<li>Duplicate content in different places getting out of sync</li>
<li>Marketing wording that overstated what the business could actually claim</li>
<li>Layout and accessibility regressions introduced by agents</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Fix the structure before the styling</li>
<li>A single content source removes a whole class of bugs</li>
<li>Make claims auditable</li>
<li>Agents move fast and break things quietly, so tests are the only reliable reviewer</li>
<li>Accessibility belongs in the build pipeline</li>
</ul>
