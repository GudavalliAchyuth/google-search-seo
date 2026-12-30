# Moderation, safety warnings and filtering

Identify the observed message, affected host, example URLs, device and time. Distinguish an owner report, browser warning, result filter and ranking change. Use [Browser operations](browser.md) and avoid interacting with suspected deceptive downloads or credential prompts. The sources support triage and publisher guidance. Escalate incident response beyond this material to the responsible site team.

## Choose the branch · G120, G131, G139–G144, G159–G160, G163

| Evidence | Next action | Verify |
|---|---|---|
| Manual Actions notice | Record policy and affected section, inspect the matching policy and representative pages, correct the underlying practice across that scope, then use the applicable reconsideration route when authorized. | Preserve notice, fix evidence and review status. An unconfirmed drop alone does not establish a manual action. |
| Security Issues notice or deceptive page warning | Inspect reported examples and authorized diagnostic evidence for compromised pages, redirects, deceptive UI, malicious downloads and embedded resources. | Check the broader template and third parties after remediation. Request a security review through Security Issues where appropriate. A successful submission is separate from clearance. |
| Safe Browsing Repeat Offender notice | [G144 L8–19](sources/G144-google-safe-browsing-repeat-offenders-policy.md) describes repeated switches between compliant and noncompliant behavior and a 30-day restriction on additional Search Console reviews. | Verify actual notification and dates. Use the error reporting path if misclassified. Never apply this window to every warning. |
| Unwanted spam in user content | Review registration, posting and link behavior. Check for indexing of untrusted submissions or internal search pages. | Confirm suspicious content is moderated, legitimate pages remain accessible and new submissions follow the intended policy. |
| Visibility differs with SafeSearch | Use the specific filtering checks below. | Separate page-level effects from broader classification and unrelated index exclusions. |

## Inspect the cause

**UGC** (G139–G140, G102). Publish clear abuse rules and provide reporting. Use patterns such as signup velocity, repeated submissions and suspicious links as signals for review. Apply moderation or manual approval where warranted. Consider crawlable `noindex` for low-trust new posts until approved, and `ugc` or `nofollow` for untrusted links. Check recurring spam patterns and suspicious new pages with owner evidence. G137's manual `site:` checks are incomplete. Do not equate every new account with abuse.

**Malware and social engineering** (G141–G143). Examine owner reports and trusted diagnostic captures. Distinguish harmful software from misleading installation, undisclosed changes or deceptive requests for sensitive actions. Check third-party ads and embeds, even if the primary page looks normal. Rotating content and different device views may hide the issue in a single capture. Check responsible parties and clear disclosure for third-party services. Review maintenance, software updates, access permissions and monitoring under G142. Have the owner remediate the entire affected surface before requesting a review. Do not declare a site safe from a clean sample.

**SafeSearch** (G053, G099, G159–G160). Use supplied comparable evidence or G160's manual Off versus Filter diagnostic where permitted for the user. Hold query and context constant, compare a known page and then the site. Respect managed settings. Never change protections or run automated Search queries simply to perform the comparison. A missing result alone is inconclusive.

1. Check for a template-wide adult rating meta tag on non-explicit pages. Inspect video sitemap `family_friendly` values. G160 reserves `no` for sexually explicit material or graphic violence. Check UGC moderation and whether substantial explicit material is mixed into unrelated sections.
2. Check if a mandatory age gate hides all content from Googlebot. G159–G160 discuss publisher configuration and a live URL test. This gives the agent no permission to bypass an age gate. For a substantial explicit section consider separation by domain or subdomain and accurate page-level labeling. Check the separate product labeling path when applicable.
3. [G160 L17–31](sources/G160-my-site-is-incorrectly-flagged-as.md) permits immediate review requests for sites that always followed the guidance. After fixes it advises waiting at least 2–3 months for reprocessing before requesting review. Include actual changes and dates. Keep the final classification pending until observed. If a separate Repeat Offender notice exists, track it on its own timeline. Never transfer its 30-day window to SafeSearch.
