# SharePoint Migration

[Original post](https://rolanfonseca.com/index.php/projects/sharepoint-migration/)

<img width="524" height="512" src="images/microsoft-sharepoint.png" class="attachment-large size-large" alt="SharePoint Migration" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Work project · Microsoft 365 · Data governance<br />
<strong>Tools:</strong> SharePoint Online, OneDrive, Entra ID, PnP.PowerShell</p>
<h2>Overview</h2>
<p>In a healthcare organization, departmental files had piled up in individual employees&#8217; OneDrive accounts. That&#8217;s convenient day to day but a poor fit for governance: when someone leaves, their files go with them, and it&#8217;s hard to say who should have access to what.</p>
<p>I designed and led a migration of department data into structured SharePoint sites with clear ownership and least-privilege access. It directly supports the organization&#8217;s HIPAA access-control posture, and it makes day-to-day collaboration easier too.</p>
<figure id="attachment_448" aria-describedby="caption-attachment-448" style="width: 944px" class="wp-caption alignleft"><img decoding="async" src="images/sharepoint_hub_and_spoke_structure-scaled-e1796087739410.png" alt="" width="944" height="600" class="size-full wp-image-448" /><figcaption id="caption-attachment-448" class="wp-caption-text">[SCREENSHOT: sanitized site structure diagram]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Move shared files out of personal accounts into owned, structured sites</li>
<li>Apply the <strong>Principle of Least Privilege</strong></li>
<li>Make data ownership clear: the business owns the data, not individuals</li>
<li>Improve HIPAA access-control posture</li>
</ul>
<h2>Approach</h2>
<ul>
<li>About 10 sites organized under department <strong>hub sites</strong></li>
<li>Executive team members as data owners</li>
<li>Rolled out in phases, starting with IT as the pilot, then HR, then the remaining departments</li>
<li>A multi-month timeline, so day-to-day work wasn&#8217;t disrupted</li>
</ul>
<h2>Challenges and fixes</h2>
<ul>
<li><strong>Identity conflict:</strong> a rehired employee had duplicate directory objects and stale entries in a site&#8217;s user list, which broke permissions. I resolved it with PnP.PowerShell scripting and a directory app registration</li>
<li><strong>Scan-to-SharePoint:</strong> network printers needed reconfiguring so scanned documents landed in the right sites</li>
<li><strong>Change management:</strong> I presented the plan to leadership, tying Least Privilege and Compartmentalization to HIPAA requirements so the restructuring had clear business backing</li>
</ul>
<figure id="attachment_449" aria-describedby="caption-attachment-449" style="width: 919px" class="wp-caption alignleft"><img decoding="async" src="images/sharepoint-permissions-e1796087764456.png" alt="" width="919" height="600" class="size-full wp-image-449" /><figcaption id="caption-attachment-449" class="wp-caption-text">[SCREENSHOT: sanitized permissions overview]</figcaption></figure>
<h2>Results</h2>
<ul>
<li>Department files now live in sites with clear owners and access levels</li>
<li>Fewer files at risk when employees leave</li>
<li>A repeatable pattern for the remaining departments</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Pilot with IT before touching other departments</li>
<li>Decide data ownership before moving files</li>
<li>Identity clean-up is half the work</li>
<li>Executive buy-in comes from connecting the technical change to compliance and risk</li>
</ul>
