# Community research: code-to-video workflows

Two design choices carry across renderers: use the same timeline for preview and export, and distinguish a request for review stills from a request for the finished file. Neither choice dictates what the video depicts or how it looks.

## Which community skills made the cut?

We looked for **adoption of the specific skill**, not just stars on a parent framework. The following are the rounded **Installs** figures displayed by skills.sh on **2026-12-11**, not unique users, ratings, or a claim that the tools produce better films. Source links are pinned to the revisions reviewed.

| Skill | Adoption evidence | What shaped our design |
| --- | --- | --- |
| [remotion-best-practices](https://github.com/remotion-dev/skills/blob/95b307d6c8b2de01548b5c8f8a1e396c18c83bbd/skills/remotion-best-practices/SKILL.md) | [1.1M installs](https://skills.sh/remotion-dev/skills/remotion-best-practices) | Remotion separates composing, previewing, and delivery rendering. We kept that distinction: an approval-stills request stops at stills; an MP4 request ends with a checked file. |
| [hyperframes](https://github.com/heygen-com/hyperframes/blob/791a8414d1fcefbf1c9da54faaf1be32683ef091/skills/hyperframes/SKILL.md) | [1.9M installs](https://skills.sh/heygen-com/hyperframes/hyperframes) | Its HTML compositions use a paused, seekable timeline and snapshot review. We applied that idea across renderers: requesting frame 60 must give the same picture in preview and export. |

The skill and repository example are original. Neither community skill is vendored or required. We adopted their timing and preview ideas, not their product-specific installers, background services, or account workflows.
