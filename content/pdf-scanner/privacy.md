# PDF Scanner App: OCR & Search Privacy Policy

**Effective date:** 2026-12-23

**Contact:** [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com)

PDF Scanner is made by KLM Labs for iPhone and iPad. From version 1.2.0 it is listed on the App Store as PDF Scanner: Signature Creator; earlier versions were listed as PDF Scanner App: OCR & Search. On your Home Screen it appears as **PDF Scanner**. It scans paper into PDFs on your iPhone or iPad, reads the text on each page, lets you sign PDFs and scans, and lets you search, organize and share your documents. This policy explains what is kept on your device, what leaves it, who receives it and why.

## The short version

- **Your scans and signatures are kept on your device, and the app never uploads them.** Scanning, text recognition and signing run on your iPhone or iPad. Pages, imported PDFs, the text read from them, document and folder names, your saved signatures and initials, and what you place on a page are stored in the app on your device, and screen recordings hide them (see below). A crash report's error message is the one exception: it could still include part of a document's name.
- **Signing in is optional.** From version 1.1.0 you can sign in with Apple or Google so KLM Labs can contact you about the app. The app works the same without an account, and signing in never uploads your scans or their text. If you sign in, we get your email address and, if you share it, your name, and they are stored with Google Firebase (see "Signing in with Apple or Google"). Your identifiers, usage data, purchase records and approximate location are linked to you (see below).
- **Usage analytics with a random identifier.** The App Store version sends usage events, such as "a scan was saved" with its page count, to PostHog, together with technical details about the app and device, and from version 1.1.0 a report when the app crashes. An approximate location (country and city) is worked out from your internet address, which PostHog does not store. No usage event ever includes a page, text, image or document name; a crash report's error message could still include part of one, such as a document's name (see "Crash reports").
- **Masked screen recordings, from version 1.1.0.** The App Store version also records the app's screens as you use them and where your touches start and end. Recordings are made only on iOS and iPadOS 26 or newer; on an older version the app makes no screen recordings. In our test recordings, text and every page, thumbnail, recognized text and signature appeared as solid blocks. Nothing was recorded while Photos, the share sheet, Save to Files or a touch-and-hold menu was open, or while an iPad turned (see below).
- **Purchases are handled by Apple.** We never see your card or bank details. RevenueCat receives your App Store purchase records so the app can unlock and restore your plan.
- **No ads and no tracking.** We do not sell data, show adverts, use an advertising identifier, or track you across other apps and websites.
- **The app collects nine types of data** from version 1.1.0, all linked to you and none used for tracking: User ID, Device ID, Product Interaction, Other Usage Data, Purchase History, Coarse Location, Crash Data, and, if you sign in, Email Address and Name.

## What is kept on your device

Your scanned pages and imported photos, PDFs you import, the filter and rotation of each page, the text read from each page, document and folder names, your saved signatures and initials, the signatures, initials, text, dates, checkmarks and stamps you place on a page, and your settings (such as the default filter, your last export choices and whether stamps carry the date) are stored in the app's own storage on your iPhone or iPad. The app does not sync them to iCloud or to any server of ours. The app sends none of it to KLM Labs, PostHog or RevenueCat (a crash report's error message is the one exception; see "Crash reports"), and we cannot see, retrieve or delete it.

Like other app data, your library is included in your device's backups (iCloud Backup or a computer backup) if you have backups turned on. Those backups are controlled by Apple and your settings, not by us.

## Camera, photos, files and text recognition

- **Camera.** The app asks for camera access the first time you scan, or take a photo of your signature. It uses Apple's document scanner, and the pages and photos are processed on your device. You can turn camera access off in Settings; importing from Photos and Files still works.
- **Photos.** When you import from Photos, or choose a photo of your signature, iOS shows its own picker and the app receives only the photos you choose. The app never asks to see your photo library. If you share a document as JPGs and save them to Photos, iOS first asks whether the app may add photos; that permission only adds images and does not let the app see your library.
- **Files.** When you import a PDF or a picture from Files, or open one in the app from another app, the app receives only that file and keeps its own copy in the app. If a PDF is locked, you type its password once to open it; the app keeps an unlocked copy in the app, does not store the password and does not send it anywhere.
- **Text recognition.** Each scanned page is read by Apple's on-device text recognition, and an imported PDF's own text is read from the file, so the text can be searched and copied. The text stays with the document on your device.

## Signing documents

Signing happens on your iPhone or iPad. When you draw a signature or initials, or make one from a photo of your signature on paper, the app turns it into an image of the ink alone and saves it in the app on your device; the photo itself is not kept. When you save or share a signed document, the app draws what you placed on its pages into a new copy of the PDF on your device. Your signatures, and the documents you sign, are not sent to KLM Labs, PostHog or RevenueCat. The signature is ink placed on the page; it is not a certificate-based digital signature, and the app uses no certificate or signing service. Delete a saved signature or initials in **Settings → Signatures**; documents you already signed keep their own copy.

## Signing in with Apple or Google

From version 1.1.0 the app offers sign-in with Apple or Google: on a page after you buy a plan, start a free trial or restore a purchase, or, while you have a plan, as a small card on the Library, at most twice in all, and any time in **Settings → Account**. Signing in is optional. Tap **Skip** at the top right to go on without signing in, or close the card; every feature, plan and free trial works the same without an account. Signing in does not upload, back up or sync your scans, their text, your signatures or your document and folder names: they are kept on your device as described above.

**What we get.** If you sign in, Apple or Google gives the app your email address and, if you share it, your name. You never type them. If you sign in with Apple and choose **Hide My Email**, we get Apple's private relay address instead of your own.

**Where it is kept.** Your email address and name are stored with Google Firebase Authentication, in a project run by KLM Labs; Google processes them for us. Firebase also keeps whether you used Apple or Google, and when you first and last signed in. There is no separate backup. Apple or Google handles the sign-in itself under its own privacy policy.

**Why.** So KLM Labs (Mayank, who makes the app) can contact you about the app: if something breaks, or to hear what you think. We may also email you tips and member offers, as the sign-up page says; to stop them, email [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com). We never sell your email address or name, and we never share them with advertisers.

**Who never gets it.** Your email address and name are never sent to PostHog or RevenueCat. RevenueCat gets only a random account ID that links your purchases to your account, and, when the app can tell, whether it came from the App Store or TestFlight. When RevenueCat passes purchase events on to PostHog (see "Purchase events" below), they carry that account ID too, so we can match those events to your account.

**Our list.** To see which app you signed in from and whether you have a plan, KLM Labs can export the list from Firebase, joined with RevenueCat's purchase records, to one file. Each export replaces the last one. It is the only other copy.

**Deleting your account.** In the app, open **Settings → Account → Delete my account** and confirm. The app may ask you to confirm with Apple or Google once more. Then it deletes your account from Firebase. If you signed in with Apple, it also revokes the app's access to your Apple Account; if that step fails, the app tells you, and you can remove the app under Sign in with Apple in your Apple Account settings. If you signed in with Google, it disconnects the app from your Google Account. It also removes the account ID from your purchase record at RevenueCat and the sign-in details stored on your device. Deleting your account does not cancel a subscription, and it does not touch your documents. Deleting the app does not delete your account. You can also email [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com) and we will delete it.

## Product analytics (PostHog)

We use product analytics to learn which features are used and where people get stuck, so we can improve the app. [PostHog, Inc.](https://posthog.com/privacy) processes the analytics for KLM Labs on servers in the United States. Analytics, and from version 1.1.0 masked screen recordings and crash reports, are sent only by the App Store version of the app (and TestFlight test builds); there is no setting for them in the app.

### What analytics collects

**Events describing what you did, never what your documents contain.** Events record actions such as opening the app, saving a scan (with the number of pages), importing a PDF (where from, roughly how many pages, whether it was locked and whether it has text) or why an import failed, opening the signing screen, saving a signature or initials (whether drawn or from a photo), placing an item on a page (whether a signature, initials, text, a date, a checkmark or a stamp), sharing or saving a document (whether as a PDF or JPG, and whether it was signed), seeing or closing the plans screen, and the result of a purchase or restore (which plan, and whether it completed, was cancelled, failed or restored; for a failure, the store's error codes). From version 1.2.0 they also record which task you picked when you first open the app (scan or sign) and how far you got (such as a page scanned, a signature placed, or tapping Save or Share). From version 1.1.0 they also record signing in, never your email address or name: that the sign-in page, the sign-in card on the Library or the Account section in Settings was shown; that you signed in, skipped, cancelled, or that it failed (with the kind of failure, such as no connection); whether you chose Apple or Google; whether Apple gave a private relay address and whether an email address came back; and that you deleted your account, or that deleting it failed (and why). They also record when the app asks for Apple's rating prompt (what led to it, and the app's version); Apple shows the prompt and handles your rating, and the app never learns whether or how you rated it. Apart from the four device and store settings described below, every property the app itself adds to an event is a count, a duration, a choice from a fixed list, a yes/no, or a store code (the plan's product and offer IDs, the currency, the iOS version, and a failed store call's error codes); the analytics software adds the identifiers and technical details described below. **No usage event ever contains a page, an image, a signature, recognized text, text you place on a page, a search, a document or folder name, or a password.** A crash report's error message is the one exception: it could still include part of a document's name (see "Crash reports, from version 1.1.0").

**Technical details** that the analytics software adds to each event: the app's name, version and build; the device maker, model and type; the iOS version; the screen size; your language, region and time zone settings; whether the device is on Wi-Fi or cellular data; whether the app came from TestFlight; the analytics software's name and version; the time of the event; and random event and session identifiers. They also include the app's bundle identifier, the operating system's name, the generic device name iOS reports (such as "iPhone" or "iPad"), and whether the app is running in a simulator or was installed from outside the App Store.

**Your device and store settings, from version 1.2.0.** The app itself also adds four settings to every event: your device's language and region (such as "es-MX"), the text size you chose in iOS Settings (a number, such as 1 for the standard size), whether the app was installed from the App Store or TestFlight, and the App Store country of your Apple Account (such as "MEX"). We use them to see how the app is used in each language and country and at each text size, and to leave test installs out of our counts. None of them is your name, your contact details or a precise location.

**A random identifier** that PostHog creates on your device. It lets PostHog count events from the same installation. It is not your name, email, phone number, Apple Account or the device's advertising identifier. The app does not give it to RevenueCat. If you sign in, purchase events can be matched to your account through the account ID described under "Signing in with Apple or Google".

**An approximate location.** Like any internet service, PostHog sees the IP address your device connects from. PostHog uses that IP address to estimate a country and city when the events arrive, and is set to discard it instead of storing it with the events. **The app does not ask for location permission and never reads your device's GPS.**

**Purchase events.** Besides the app's own purchase events above, RevenueCat can pass records of purchase events (for example a trial starting, a renewal or a cancellation, with the product, its price, RevenueCat's app user ID and Apple's transaction ID) on to PostHog, so we can see how the plans are used. They carry RevenueCat's app user ID, not the PostHog identifier; from version 1.1.0, if you sign in, they also carry your random account ID. See "Purchases and subscriptions" below.

**Crash reports, from version 1.1.0.** If the app crashes, it saves a report on your device and sends it to PostHog the next time you open the app. Crash reports: the type of crash, where in the app's code it happened, the error message, your device model, iOS or iPadOS and app versions, and the same random install id as our other events, so a report is linked to you in the same way. The app puts none of your scans, pages, photos, signatures, recognized text or searches into a crash report. We write our own error messages to name what went wrong, not what you typed or saved. A message from iOS or a library we use could still include part of it, such as a document's name. We use crash reports only to find and fix crashes, not for usage analytics.

### Masked screen recordings (from version 1.1.0)

So we can see where people get stuck, the app records its screens while you use it: screenshots of the app's own screens, taken as they change, and where each touch starts and ends. **Recordings are made only on iOS and iPadOS 26 or newer; on an older version the app makes no screen recordings** (it still sends the analytics events above). A recording can include any screen of the app. Masking is done by the app on your device, before a recording is sent: every masking option of the recording software is on, and the app adds its own solid block over each page, thumbnail and the recognized text, from version 1.1.0 over the email address Settings shows when you are signed in, and from version 1.2.0 over the signature pad, every saved signature and initials, and everything placed on a page while you sign. A recording carries the same random identifier and session identifier as your analytics events, so it is linked to you in the same way. Console output and network activity are not recorded.

We checked test recordings of version 1.1.0 made on iPhone and iPad simulators (iOS 26), past the plans screen: the documents list and its tiles, a folder, a search, reviewing and editing pages, a document's pages and its recognized text, renaming a document and opening the menu under its name, deleting, moving and merging documents, the share options with a password typed, Settings and the plans screen; on iPad also turned between portrait, landscape and upside down (no frame was recorded during a turn). What a recording shows while a pointer rests over a document or a search result on iPad has not been tested. This is what they showed:

| In a recording | What it shows |
|---|---|
| Solid blocks | All text on screen (document and folder names, titles, buttons, prices and search text); every page and page thumbnail; the recognized text and the page crops in search results |
| Not recorded | The Photos picker, the share sheet, Save to Files and a document's touch-and-hold menu: recording pauses while one is open and starts again a second after it closes. While an iPad turns, recording pauses until the screen has held still. The Rename box did not appear in the recording, nor the name typed in it, and nothing changed in the recording while the share password was typed |
| Visible | Each screen's layout and colors, small symbols (such as the gear and the + button), the app's own illustrations, which option is selected, and where each touch starts and ends |

The app also pauses recording while an iPad's window changes size (Split View, Stage Manager); our simulator tests could not resize a window, so no test recording shows this yet. Our test recordings could not show the scanner's camera, as simulators have none. We also checked a test recording of version 1.2.0 on an iPhone simulator (iOS 26): opening a PDF from Files, drawing a signature on the pad and placing it, the plans screen, signing again from a document, the Library and the saved signatures in Settings. The page with the signature placed on it, the saved signature, the document's pages, the Library's thumbnail and the saved signature in Settings were solid blocks, and no frame was recorded while the signature pad or a document's touch-and-hold menu was open. We treat any change to what a recording shows or masks as a change to this policy.

### What analytics never collects

Analytics never collects your name, email address, phone number, contacts or precise location. If you sign in, your email address and name go to Google Firebase, never to PostHog (see "Signing in with Apple or Google"). No usage event contains your scans, photos, signatures, recognized text, searches, file names or anything you type; screen recordings hide them, and a crash message from iOS or a library could still include part of one, as described above.

## Purchases and subscriptions (Apple and RevenueCat)

The app needs a subscription: a yearly subscription with a 7-day free trial for eligible new subscribers, or a weekly subscription with no trial. The first time you open the app you can try it on one document; saving, sharing or exporting it needs a subscription (see the [terms of use](/pdf-scanner/terms/)). Older purchases (Lifetime and the earlier subscriptions) keep working. Payments are made through Apple's App Store with your Apple Account. **Apple processes the payment; KLM Labs never receives or stores your card or bank details.**

[RevenueCat, Inc.](https://www.revenuecat.com/privacy) processes purchase records for KLM Labs so the app can check whether you have access, unlock it and restore it on another iPhone or iPad. RevenueCat receives your App Store purchase and subscription records (the product, Apple's transaction IDs, dates, trial and renewal status), a random app user ID that RevenueCat creates (signing in does not change it), which set of plans the app showed you, and technical details such as the app version, iOS version and App Store country. From version 1.1.0, if you sign in, it also receives your random account ID and, when the app can tell, whether it came from the App Store or TestFlight, never your email address or name. RevenueCat also receives your IP address when the app connects to it, and your device's vendor ID (IDFV) when iOS provides one. iOS gives each app developer one vendor ID per device, the same in all of that developer's apps; it is not the advertising identifier.

We use purchase records only to provide and restore your plan, to understand how the plans are used, and to handle your requests. We do not use them for advertising.

## Reminders and notifications

Right after you start the Yearly plan's free trial, if you haven't answered before, the app asks for permission to send notifications. If you allow them and your trial is set to renew, the app schedules a reminder on your device for 2 days before the trial ends, and removes it if you cancel or the trial ends. The reminder is not sent from a server, and no push token is sent to us. You can say no, or turn notifications off later in Settings; the app works the same either way.

## Sharing documents

When you share or save a document, the app makes the PDF or JPG on your device, with anything you signed or placed drawn onto its pages, and opens the system share sheet or the Files picker. If you add a password to a PDF, it is applied on your device and is not sent to us. The file leaves your device only if you choose a destination, which then handles it under its own privacy practices.

## When you email us

If you email us for support or a privacy request, we receive your email address, your name if your email includes it, your message and any attachments you choose to send, such as screenshots. Google processes this mail for us through Gmail. We use it only to answer and handle your request.

## Service providers

PostHog, RevenueCat and Google (Firebase Authentication, for sign-in, and Gmail, for email) process data for KLM Labs. We require the service providers that receive personal data from us to protect it at the same or an equivalent level as this policy describes and Apple's App Review Guidelines require. We do not sell personal data or share it for advertising.

## How long data is kept

Documents and saved signatures on your device stay until you delete them in the app or delete the app; copies in your backups, and anything you shared, are managed separately.

We keep analytics events, crash reports, screen recordings, purchase records and support emails only as long as we need them to run, support and improve the app, or as the law requires (for example, purchase records for tax and accounting), and then delete them. Deleting the app does not delete records already sent to PostHog or RevenueCat; to ask us to delete them, see "Your choices and rights" below.

If you sign in, your account (email address, name, whether you used Apple or Google, and your sign-in dates) is kept in Firebase until you delete it or ask us to. A deleted account leaves Firebase at once, and our exported file the next time we export it; a file made before you deleted your account can hold your address until then. When you ask us by email, we delete the account and replace the file. Records already sent to PostHog, including purchase events RevenueCat passed on, keep the random account ID, but once your account and that file are gone, nothing links it to your email address.

## Children

PDF Scanner is a tool for scanning and signing documents and is not directed to children. We do not knowingly collect personal information from children. If you believe a child has used the app, contact us and we will delete any records we can find.

## Your choices and rights

- **Delete a document** in the app, or delete the app to remove everything it stored. Deleting a folder moves its documents out of the folder; it does not delete them. Once you have used the app past its first document, you can delete documents even without a plan; deleting the app removes that first document too.
- **Delete a saved signature or initials** in **Settings → Signatures**.
- **Delete your account**, if you signed in: **Settings → Account → Delete my account** in the app, or email [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com) and we will delete it (see "Signing in with Apple or Google").
- **Turn off camera access, adding photos or reminders** in your device's Settings.
- **Cancel a subscription** in your Apple Account settings; see the [terms of use](/pdf-scanner/terms/). Deleting the app does not cancel it.
- **Ask us to delete analytics records (events, crash reports and recordings) or purchase records.** Email [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com). Because these records use random identifiers, tell us roughly when you used the app and, for purchases, when you bought, so we can find them. If you signed in, the email address Settings shows helps us find them too. We will tell you what we could find and delete. Apple keeps its own purchase records.
- **Ask what we hold** by emailing the same address.

Depending on where you live, you may have further rights over personal data, such as access, correction, deletion and objection. Contact us and we will respond as the law requires.

## Changes to this policy

If the app's data practices change, we will update this policy and the App Store privacy details before that version is released. The effective date at the top shows the latest change. 2026-10-22: masked screen recordings, from version 1.1.0 (see "Product analytics"). 2026-11-03: optional sign-in with Apple or Google, and crash reports, from version 1.1.0 (see "Signing in with Apple or Google" and "Product analytics"). 2026-11-07: scanning and 3 exported documents are free, the plans are Weekly and Lifetime (Yearly if Weekly can't be loaded), the sign-in page comes after a purchase or a restore, and events when an export uses one of the free exports and when the app asks for Apple's rating prompt, from version 1.1.0 (see "Product analytics" and "Purchases and subscriptions"). 2026-11-28: from version 1.2.0, every usage event also carries your device's language and region, your text size, whether the app came from the App Store or TestFlight, and your App Store country (see "Product analytics"). 2026-11-29: version 1.2.0 adds signing (see "Signing documents"), importing PDFs from Files, the signing events and the first-document task events, and masks signatures in screen recordings; the plans are Yearly (7-day free trial) and Weekly, with no Lifetime and no export allowance; the event for an allowance export is gone; the notification request comes right after a trial starts; and the app does not give RevenueCat the PostHog identifier (see "Product analytics" and "Purchases and subscriptions"). 2026-12-23: this policy now says that, if you sign in, we may email you tips and member offers (see "Signing in with Apple or Google"), and its list of data types no longer refers to the App Store page. Questions: [klm.labs.inc@gmail.com](mailto:klm.labs.inc@gmail.com).
