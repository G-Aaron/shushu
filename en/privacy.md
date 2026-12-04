# 熟塾·灵 Privacy Policy

**Effective Date: December 1, 2026 | Version 1.0**

*This is a convenience translation. If there is any conflict, the Chinese version prevails.*

> Operator: Beijing Shushu Intelligent Technology Co., Ltd. (in formation)
> Contact email: support@evokeself.com

This policy applies to the iOS / iPadOS app "熟塾·灵" (English name Shushu Soul, Bundle ID `com.shushu.cn.soul.learn`).

## 1. In a Nutshell

**Your learning data is stored only on your device by default.** Only when you sign in and use cloud AI is the content of that conversation sent to the model provider in order to generate a reply; we do not store chat content.

## 2. What Information We Process

| Category | Details | Purpose | Leaves the Device |
|---|---|---|---|
| Learning data | Skills, cards, review records, incorrect answers, statistics | Provide learning and review features | No by default; once iCloud sync is enabled, stored in your own private iCloud database |
| Conversation content | The text and images you enter in chat, and the historical excerpts needed to understand the context | Generate replies, automatically create cards | Sent to the model provider only when you sign in and use cloud AI; a copy is kept on the device |
| Account identifier | The anonymous user identifier (sub) returned by Sign in with Apple, the email address and name you agree to share in the Apple sign-in dialog, and an optional nickname | Sign-in, cross-device recognition, purchase restoration | Yes, stored on our servers |
| Subscription and credits | Transaction identifiers, subscription status, credit balance | Provide Pro benefits and billing | Yes, stored on our servers; payment is handled by Apple, and we **do not have access to** your payment card information |
| Device permissions | Notifications, microphone, camera, photo library, files | Reminders, voice input, taking photos / importing materials | Read only as needed and only after you grant permission; the original photo library is not uploaded |

**We do not collect**: precise location, contacts, calendar, health data, advertising identifiers (IDFA), or biometric information. The current version **does not integrate any advertising SDK**.

## 3. How Cloud AI Handles Your Conversations

1. When you send a message, the App sends **this input** and the necessary context to our server;
2. The server forwards them, together with the model credentials, to the model provider (currently **DeepSeek**, with servers located in mainland China), which generates the reply;
3. After the reply is returned, the server **does not write it to a database and does not store the conversation content**, recording only the necessary usage counts (for credit deduction and rate limiting);
4. The model provider processes the content it receives in accordance with its own privacy policy; we cannot control its retention period, but we do not provide it with your account identifier.

If you do not want content to leave your device, you can choose not to sign in, or use the local small model / offline tutor mode, in which case conversations are completed entirely on the device.

## 4. iCloud Sync (Optional, a Pro Benefit)

Once enabled, cards, review records and the Soul Profile are written to a **private database under your own iCloud account** (CloudKit), hosted by Apple, which we cannot read. iCloud in mainland China is operated by Guizhou Cloud Big Data (云上贵州). After sync is turned off, data remains only on the device.

## 5. Retention Periods

- Data on the device: until you delete the App or clear it manually;
- Server account data: until you delete your account; deleted or anonymized within 30 days after deletion;
- Usage counts: retained for 12 months for reconciliation and risk control.

## 6. Minors

- This product is intended for learners aged 12 and above; users under 14 should use it under the guidance of a guardian;
- The "熟塾·指导" (Shushu Guidance) app is used by parents and teachers; the student app does not include open chat or social features;
- We do not proactively collect minors' real names, schools or addresses. Guardians may contact us to delete the relevant data.

## 7. Your Rights

| Right | How to Exercise It |
|---|---|
| Access / correct | View and edit factual memories in the App under "Settings → Spirit and Power → My Information" |
| Export | Settings → Data and Privacy → Export (JSON) |
| Delete device data | Settings → Data and Privacy → Clear, or delete the App |
| Delete account | Settings → Account and Membership → Delete Account (the account is deleted on the server and the Apple authorization is revoked; learning data on the device is retained, and it is up to you whether to clear it) |
| Complaints | Email the contact address above; we will reply within 15 business days |

## 8. Security

- HTTPS/TLS is used for transmission;
- Server-side cryptographic credentials (model keys) are stored encrypted with AES-256-GCM;
- Database access requires authorization, and operations are logged;
- In the event of a data security incident, we will notify you and report to the regulatory authorities as required by law.

## 9. Policy Updates

Material changes will be announced in an in-App pop-up, and the effective date on this page will be updated. Continued use constitutes acceptance of the updated policy.

## 10. Contact Us

- Email: support@evokeself.com
