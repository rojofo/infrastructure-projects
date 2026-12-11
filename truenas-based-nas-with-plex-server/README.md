# TrueNAS-based NAS with Plex Server

[Original post](https://rolanfonseca.com/index.php/projects/truenas-based-nas-with-plex-server/)

<img width="300" height="271" src="images/cloud-backup-nas.jpg" class="attachment-large size-large" alt="TrueNAS-based NAS with Plex Server" loading="eager" fetchpriority="high" decoding="async" />

<h4>After having acquired some used equipment, I decided to put it to use in a new NAS server, as an upgrade to my previous Raspberry Pi-based NAS that was running on Raspbian Linux and Open Media Vault. This new hardware allowed me to improve in both the NAS software solution and storage space, in this case, I chose TrueNAS Scale to run in my new NAS host machine. After installing TrueNAS Scale software in the device, I chose to install 2 drives of 1TB each that would act in a RAID 1 array mirroring each other for redundancy of information, since the information I save in my NAS is critical for me. I plan on expanding both the space and the number of drives in the future, implementing a different configuration such as RAID 5 or RAID 10 depending on the situation in the future. After I installed my NAS and I set it up with an SMB share that I could access its files through Windows and other devices, I set up a Plex Server that I configured to be able to read and stream my media files in the NAS so that it could play it for the users: either me, or someone else utilizing my network. This new NAS provides a gigantic improvement over my previous one based on the Raspberry Pi, with a data transfer speed improvement of about four times.</h4>
<p><img decoding="async" class="aligncenter size-full wp-image-240" src="images/NAS-working.png" alt="" width="1917" height="985" /><br />
<img decoding="async" class="aligncenter size-full wp-image-242" src="images/NAS-scaled.jpg" alt="" width="2560" height="1621" /><br />
<img decoding="async" class="aligncenter size-full wp-image-243" src="images/NAS-working-2.png" alt="" width="1916" height="938" /><br />
<img loading="lazy" decoding="async" class="aligncenter size-full wp-image-244" src="images/NAS-working3.png" alt="" width="1919" height="946" /><br />
<img loading="lazy" decoding="async" class="aligncenter size-full wp-image-245" src="images/NasshowinginWin.png" alt="" width="986" height="231" /><br />
<img loading="lazy" decoding="async" class="aligncenter size-full wp-image-246" src="images/NAS-credentials.png" alt="" width="738" height="817" /><br />
<img loading="lazy" decoding="async" class="aligncenter size-full wp-image-247" src="images/NAS-Files-working.png" alt="" width="972" height="413" /><br />
<img loading="lazy" decoding="async" class="aligncenter size-full wp-image-248" src="images/Plexrunning.png" alt="" width="1916" height="977" /><br />
<img loading="lazy" decoding="async" class="aligncenter size-full wp-image-249" src="images/Plex-working.png" alt="" width="1917" height="987" /></p>
