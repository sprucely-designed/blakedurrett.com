# Blake Durrett thank-you page

Publish only `public/`. The page uses one HTML file with inline CSS and fonts. It needs no build tools or external services.

## Check the page locally

Open `public/index.html` to preview the message. Run `python -m unittest discover -s tests` from the repository root with Python 3. The tests check the public files, text, markup, and embedded fonts.

## Preview on Cloudflare Pages

1. Use the Cloudflare account that manages `blakedurrett.com`. Under **Workers & Pages**, create a **Pages** project and connect this GitHub repository.
2. Choose `main` for production after the page merges. Set **Framework preset** to **None**, **Build command** to `exit 0`, and **Build output directory** to `public`. Leave the root directory at its default. Leave Web Analytics off.
3. Deploy to the project’s `pages.dev` address. Check the message on a phone and desktop before you change either domain.

## Switch both hostnames

1. Save the current DNS records for `blakedurrett.com` and `www.blakedurrett.com` privately. Record any existing redirect rules for those hosts. Keep the current site available for rollback.
2. In **Pages → Custom domains**, add `blakedurrett.com` and `www.blakedurrett.com` to this project. Check each proposed DNS change before you confirm it. Keep both hostnames proxied. Leave mail records and other subdomains alone.
3. Wait for both domains to become active. Check that `https://blakedurrett.com/` serves the thank-you page over HTTPS.

## Redirect old campaign links

In the domain’s **Rules → Redirect Rules**, create one **Single Redirect**. Choose **Custom filter expression** and paste this expression.

```text
(http.host in {"blakedurrett.com" "www.blakedurrett.com"}
 and http.request.full_uri ne "https://blakedurrett.com/"
 and not starts_with(http.request.uri.path, "/.well-known/")
 and not starts_with(http.request.uri.path, "/cdn-cgi/"))
```

Set the target type to **Static** and the URL to `https://blakedurrett.com/`. Turn **Preserve query string** off. Start with **302**. Place the rule before any conflicting redirects.

The rule skips the destination, certificate validation, and Cloudflare service paths. The page embeds its fonts so the rule can redirect all old asset paths too.

## Check before switching to 301

| Request | Expected response |
| --- | --- |
| `https://blakedurrett.com/` | 200 and the thank-you page |
| `https://www.blakedurrett.com/` | 302 to `https://blakedurrett.com/` |
| `https://blakedurrett.com/pledge/` | 302 to `https://blakedurrett.com/` |
| `https://www.blakedurrett.com/contribute/?ref=old` | 302 to `https://blakedurrett.com/` without the query string |
| `https://blakedurrett.com/?page_id=1` | 302 to `https://blakedurrett.com/` without the query string |

Use this command to check the response headers and follow the redirect. Repeat for each URL above.

```powershell
curl.exe -sS -I -L --max-redirs 3 "https://www.blakedurrett.com/contribute/?ref=old"
```

Check that each redirect ends at the homepage with status 200. Confirm that neither old form appears. Change **302** to **301** only after those checks pass, then repeat them. Browsers can cache a 301.

To roll back, disable the new redirect, detach the two Pages domains, and restore the saved DNS records and prior redirect rules. Check both hostnames again.

## Fonts

The page embeds small subsets of Vollkorn and Archivo Black. The HTML includes the SIL Open Font License and copyright notices. If you change the message, check for fallback letters.

[Static HTML settings](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/) · [Custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/) · [Single Redirects](https://developers.cloudflare.com/rules/url-forwarding/single-redirects/settings/) · [Validation paths](https://developers.cloudflare.com/rules/reference/troubleshooting/)
