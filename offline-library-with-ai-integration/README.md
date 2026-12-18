# Offline Library with AI Integration

[Original post](https://rolanfonseca.com/index.php/projects/offline-library-with-ai-integration/)

<img width="720" height="720" src="images/Neon-Self-Hosted-Knowledge-Assistant-1024x1024.png" class="attachment-large size-large" alt="Offline Library with AI Integration" loading="eager" fetchpriority="high" decoding="async" />

<p><strong>Category:</strong> Personal project · Homelab · AI<br />
<strong>Tools:</strong> Proxmox VE, Proxmox Backup Server, Debian, Docker Compose, Kiwix, Python (FastAPI), Open WebUI, systemd</p>
<h2>Overview</h2>
<p>Alexandria is an offline reference library that lives on my own server. It holds a full copy of Wikipedia (with images), Wikibooks, open textbooks, medical and emergency-preparedness references, and more, about 46 archives and roughly 180 GB in total. I also built a small search tool so my AI chat models can look things up in it, read the pages, and cite where the answer came from, with no cloud dependency for the knowledge itself.</p>
<p>I first planned a full vector-search (RAG) system. After measuring what it would cost, I dropped the embeddings and built something simpler that works well: keyword search plus a model that reads the pages.</p>
<figure id="attachment_586" aria-describedby="caption-attachment-586" style="width: 1069px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261218_003026-scaled-e1797571964732.png" alt="" width="1069" height="550" class="size-full wp-image-586" /><figcaption id="caption-attachment-586" class="wp-caption-text">[SCREENSHOT: Kiwix library page showing the available archives]</figcaption></figure>
<h2>Goals</h2>
<ul>
<li>Keep a large library of reference knowledge available offline</li>
<li>Let any tool-calling AI model search it and cite its sources</li>
<li>Keep compute low, with no heavy indexing jobs on the GPU</li>
<li>Make the whole system easy to rebuild from setup files and a runbook</li>
<li>Protect it with a proper backup</li>
</ul>
<h2>Architecture</h2>
<ul>
<li><strong>Content:</strong> Kiwix serves compressed offline archives (ZIM files) of Wikipedia and other sources</li>
<li><strong>Search tool:</strong> a small Python (FastAPI) service that searches the archives by keyword and returns clean page text</li>
<li><strong>Front end:</strong> Open WebUI, where I can switch the library on or off in any chat</li>
<li><strong>Platform:</strong> a Debian VM on Proxmox with a single disk on bulk storage; Kiwix runs under Docker Compose and the search tool runs as a systemd service</li>
<li><strong>Protection:</strong> a Proxmox Backup Server backup of the VM, with the setup files kept in my private Git server</li>
</ul>
<figure id="attachment_585" aria-describedby="caption-attachment-585" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/alexandria-library-architecture-e1797572538654.png" alt="" width="1100" height="841" class="size-full wp-image-585" /><figcaption id="caption-attachment-585" class="wp-caption-text">[SCREENSHOT: architecture diagram of the library, search tool and chat front end]</figcaption></figure>
<h2>How a question gets answered</h2>
<ol>
<li>The model searches with a few keywords.</li>
<li>The tool searches every archive at once and merges the best hits.</li>
<li>The model reads the most promising pages, in parts if they are long.</li>
<li>The model answers and cites the archive and page it used.</li>
</ol>
<h2>What I did</h2>
<ol>
<li><strong>Planned the build:</strong> compared options for serving the archives and chose Kiwix.</li>
<li><strong>Created the VM:</strong> a Debian VM with one virtual disk on bulk storage, since the content is re-downloadable and SSD space is limited.</li>
<li><strong>Installed Docker and the basics:</strong> Docker Engine, Compose, tmux and Git.</li>
<li><strong>Downloaded the archives:</strong> a resumable download script run inside tmux, so interrupted downloads continue where they stopped.</li>
<li><strong>Started Kiwix with Docker Compose:</strong> the archives are mounted read-only.</li>
<li><strong>Built the search tool:</strong> three functions, list the libraries, search, and read a page.</li>
<li><strong>Connected it to Open WebUI:</strong> added as a tool server with a per-chat toggle.</li>
<li><strong>Backed it up and documented it:</strong> a VM backup, setup files in Git, and a deployment guide with a check after every step, written so both a person and an AI agent can follow it.</li>
</ol>
<figure id="attachment_587" aria-describedby="caption-attachment-587" style="width: 1100px" class="wp-caption alignleft"><img decoding="async" src="images/Screenshot_20261218_003822-e1797572462860.png" alt="" width="1100" height="810" class="size-full wp-image-587" /><figcaption id="caption-attachment-587" class="wp-caption-text">[SCREENSHOT: Open WebUI chat using the library tool and citing a page]</figcaption></figure>
<h2>The experiment I dropped</h2>
<p>My first design used embeddings: a vector database, an embedding model on the GPU, and ingestion of my PDFs. Before committing, I measured the real cost.</p>
<ul>
<li>Embedding speed was about 10.7 chunks per second on a GPU shared with other services.</li>
<li>Just the three most text-heavy archives came to roughly 830,000 chunks, about 21 hours of GPU time.</li>
<li>All of Wikipedia would be around 30 million chunks.</li>
</ul>
<p>Keyword search with a model that reads and rephrases was good enough, so I dropped the embeddings, the vector database and the PDF ingestion. The setup is simpler, cheaper to run, and easier to maintain.</p>
<h2>Problems solved</h2>
<table style="border-collapse:collapse;width:100%;margin:16px 0">
<thead>
<tr>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Problem</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Cause</th>
<th style="border:1px solid #ccc;padding:8px;text-align:left;background:#f2f2f2;color:#1a1a1a">Fix</th>
</tr>
</thead>
<tbody>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Downloads stopped with &#8220;no space left&#8221;</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The first disk was too small for the full library</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Grew the virtual disk online, then resumed the downloads</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Partition would not grow after removing swap</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Stale partition entries left in the kernel</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Refreshed the partition table, then grew the partition and filesystem</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Search failed across the whole library</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Kiwix needs a book name when the library mixes languages</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The tool searches each archive by name and merges the results</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Textbook pages came back empty</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The pages are app shells; the real text is stored as JSON inside the archive</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The tool reads the JSON entry directly</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The model said the tools were unavailable</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The library toggle was off in that chat</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Turned it on per chat and documented it</td>
</tr>
<tr>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Docker refused to run without sudo</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">The group change had not applied yet</td>
<td style="border:1px solid #ccc;padding:8px;text-align:left">Logged out and back in</td>
</tr>
</tbody>
</table>
<h2>Lessons learned</h2>
<ul>
<li>Measure before building; the embedding test saved days of GPU time</li>
<li>Size disks from real file sizes, not estimates (my first estimate for the smaller Wikipedia build was wrong)</li>
<li>Use a single partition and a swap file, not a swap partition, so the disk can grow later</li>
<li>Resumable downloads inside tmux make multi-hour jobs low risk</li>
<li>A rebuild guide with a check after every step is worth writing right away</li>
<li>The simpler design was the better one</li>
</ul>
<p>Alexandria is finished and working. I can add my own PDF books to it later if I need to.</p>
