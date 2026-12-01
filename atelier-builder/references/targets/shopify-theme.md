# Target: shopify-theme

## Fits
An online store on Shopify whose storefront is a theme (Liquid, JSON templates, sections and blocks). Read `references/product-types.md` ("Online store") first. The store, its plan, its payments, taxes, shipping, domain and legal pages belong to the owner and are set in the Shopify admin by the owner; the factory builds and ships **the theme**. Not covered by this target: a headless storefront, a custom app, and changes to checkout.

This file is the **`cli` route**: the theme lives in a repository and the Code session ships it. When the Shopify connector is connected and the theme does not need a repository, the `connector` route in `references/store-work.md` is the default and this file's Env vars and Deploy steps are not used; the Health check below applies to both.

**Never, on either route:** choose or pay for a plan, install a paid app, change payment, tax or shipping settings, create or delete products, customers or orders, or send anything to customers - without the owner's yes for that one action. A dev store "can't be converted to production" and "can't be transferred to a client", so a real shop is built on the owner's real store from the start, on an unpublished theme.

Facts this file relies on were read on shopify.dev on 1 Dec 2026 and are quoted where a step depends on them.

## Env vars
Required: `SHOPIFY_FLAG_STORE` (the store, for example `example.myshopify.com`), `SHOPIFY_CLI_THEME_TOKEN` (a password the owner creates in the Theme Access app - it is "scoped to grant developers with only write access to themes"; the owner sends it by the app's own email link and it is stored on the Code machine only, never in the repo, the project folder or a message)
Optional: `SHOPIFY_FLAG_NO_INPUT=1` ("Disable interactive prompts and browser authentication"), `SHOPIFY_FLAG_STORE_PASSWORD` ("The password for storefronts with password protection", used by `shopify theme dev`)
Checks: `node -v` reports 22.12 or newer; `shopify version` runs; the repo root holds the theme folders (`assets`, `blocks`, `config`, `layout`, `locales`, `sections`, `snippets`, `templates`) and `layout/theme.liquid` exists; `shopify theme check --fail-level error` exits 0

## Preview
`shopify theme push --unpublished --json` uploads the build "as a new, unpublished theme". Record its id as `preview_id` (from the command's JSON output, or from `shopify theme list --json`, which "Lists the themes in your store, along with their IDs and statuses"). `preview_url` = that theme's preview link, as the command or the admin's theme library shows it. While building, `shopify theme dev` gives a local preview on the store's own data, but a development theme is deleted on logout, so it is never the preview that is shown for approval. A dev store is always behind its password page ("You can't remove the password page"), so the person approving needs the storefront password from the owner.

## Deploy steps
1. `shopify theme check --fail-level error`. An error is a failed build.
2. Push to the **same unpublished theme** that was approved as the preview: `shopify theme push --theme <preview_id> --json`. Never pass `--allow-live` and never push to the live theme: the docs say that flag is "Required in non-interactive environments when targeting the live theme", and the factory never targets it.
3. Note the id of the theme that is live now as `previous_theme_id` (from `shopify theme list --role live --json`). That theme stays in the library; it is the way back.
4. Publish only after the deploy gate's approval: `shopify theme publish --theme <preview_id> --force` (the docs: "You're asked to confirm that you want to publish the specified theme. You can skip this confirmation using the --force flag" - the deploy gate is that confirmation). If the owner prefers, publishing is their click on **Publish** in the admin and this step is skipped.
5. `live_url` = the store's public address. Put back = `shopify theme publish --theme <previous_theme_id> --force`.

## Health check
The store's home page, one collection page, one product page and the cart respond with 200 and show the theme's own markup (through the password page where there is one); `shopify theme list --json` lists `<preview_id>` when asked for the live role (`--role live`). Add a product to the cart and reach the start of checkout; do not place an order on a live store. On a store that takes real payments, a real test order and its refund are the owner's own action (`launch.md` L12).

## Custom domain
Set by the owner in the Shopify admin (Settings, Domains) with the DNS records the admin shows. The factory prepares the list of records and the owner pastes them at the DNS host, as in `email.md`.
