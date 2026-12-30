# Structured data field guide

## Decide, implement and verify · G026–G027, G094, G121, G131, G149

1. Identify the actual page entity, desired Google feature and audience. Find its specific guide below. For products, reviews, videos, events, jobs, recipes, profiles and Q&A pages use the [feature fields](features.md). Check region, language, device, program access and content requirements before writing markup. Schema.org vocabulary alone does not establish a Google feature ([G026 L52–61](sources/G026-intro-to-how-structured-data-markup.md)). When only a related case study or link exists, state the missing specification.
2. Read the guide's content rules, required properties, nested types, alternatives and examples. Map each field to a verified page fact. Separate required, conditionally required and recommended fields. Report missing facts instead of manufacturing reviews, dates, licenses, identities or prices. Examples may omit fields, use ellipses or contain comments. Never paste them blindly.
3. Choose the most specific accurate supported type. G026 says legacy data-vocabulary.org markup is no longer eligible. JSON-LD is generally recommended. Microdata and RDFa are supported. See the forum exception below. Keep data current, original, relevant to visible content and on the page it describes. Include equivalent markup on duplicate pages where appropriate. Link related objects by nesting or common identifiers. Check image accessibility and relevance.
4. Parse the actual payload. For supported features use Rich Results Test, resolve critical errors and consider relevant warnings. Compare the rendered result with visible information yourself. Automated validation cannot establish truthfulness or compliance. For site names use G129's schema validator route. G005 also identifies a DCAT example outside Rich Results Test support.
5. Roll out to a few representative pages within scope. Check URL Inspection for access, indexing rules, rendered values and blocked resources. Check available rich result reports, unparsable markup and Manual Actions. Recheck after template changes and recrawl. A structured-data manual action removes rich result eligibility without affecting ordinary web ranking ([G027 L10–17](sources/G027-general-structured-data-guidelines.md)). Check independent evidence for any accompanying ranking loss.
6. For a decline distinguish loss of detected valid items, increase in errors, loss of indexable pages and changes in actual presentation. Compare affected templates with unchanged ones over comparable periods (G001, G026). Report observed selection separately from validity.

## Feature decisions

These are triage checks. Open the linked guide before generating a full implementation.

| Feature | Critical checks and exceptions |
|---|---|
| [BreadcrumbList](sources/G001-how-to-add-breadcrumb-breadcrumblist-markup.md) | Desktop feature in this source. Represent a typical user path. At least two ordered `ListItem` entries in `itemListElement` with one-based `position`. Provide `name` unless a named Thing supplies it. `item` can be omitted on the last entry, defaulting to the containing URL. Neither host nor current page is compulsory in the trail. |
| [Article](sources/G002-learn-about-article-schema-markup.md) | No required properties in this guide. Use the appropriate subtype, headline, representative image, publication or modification dates and each displayed author separately, with identifying link where available. No markup prerequisite for Top stories. Multipart articles canonicalize individually or to a view-all page. |
| [Host carousel](sources/G003-carousel-itemlist-structured-data.md) | Mobile, same-site, supported course, movie, recipe or restaurant feature. At least two same-type items and include the full visible list. Summary uses position and unique canonical detail URLs in the permitted domain family. Validate every detail page. All-in-one uses nested typed items, names and absolute current-page URLs with real anchors. Does not control Top stories. |
| [Course list](sources/G004-use-schema-for-course-list.md) | English. At least **three** genuine courses with educational outcomes, instructors and students, plus list markup. Include name and description (60-character display limit). Include valid provider where known. The [technical guidelines in G004 L167–186](sources/G004-use-schema-for-course-list.md) require provider while the [table in G004 L204–212](sources/G004-use-schema-for-course-list.md) recommends it. Flag a missing provider and withhold an unconditional pass. |
| [Dataset](sources/G005-dataset-structured-data.md) | Prefer the canonical dataset landing page. Require descriptive name and 50–5,000 character description. For DataDownload include `distribution.contentUrl`. Distinguish `sameAs` for straightforward republication from `isBasedOn` for significant changes. Inspect provenance, license and coverage. |
| [Discussion forum](sources/G006-discussion-forum-discussionforumposting.md) | Genuine user discussions or social posts. Exclude publisher articles with comments and product reviews. Prefer Q&A markup for a question-and-answer format. For a post check author and name, publication time and text, image or video, with the documented external-post exception. Represent full visible posts and replies, nesting comments by actual thread. Microdata or RDFa can avoid duplicating long text. JSON-LD remains supported. |
| [Education Q&A](sources/G007-education-q-a-structured-data.md) | For flashcards use `Quiz.hasPart` with a Question per card, full text, `eduQuestionType` of `Flashcard` and one full accepted answer. Check accuracy. Single questions with user answers use the separate QAPage route. English, Portuguese and Vietnamese in all Search regions, Spanish in Mexico in this source. |
| [Employer rating](sources/G008-employer-rating-employeraggregaterating.md) | One specific hiring organization with visible ratings posted and hosted on the site. Check `itemReviewed` as Organization, `ratingValue` and at least one of `ratingCount` or `reviewCount`. Verify real counts and scale bounds where different from the default 1–5. |
| [Image metadata](sources/G009-google-images-seo-image-metadata.md) | Structured data needs the actual `contentUrl` plus creator, creditText, copyrightNotice or license. For a Licensable badge via markup include `license`. `acquireLicensePage` helps users obtain rights. Apply markup per use or embed IPTC once per file. Structured data wins conflicts for Google. Never infer ownership from a badge. |
| [LocalBusiness](sources/G010-local-business-localbusiness-structured-data.md) | Use the specific subtype. For multiple types use an array, as `additionalType` is unsupported. Require name and physical PostalAddress. Check opening hours, overnight or seasonal exceptions, departments and distinct URLs. If supplying coordinates use at least five decimal places. Restaurant carousel access is limited and has its own fields. |
| [Organization](sources/G011-organization-schema-markup.md) | Prefer the home page or one organization page. No universal required properties in this guide. Supply applicable identifiers, contact details, logo and accurate business-specific information. Check subtype requirements separately. |
| [SoftwareApplication](sources/G012-software-app-softwareapplication-schema.md) | Check name, `offers.price` (0 if free), and aggregate rating or review. Currency is recommended for a paid app. A lone VideoGame type is insufficient. Verify another applicable supported app type before co-typing. |
| [Speakable beta](sources/G013-speakable-beta-schema-markup.md) | English publisher, US users with Google Home set to English. Select concise key news passages, avoiding datelines and captions. Use either `cssSelector` or `xPath`. Check that the selected passages make sense aloud. |
| [FAQPage](sources/G186-faqpage-structured-data.md) | Google retired FAQ rich results in 2026. Prioritize useful visible answers. Avoid promising dropdowns or recommending removal solely because the feature ended. |

### Implementation decisions

- **Course count.** A list with two courses can meet the generic carousel count and still fail the course minimum. Apply both sets of constraints ([G003 L589–595](sources/G003-carousel-itemlist-structured-data.md), [G004 L167–178](sources/G004-use-schema-for-course-list.md)). Do not duplicate one course to reach three.
- **Course URLs.** G004's generic table says `ListItem.url`. For a summary with separate pages use those unique canonical detail URLs. For an all-in-one list follow G003's layout-specific rules and G004's worked example with nested `item.url` and a real unique page anchor per course. Verify visible targets even when an example omits body content. These anchors identify sections, not separate indexable pages.
- **Business hours.** G010 uses `open` once in prose but the property table and examples use `opens` with `closes`. Prefer the defined names. Its examples distinguish all day (00:00 to 23:59) from closed (both 00:00), and use a single interval crossing midnight. The property table states `hh:mm:ss` while examples omit seconds. Prefer the table's precision and validate.

## Worked check

For a page at `https://example.com/maps/coastal` whose visible trail is “Maps → Coastal maps”, a minimal illustrative JSON-LD payload is

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Maps", "item": "https://example.com/maps"},
    {"@type": "ListItem", "position": 2, "name": "Coastal maps"}
  ]
}
```

The last URL is implied. Check both labels and the first destination against the actual trail. If the second item is removed, only one remains, failing the [G001 L402–443](sources/G001-how-to-add-breadcrumb-breadcrumblist-markup.md) minimum. Passing a JSON parser alone would miss this failure.

## Program boundaries

- G031 says package tracking is no longer accepting new partners. For an existing integration read its response requirements directly.
- G032 describes an application-based UGC Fresh Data Program for qualifying high-volume public platforms. Check creator identity, stable public pages, moderation and reporting, profile requirements by platform, OAuth 2.0, validated JSON-LD, on-page markup and update capacity. Aim for submission within minutes and engagement updates within 72 hours of creation. An application is no guarantee of appearance.
- G164–G175 illustrate particular deployments, including video, jobs, events and recipes. Extract the intervention, measured outcome, population and timeframe when citing one. Do not copy performance gains into forecasts or infer complete feature specifications.
