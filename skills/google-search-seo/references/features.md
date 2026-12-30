# Required fields for rich results

Checked against Google's official pages on **December 30, 2026**. This summary covers the features most often requested that the [archived guides](structured.md) only mention in passing. Fields change, so open the linked page before a larger rollout. Required fields give eligibility. They never guarantee display.

Describe visible content with real values. A page may contain several related items, for example a product, its video and a breadcrumb trail. Follow the [rules for multiple items](https://developers.google.com/search/docs/appearance/structured-data/sd-policies#multiple-items) and the requirements for each feature. A missing fact stays missing. After editing run the [checker](local-audit.md), then the Rich Results Test on the live or rendered code.

## Choose the right product markup

| Page | Use | Source |
|---|---|---|
| Visitors can buy the product **here** | Merchant listing | [Merchant listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) |
| Editorial review, comparison or a product sold elsewhere | Product snippet | [Product snippet](https://developers.google.com/search/docs/appearance/structured-data/product-snippet) |
| Category or list of products | No single `Product` for the list. Mark up the detail pages. | Both pages |
| One product in several sizes or colors | `ProductGroup` with `hasVariant` or `isVariantOf` | [Variants](https://developers.google.com/search/docs/appearance/structured-data/product-variants) |

## Fields

| Feature | Required | Often missed |
|---|---|---|
| Merchant listing | `name`, `image`, `offers` as `Offer` with price above zero and `priceCurrency` | `AggregateOffer` is not accepted here. Strongly useful are `availability`, `description`, `brand`, `gtin` and `sku`. Use one address per currency. Prefer the initial HTML, because script-made markup makes shopping crawls less reliable. |
| Product snippet | `name` plus at least one of `offers`, `review`, `aggregateRating` | `Offer` needs `price`, and 0 is allowed. A currency code is recommended for a single offer in a product snippet. `AggregateOffer` needs `lowPrice` and `priceCurrency`, and is meant for several sellers, not variants. |
| Variants | `ProductGroup.name` | Tie variants together with `productGroupID` or `inProductGroupWithID`, name the differences in `variesBy` and give each variant a more specific name. |
| [Review and rating](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) | Rating: `ratingValue` and `ratingCount` or `reviewCount`. Review: `author` with a real name, `reviewRating.ratingValue`. Both need the named item. | **Self-serving reviews are ineligible.** A company cannot get stars for ratings about itself on its own site through `LocalBusiness` or `Organization`, including embedded review widgets. Do not combine ratings from other sites. |
| [Video](https://developers.google.com/search/docs/appearance/structured-data/video) | `name`, `thumbnailUrl`, `uploadDate` | Supply `contentUrl` if possible, otherwise `embedUrl`. Clips need `name`, `startOffset` and a `url` with the time, and a video of at least 30 seconds. |
| [Event](https://developers.google.com/search/docs/appearance/structured-data/event) | `name`, `startDate`, `location` with a detailed `address` | One address per event. Online-only events, members-only events, offers and opening hours do not qualify. When cancelled keep the date and set `eventStatus`. Omit an unknown time instead of writing 00:00. |
| [Job posting](https://developers.google.com/search/docs/appearance/structured-data/job-posting) | `title`, full `description` in HTML, `datePosted`, `hiringOrganization`, `jobLocation` with `addressCountry` | Fully remote jobs use `jobLocationType` `TELECOMMUTE`, with `applicantLocationRequirements` where the location is limited. Add `validThrough` if there is an end date. Remove or expire closed jobs, since leaving them can lead to a manual action. |
| [Recipe](https://developers.google.com/search/docs/appearance/structured-data/recipe) | `name`, `image` | `prepTime` and `cookTime` belong together. Calories need `recipeYield`. |
| [Profile page](https://developers.google.com/search/docs/appearance/structured-data/profile-page) | `mainEntity` as `Person` or `Organization` with `name` | For author, member or employee pages. A shop's home page does not qualify. |
| [Q&A page](https://developers.google.com/search/docs/appearance/structured-data/qapage) | `mainEntity` as one `Question` with `answerCount` and an answer | Only where users can submit answers. An FAQ written by the site does not qualify. |

For anything else check the [feature gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery). If a type is not listed there, valid schema.org markup brings no Google feature. Say so instead of selling it as a benefit.

## Common value errors

- **Price.** Write `49.99`, not `49,99 €`. The currency goes into `priceCurrency` as `EUR`.
- **Expired dates.** A past `priceValidUntil` can stop the display.
- **Copied values.** Price, stock and rating must match the visible page and the Merchant Center feed for the same variant. See [product accuracy](changes.md).

The [product template](../resources/jsonld-product.json) is a merchant listing with marked gaps. Fill in verified values and delete optional lines you cannot support. The checker reports remaining placeholders as errors.
