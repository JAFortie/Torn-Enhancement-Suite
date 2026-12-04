# -Fortie- Torn Enhancement Suite

T.E.S. v2.7.1 combines configurable company, faction, organised crime, racing, item information, reminders and target-alert tools for Torn.

## Installation

[Install T.E.S.](https://raw.githubusercontent.com/JAFortie/Torn-Enhancement-Suite/main/TES.user.js) using your userscript manager and review the installation prompt. This link becomes available after these files are uploaded to the main branch. Torn PDA installation and updates need separate device testing.

For existing users: export supported settings and important module records first. Update the existing T.E.S. installation rather than running two copies. The script name, namespace and storage keys remain unchanged, but preservation of manager-specific data needs verification. Do not delete the previous installation before checking your records.

## Features

- Company stock/pricing, employee roles and wages, Training Planner, staffing comparisons, income/expense history, tax records and valuation tools.
- OC scanning, required-item markers, suitability and published role weights; faction activity, member views, armory loans and War Ledger.
- Medical/prayer/blood-bag reminders, Item Intel, Event Intel, target history and alerts, and staged OD Insurance payments.
- Racing championships, filtered giveaway draws and betting odds analysis.

Enable or disable modules and set the shared accent colour in T.E.S. Settings. Planning tools do not automatically train employees or assign roles. Estimates depend on available data and are not guaranteed outcomes.

## API and local data

Some features require a Torn API key and suitable permissions. Company history needs relevant log access; mug amounts require Full Access. Settings, records and caches use local browser storage, including IndexedDB where applicable. The shared API key is excluded from the suite settings export; that export is not a full backup of every module. Data does not automatically sync across devices.

External features use Torn's API, Torn Probability role weights and user-requested ArmaSync report retrieval. Torn Intel report links can be saved/opened. Requests to external services are subject to their policies and availability.

## Release setup

Run `python3 scripts/configure-release.py OWNER/REPOSITORY` to configure the main-branch install/update URLs and generate `TES.meta.js`. Upload the complete folder contents to that repository. Do not rename the main branch without regenerating these links.

For releases, edit `src/TES.source.js`, update both version fields when authorised, run the configuration command, run `node --check TES.user.js`, and publish `TES.user.js` and `TES.meta.js` together. Archive releases with matching version tags. Automatic manager updates need increasing versions; this release uses 2.7.1. Users moving from another host should install the GitHub build once to adopt its update URLs.

## Source and validation

`src/TES.source.js` is formatted from the retained development source without compression or identifier mangling. Existing legacy short identifiers remain; formatting does not reconstruct names lost in earlier development. No claim of Greasy Fork compliance is made. This GitHub build is larger than that site's 2 MB limit.

Syntax and transformation-equivalence checks passed. Live GitHub installation, updating and Torn PDA compatibility are not yet verified.

## Licensing and credits

No new licence is assigned by this migration. Confirm original code/library licences and attribution before public publication. Making a repository public does not itself grant a blanket open-source licence.

## Support

Report the version, page, browser/userscript manager or PDA platform, reproduction steps and a screenshot. Never include API keys or other credentials in issues.

Independent community project; not an official Torn product.

## Settings icon placement

Open T.E.S. Settings → General → Settings icon. Toggle Sidebar, Chat controls, Status-icon tray and Floating button independently. The sidebar option covers both modern and Legacy desktop sidebars and PDA. Floating buttons can use any screen corner. Disable Show settings icons to hide all launchers without losing your location choices. Alt + F opens settings on a keyboard; keep a launcher enabled on PDA if you need touch access. Choices save immediately and survive reloads.
