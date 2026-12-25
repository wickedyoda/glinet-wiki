# Sources & methodology

This page describes where the wiki's material comes from, what was scanned, and the limits of that scan. It is written so that any statement in the wiki can be traced back to a public source.

## Source collections

### 1. Official GL.iNet documentation

Three English documentation repositories from the [gl-inet](https://github.com/gl-inet) GitHub organisation were indexed — 627 pages in total:

| Collection | Pages | Covers | Canonical site |
|---|---:|---|---|
| Router Docs 4 (`docs4.x`) | 237 | Current firmware (v4.x) interface guides, tutorials, FAQ, model user guides | [docs.gl-inet.com/router/en/4](https://docs.gl-inet.com/router/en/4/) |
| Router Docs 3 (`docs3.x`) | 289 | Legacy firmware (v3.x) documentation | [docs.gl-inet.com/router/en/3](https://docs.gl-inet.com/router/en/3/) |
| KVM docs (`docs-kvm`) | 101 | KVM-over-IP products and GLKVM | [docs.gl-inet.com/kvm](https://docs.gl-inet.com/kvm/en/) |

Each page was indexed with its title, headings, canonical URL and body text. Official docs are treated as the authoritative source for product behaviour in this wiki.

### 2. r/glinet (Reddit)

- **2,200 posts** from **2020-09-19 to 2024-07-28** (the subreddit has existed since September 2020).
- Each post record includes title, body text (selftext), score, comment count, date, flair and permalink.
- 1,913 posts have a substantive body; 130 had been removed or deleted at archive time.
- The posts carry **10,820 comments between them**; the comment bodies themselves were not part of this scan.
- Post flairs present in the dataset: "Questions/Support" (1,111), no flair (911), "Discussion" (116), "News" (61), "Question/Support - Solved" (1).
- Retrieved through the [Arctic Shift](https://arctic-shift.photon-reddit.com/) Reddit archive API, which mirrors Reddit posts and comments for public subreddits.
- The 2,200 posts are a partial slice of the subreddit's 9,306 total posts (the archive reports 83,386 comments in total), covering its first four years rather than the present day.

### 3. forum.gl-inet.com (Discourse)

- **20,910 topic titles** from **2019-10-28 to 2026-12-14**, with category, tags, created date, view count, like count, and reply count.
- Together the topics hold 159,169 posts by the forum's own counters, and 18,339,446 views.
- Only topic titles and metadata were collected; **thread bodies were not read**. A forum link in this wiki exists so a reader can open the discussion, not as evidence of what a particular thread concluded.
- Category IDs in the index: router (16,461 topics), KVM (2,051), cloud services (966), and smaller categories for announcements, IoT, feedback, and off-topic.

### 4. Documentation cross-checks

Official support pages referenced in tutorials (for example the GL.iNet app help, remote-support disclaimers, and firmware download pages) are linked as they appear in the docs index.

## What the wiki contains and how it was built

- **Topic pages** were drafted from evidence packs: for each page, the most relevant official-docs pages were extracted in full, alongside the highest-engagement r/glinet posts matching the topic and the most-viewed forum topic titles in the same category.
- **Official statements** are paraphrased or quoted from the documentation and linked inline to the docs page.
- **Community reports** are labelled as such and linked to the specific Reddit post they came from. They are presented as what users reported, not as verified facts.
- **Forum pointers** list threads whose titles match the topic so readers can follow the discussion on the forum itself.
- Pages link to the exact sources they used in a **Sources** section at the bottom.

## Known limits

- **Reddit coverage is partial and historical.** The dataset stops in July 2024, so more recent firmware versions, product launches and subreddit discussions are not represented in the community-source layer. Official documentation is current to its own publication and is the place to check present-day behaviour.
- **Reddit comment bodies were not scanned**, so comment-level answers and community verdicts are not cited.
- **Forum thread contents were not scanned**; only titles and counts.
- **Docs versions differ.** Where a documentation page itself notes that it applies to a firmware range (for example "v4.10 and earlier" versus "v4.11 and later"), the wiki page keeps that qualifier. Firmware interfaces change between releases, so confirm menu names against the docs page for the version installed on your device.
- **Scores and dates are as captured at scan time** (December 2026) and can differ from what Reddit shows later.

## Re-using this material

Wiki text is available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Quoted or paraphrased material from GL.iNet documentation, Reddit posts and forum threads belongs to its authors; follow the linked originals for the full context and attribution.

## Related pages

- [Home](https://www.reddit.com/r/glinet/wiki/index)
- [FAQ](https://www.reddit.com/r/glinet/wiki/index/pages/faq)
- [Support & community](https://www.reddit.com/r/glinet/wiki/index/pages/support)
