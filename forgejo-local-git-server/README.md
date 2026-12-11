# Forgejo Local Git Server

[Original post](https://rolanfonseca.com/index.php/projects/forgejo-local-git-server/)

<img width="512" height="512" src="images/logo_OIroA86.png" class="attachment-large size-large" alt="Forgejo Local Git Server" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Developer infrastructure · Self-hosting<br />
<strong>Tools:</strong> Forgejo, Docker Compose, SQLite, Proxmox VM, git bundles, Proxmox backups</p>
<h2>Overview</h2>
<p>As I started building more with AI coding agents, I wanted all my code in one private place that I control, instead of scattering it across public hosting services. I deployed <strong>Forgejo</strong>, an open-source, self-hosted alternative to GitHub, on its own virtual machine in my homelab. It holds my personal projects, my website&#8217;s source code and the documentation my agents work from.</p>
<p>I picked it for its small footprint and its low lock-in. If the web app disappeared tomorrow, every repository is still a plain git repository on disk, so my code is never stranded.</p>
<figure id="attachment_552" aria-describedby="caption-attachment-552" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261210_012140-scaled-e1796883830198.png" alt="" width="1100" height="534" class="size-full wp-image-552" /><figcaption id="caption-attachment-552" class="wp-caption-text">[SCREENSHOT: Forgejo repository list]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>A private, fully open-source Git server on my own hardware</li>
<li>Support a very small team (me and one collaborator)</li>
<li>Cheap to run and easy to back up</li>
<li>Protected against both VM failure and host failure</li>
</ul>
<h2>Why Forgejo</h2>
<ul>
<li>Idle memory use of roughly 150 to 300 MB, so a small VM is plenty</li>
<li>Full feature set: repositories, issues, pull requests, wiki, container registry and optional CI</li>
<li>One container and one SQLite file, with no separate database server to maintain</li>
<li>Maintained by a non-profit project and used in production by large public instances</li>
</ul>
<p>I considered GitLab, but it is much heavier than a two-person team needs.</p>
<h2>Architecture (high level)</h2>
<ul>
<li>A dedicated Debian VM running Docker</li>
<li>Forgejo in a single container, with all state (repositories, database, configuration) in one mounted folder</li>
<li>HTTPS served directly by Forgejo with a self-signed certificate</li>
<li>SQLite as the database, since two to four users will never stress it</li>
</ul>
<figure id="attachment_553" aria-describedby="caption-attachment-553" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/forgejo-layers-e1796884044586.png" alt="" width="1100" height="550" class="size-full wp-image-553" /><figcaption id="caption-attachment-553" class="wp-caption-text">[SCREENSHOT: simple diagram of VM, container and backup layers]</figcaption></figure>
<h2>Decisions worth explaining</h2>
<ul>
<li><strong>Dropping the reverse proxy.</strong> I started with Caddy in front, then removed it. For a LAN-only instance reached by IP address, it added a container and a workaround for no benefit. Forgejo&#8217;s built-in HTTPS was simpler and had fewer failure modes. If the instance ever gets a real domain, I would switch back to a proxy with a real certificate.</li>
<li><strong>Authentication is mandatory.</strong> Self-registration is off, every page requires a login, and new repositories are private by default. Even on a trusted network, nothing is visible without signing in.</li>
<li><strong>Access tokens for Git over HTTPS.</strong> Passwords can&#8217;t authenticate Git operations, so each client uses a scoped token instead.</li>
<li><strong>Pinned major version.</strong> I stay on one major version and read the upgrade notes before moving to the next, because major jumps can need manual steps.</li>
</ul>
<h2>Three layers of backup</h2>
<ol>
<li><strong>Whole-VM backup</strong> from Proxmox every day, which restores the entire machine</li>
<li><strong>Full-data backup</strong> inside the VM, taken with the container stopped so the database is consistent</li>
<li><strong>Off-VM repository bundles</strong> copied to a second machine every night. Each bundle restores with plain git, even without Forgejo</li>
</ol>
<p>I also wrote down a restore procedure and plan to test it regularly, because a backup you have never restored is not a backup.</p>
<h2>Problems solved</h2>
<ul>
<li>Container wouldn&#8217;t start because the mounted folder had the wrong owner, fixed by matching the container&#8217;s user ID</li>
<li>The certificate and key were created as root, so the container couldn&#8217;t read them, fixed with correct ownership</li>
<li>A leftover container held the web port after removing the proxy, fixed by removing orphan containers</li>
<li>Wrong URLs after a change, fixed by correcting one setting in the configuration file</li>
</ul>
<h2>Documented for the future</h2>
<ul>
<li>A PostgreSQL migration path if the team ever grows</li>
<li>An optional CI runner on a separate VM, so build jobs never compete with the Git server</li>
</ul>
<h2>Lessons learned</h2>
<ul>
<li>Choose software whose data stays in plain, portable formats</li>
<li>Remove components that add failure modes without adding value</li>
<li>Use layered backups; never rely on a single copy</li>
<li>Document the maintenance routine and the common failures as you go</li>
</ul>
