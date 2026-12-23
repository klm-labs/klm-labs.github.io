# Invoice Maker Privacy Policy

**Effective date:** 2026-12-23

**Contact:** klm.labs.inc@gmail.com

Invoice Maker is made by KLM Labs. It creates invoices and estimates on a device and lets the user share a PDF when they choose.

**What changes in this revision.** This revision corrects the policy to match the app as it is now. You can sign in with Apple or Google if you want to; if you do, we keep your email address and name (see "Signing in with Apple or Google"). The app sends a report when it crashes (see "Crash reports"). The plans on sale are now Weekly and Lifetime. It also says more exactly what screen recordings hide, and describes details already being sent: the store's currency code with subscription events, your store country, your device's language and text size settings, creator codes, and the purchase records RevenueCat passes to our analytics.

**Previous revision (2026-10-06).** PostHog no longer stores your IP address with analytics events: it still works out an approximate location from it when an event arrives, then discards it. Nothing else about the app, your data or your subscription changed.

**Previous revision (2026-09-23).** Invoice Maker now offers subscriptions. Purchases are made through the App Store or Google Play, and RevenueCat, Inc. processes subscription records for KLM Labs so the app can check, unlock and restore your subscription. That revision added a section describing that processing, the subscription events recorded by analytics, and how to ask for subscription records to be deleted. Invoice Creator is now called Invoice Maker. Nothing else about the app, your data or your subscription changed.

**Previous revision (2026-09-11).** Analytics collection is automatic in native builds that include a bundled analytics key. There is no analytics setting in the app. Collection includes approximate location derived from the internet connection and masked screen recordings, as described below. That revision also detailed automatic analytics metadata, IP-address storage, and the technical headers sent for app updates.

## The short version

- **Your business and client data stays on your device.** Names, addresses, contact details, invoice contents, amounts and your logo are stored locally and are never sent to us.
- **Builds configured for analytics collect usage data under a random device identifier**. Builds without an analytics key do not send PostHog data; update checks below still occur.
- That usage data includes **which screens you visit**, **an approximate location** (country, city, postal area) worked out from your internet connection, and a **masked screen recording** in which images, what you type, and your business, client and invoice details are hidden. When the app crashes, it also sends a **crash report**.
- **Purchases are paid through Apple or Google.** We never see your card or bank details. RevenueCat receives your purchase records and a random app user ID so the app can check and restore your purchase.
- **Signing in is optional.** The app works the same without an account. If you sign in with Apple or Google, we get your email address and, if you share it, your name, and they are stored with Google Firebase. You can delete the account in the app. Your usage and purchase records are kept together by random identifiers, so they are linked to you (see below).
- We do not sell data, show adverts, or track you across other apps.

## What stays on your device

The information you enter in the app — business details, client names and contact details, invoice and estimate content, dates, notes, totals, and any logo image you choose — is stored locally in the app's own database. The app is designed to work offline. We cannot view, retrieve, or delete this information, because it never reaches us.

This is unchanged, and it is the point of the app.

## Product analytics

The app includes product analytics so we can see which features are used and where people get stuck. It sends no PostHog data when built without an analytics key.

**Collection is always enabled in native builds with a bundled analytics key.** The app provides no analytics setting. Builds without a key and the web build send no PostHog data. Update checks operate independently of analytics. Updating the app does not delete previously collected records.

**Who processes it.** [PostHog, Inc.](https://posthog.com/privacy) processes analytics for KLM Labs. The app’s default PostHog endpoint is in the United States; the service endpoint can be configured for a build. PostHog’s privacy policy describes its processing practices.

### What analytics collects

**Events describing what you did, not what you wrote.** For example: the app was opened, onboarding was completed, an invoice was previewed, a save failed. Screen names are recorded as templates such as `/invoice/[id]` — never the actual invoice identifier.

**Subscription events.** When the subscribe screen is shown: where it was opened from, whether plans could be loaded, the name of the set of plans shown, whether a shown plan offers a free trial, and the currency code the store shows their prices in (for example `USD` or `MXN`; it follows your store country, never your invoices). Then: which plan card you tapped, which plan (weekly or lifetime) and which creator code, if you used one, a purchase was started for, whether it included a free trial, whether the store treated it as a test (sandbox) purchase, whether a purchase or restore completed, was cancelled or failed (with a generic reason such as a network or store error, and the error code our subscription service reports), how long the store's purchase screen was open before a cancel, and whether a restore found an active subscription. On the cancel page in Settings: whether the plan is in its trial, active or has a payment problem, whether you kept it or went on to the store, and whether the store then says it won't renew. These events never include a price, an amount, or store receipt details. RevenueCat's own purchase records, which it passes to our analytics, are described in "Subscriptions and purchases".

Event details are restricted, by design, to counts, durations, fixed categories, yes/no values, and the short codes from the store and the device named on this page (the subscription codes above, and the technical information below). **No client name, business name, address, email address, phone number, invoice or estimate number, document text, note, logo, PDF, tax rate, or money amount is ever included in an event the app sends, and no currency from your documents: the only currency code the app sends is the store's, above.** A crash report's error message is the one place where part of it could still appear; see "Crash reports".

**Technical information about the app and device:**

- App identifier, app version, build number, platform (iOS or Android), and which kind of build it is.
- Your device's language and region setting (for example `es-MX`), its text size setting, and, once the subscription service has reported it, your store country (the country of your App Store or Google Play account, for example `MEX`).
- Device category (reported as mobile), screen width and screen height.
- The analytics software's name and version, an event timestamp and a randomly generated event identifier.
- Technical indicators that the activity has no identified login and is not being used to create a person profile.
- When available, feature settings received from the analytics service: their names and values, and a list of active settings.

**A pseudonymous identifier** for your device and session, generated by PostHog. It is not your name, email address or a sign-in identity, and signing in does not change it; the app never sends your sign-in email address or name to PostHog. Events and recordings are kept together under this random identifier, so they are linked to you: a random identifier does not make those records unlinked data. If you sign in, it can also be matched to your account through the account ID described under "Signing in with Apple or Google".

**An approximate location.** PostHog works out a country, city and postal area from the internet address your device connects from, at the moment an event arrives. PostHog is set to discard your IP address once the location is worked out, instead of storing it with analytics events. **The app does not ask for location permission and never reads your device's GPS.** This is the same approximation any website can make from a connection. We use it to understand which countries and regions our users are in.

**A masked recording of the app's screens.** So we can see where people tap, what they struggle with, and where they give up, the app records the screens you visit while using it.

These recordings are masked before they leave your device:

| What is masked | Result |
|---|---|
| What you type | Text you type into a field is hidden |
| Your business, client and invoice details | The parts of the screens that show them, such as names, addresses, invoice numbers and amounts, appear as blocks, not readable words |
| All images | Your business logo appears as a placeholder |
| System pickers | The photo picker's contents are hidden |

The app's own words, such as titles, labels and buttons, can be read in a recording.

Console output is not recorded. Analytics and recordings are retained according to the retention settings of the services that process them. Contact us for information about retention or to request deletion.

Masking is a technical measure applied on the device. We treat any change to what is masked as a change to this policy.

### Crash reports

When the app crashes, it sends a crash report to PostHog, the same analytics service, so we can find and fix what broke. This covers errors in the app's own code and, from version 1.4.0, crashes in iOS's native layer that the app's code can't see. Builds without an analytics key send no crash reports.

**What a crash report holds:** the type of crash, where in the code it happened (the stack trace), the error message, your device model, iOS and app versions, and the same random install identifier as our other events. So crash reports are linked to you in the same way as the rest of the analytics. We use them only to keep the app working and fix crashes (what Apple's privacy label calls App Functionality), never for advertising or to track you.

We write our own error messages to name what went wrong, not what you typed or saved. A message from iOS or a library we use could still include part of it. Before an error in the app's own code is sent, we mask anything that looks like an email address or a long number.

### What analytics never collects

We do not collect your name, your clients' names, addresses, email addresses, phone numbers, invoice or estimate numbers, document contents, notes, logo images, PDF contents, or the currencies, tax rates or money amounts in your documents. (Signing in is the one place the app collects your name and email address, and they never go to analytics. The one currency code the app's events carry is the store's, and RevenueCat's purchase records add your purchase's amount and currency: see "Subscriptions and purchases".) We do not collect your precise location. We do not collect contacts, photos, calendar, messages, or files.

We do not sell or rent data, do not use it for advertising, do not share it with data brokers, and do not track you across other apps or websites.

## Subscriptions and purchases

Finishing setup, and using the app after it, needs an active subscription, a free trial or a Lifetime purchase. This section applies to builds configured for subscriptions, which includes the versions published on the App Store and Google Play; builds without a subscription key make no requests to RevenueCat.

**Payment is handled by Apple or Google.** You buy, pay for, manage and cancel subscriptions with your Apple Account or Google Play account. Apple and Google process the payment under their own privacy policies. KLM Labs never receives or stores your card or bank details, and the app sends no name or email address to RevenueCat.

**Who processes subscription records.** [RevenueCat, Inc.](https://www.revenuecat.com/privacy) processes subscription records for KLM Labs as a service provider. The app contacts RevenueCat when it starts, to check your subscription; when it shows the plans; and when you subscribe or restore purchases.

**What RevenueCat receives:**

- **A random app user ID** created by RevenueCat's software when the app first uses it. It is not your name, email or store account, and it is used to keep your purchase records together.
- **Your purchase records for this app** from the App Store or Google Play: the store's receipt or purchase token and the store's transaction IDs, and from them the plan bought, its price and currency, and purchase, trial, renewal, cancellation, billing-problem and expiry dates.
- **Technical information sent with each request:** app version and build, app identifier, operating-system version, device model (and, on Android, device brand), preferred languages, store country, the version of RevenueCat's software, and whether the purchase is a test purchase.
- **On iPhone and iPad, the identifier for vendor**, a random identifier that iOS gives to apps from the same developer on one device.
- **The app's random analytics identifier**, so subscription events can be matched with the app's usage analytics. It is not your name, email or store account.
- **If you use a creator's code:** the code, so the purchase can be counted for that creator.
- **If you sign in:** your account's random ID and whether the app came from the App Store or TestFlight. Never your email address or name.
- As with any internet request, **your IP address** is visible to RevenueCat's servers.

**Why.** To confirm purchases with Apple or Google and prevent fraud; to unlock the app while your purchase or trial is active; to restore your purchase after reinstalling or on a new device; and to give KLM Labs subscription reports, such as how many trials started, renewed or were cancelled, and the resulting revenue.

**What it never receives.** No invoice, estimate, client or business data, logo, PDF, or money amount from your documents is sent to RevenueCat. RevenueCat does not use this data to show you adverts or to track you across other apps.

**What RevenueCat passes to our analytics.** RevenueCat sends its record of each subscription event (for example a trial started or cancelled, a purchase, or an expiry) to our analytics service, PostHog, under the app's random analytics identifier. Each record holds the plan bought, whether it is a trial, the store, the amount RevenueCat records for the purchase and its currency code, the store's transaction IDs, the purchase and expiry dates, the reason for a cancellation or expiry, any offer or creator code, the random app user ID above, and the details the app gave RevenueCat (the analytics identifier and, if you sign in, the account's user ID). This is the only money amount that reaches our analytics, and it is about your purchase, never an amount from your documents.

**Keeping and deleting subscription records.** RevenueCat keeps subscription records under its agreement with KLM Labs and its own privacy policy. You can ask us to delete the RevenueCat record for your purchases; tell us the platform and roughly when you subscribed so we can find it. Deleting that record does not cancel a subscription, and Apple and Google keep their own purchase records. Removing the app does not cancel a subscription or delete records already held by RevenueCat.

## Signing in with Apple or Google

On iPhone and iPad the app offers sign-in with Apple or Google: after you buy, start a free trial or restore a purchase, at most twice by itself, and any time in **Settings → Account**. Signing in is optional. Close the sheet by tapping outside it or swiping it down to go on without signing in; every feature and purchase works the same without an account.

**What we get.** If you sign in, Apple or Google gives the app your email address and, if you share it, your name. You never type them. If you sign in with Apple and choose **Hide My Email**, we get Apple's private relay address instead of your own.

**Where it is kept.** Your email address and name are stored with Google Firebase Authentication, in a project run by KLM Labs; Google processes them for us. Firebase also keeps whether you used Apple or Google, the user ID they give, and when you first and last signed in. With Google, it may also keep the link to your Google profile picture; the app doesn't use it. While you are signed in, your email address and name are also kept in the Keychain on your device, so Settings can show them. Apple or Google handles the sign-in itself under its own privacy policy. One account covers every KLM Labs app you sign in to.

**Why.** So KLM Labs can contact you about the app: if something breaks, or to hear what you think. We may also email you tips and member offers; to stop them, email [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com). We never sell your email address or name, and we never share them with advertisers.

**Who never gets it.** Your email address and name are never sent to PostHog or RevenueCat. RevenueCat gets only a random account ID that links your purchases to your account, and whether the app came from the App Store or TestFlight. RevenueCat passes that account ID on to PostHog with the purchase events described above, so we can match those events to your account.

**Our list.** To see which app you signed in from and whether you have a plan, KLM Labs can export the list from Firebase, joined with RevenueCat's purchase records, to one file. Each export replaces the last one. It is the only other copy.

**Deleting your account.** In the app, open **Settings → Account → Delete my account** and confirm. With Apple, the app asks you to confirm once more. Then it deletes your account from Firebase, asks Apple or Google to end the app's access to your sign-in, removes the account ID from your purchase record at RevenueCat, and removes the sign-in details stored on your device. Deleting your account does not cancel a subscription, and your invoices, estimates and clients stay on your device. Deleting the app does not delete your account. You can also email [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com) and we will delete it.

## App updates

The app uses `expo-updates` to deliver small fixes without waiting for a store update. **This is enabled as of version 1.0.0.** Native release builds check Expo, Inc.’s servers for a newer version of the app’s code when the app launches. These requests are independent of PostHog and also occur in native release builds without an analytics key. Development and web builds do not use this native update process.

The update request sends these technical headers:

- The runtime-version fingerprint, the build's update channel, and the platform.
- A randomly generated installation identifier (`EAS-Client-ID`) that lets Expo serve updates consistently to the same install.
- The identifiers of the currently running update and the update embedded in the installed app, when available.
- The update protocol and API versions, the native update environment, the accepted response formats, and a request for errors in JSON format.
- If updates recently failed to launch, their identifiers; if a previous fatal app error was saved, its error details, limited to 1,024 characters.
- Technical headers previously supplied by the update server, when present, sent back on later checks.

When downloading update files, requests also carry the identifier of the requested update and may indicate support for downloading a patch instead of a complete file.

The installation identifier is created on your device, is not derived from your hardware and is not tied to your account. It does link technical requests to the same installation. As with any internet request, Expo's servers also see your device's IP address. What Expo does with that is governed by its own privacy policy: <https://expo.dev/privacy>.

The check never carries invoice data, client data, business or document data, logo images, PDF contents, or any money amount. Removing the app does not itself delete records already held by Expo.

## Photo-library access

The app lets you optionally choose one image as a business logo, which appears on your business profile and on generated PDFs. The image is read on the device and stored locally with the business profile; **it is never uploaded**. Choosing a logo is optional — you can decline photo-library access, or clear a chosen logo, and continue using every feature. If the image cannot be read, the app says so and saves the profile without a logo.

## Sharing PDFs

The app generates a PDF on the device and opens your operating system's share sheet. It does not send email, messages, or PDFs itself. A PDF leaves your device only if you choose a destination in that share sheet. Once shared, that destination and recipient handle the PDF under their own privacy practices.

## Children's data

Invoice Maker is a business tool and is not directed to children. We do not knowingly collect children's personal information. If you believe a child has used the app, its local data can be removed by uninstalling the app, and you can contact us to ask that any analytics data be deleted.

## Your choices and your rights

- **Delete your account**, if you signed in: **Settings → Account → Delete my account** in the app, or email klm.labs.inc@gmail.com and we will delete it.
- **Delete your local data** by uninstalling the app. This removes the app's database from that device. Device backups, if enabled by the device owner, are controlled by the operating system, not by us.
- **Cancel a subscription** in your Apple Account or Google Play settings; see the [terms](/invoice-creator/terms/) for the steps. Deleting the app does not cancel it.
- **Ask us to delete subscription records** held by RevenueCat. Email klm.labs.inc@gmail.com with the platform and roughly when you subscribed.
- **Ask us to delete analytics data.** Email klm.labs.inc@gmail.com. Because analytics records use a random identifier rather than your name or email address, please include the approximate dates you used the app and the device platform to help us investigate. We may need additional information to locate records, and will explain what we can locate and delete. Uninstalling the app does not delete records already held by PostHog, Expo or RevenueCat.
- **Ask what we hold.** Email the same address and we will tell you. If you signed in, tell us the email address you used.

Depending on where you live, you may have additional rights over personal data, including access, correction, deletion, and objecting to processing. Contact us and we will respond in accordance with applicable law.

## Changes to this policy

If the app's data practices change, this policy and the store privacy disclosures will be updated before that version is released. The effective date at the top of this page reflects the most recent change. Questions can be sent to klm.labs.inc@gmail.com.
