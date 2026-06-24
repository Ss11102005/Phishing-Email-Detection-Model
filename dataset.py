import pandas as pd

phishing_emails = [
    "Urgent: Verify your account now at http://secure-login.fakebank.com or it will be suspended!",
    "Click here to claim your $1000 prize: http://win-now.scam.net/claim",
    "Your PayPal account has been limited. Login at http://paypal.verify-account.xyz immediately.",
    "Dear customer, confirm your identity at http://amazon-security.fakesite.com",
    "WINNER! You have been selected. Provide your details at http://lottery.free-prize.net",
    "Unusual activity detected. Reset your password: http://bankofamerica.phish.club",
    "Act now! Your account will be deleted unless you verify at http://verify.totallylegit.ru",
    "Congratulations! Claim your gift card at http://giftcard.scam-free.biz",
    "Security alert: unauthorized login from Russia. Click http://apple-id.fake-support.com",
    "Update your billing information at http://netflix-billing.scampage.info",
    "Your tax refund is pending. Submit info at http://irs-refund.fakesite.org",
    "URGENT: Your email will expire. Renew at http://email-renewal.phish.net",
    "You've won a free iPhone! Visit http://iphone-giveaway.scam.co to claim",
    "Validate your credentials at http://microsoft-security.fakelogin.com",
    "Final warning: confirm your bank details at http://hsbc-verify.scammy.net",
    "Dear user, click http://dropbox-secure.phish.io to unlock your files",
    "Your account was accessed from an unknown device. Verify: http://google-alert.fakesite.pw",
    "Limited offer: click http://amazon-deal.scam-store.com to get 90% off",
    "Password reset required immediately: http://outlook-reset.fakemail.org",
    "Your parcel is on hold. Pay the fee at http://dhl-parcel.phish-delivery.com",
]

legitimate_emails = [
    "Hi John, please find the meeting agenda attached for tomorrow's 10am sync.",
    "Your monthly bank statement for October is now available in your online portal.",
    "Thanks for your purchase! Your order #4521 has been shipped and will arrive by Friday.",
    "Reminder: your dentist appointment is scheduled for November 15th at 3pm.",
    "The quarterly report has been uploaded to the shared drive. Please review by EOD.",
    "Welcome to the team! Your onboarding documents are attached. See you Monday.",
    "Your flight booking confirmation: NYC to LAX on Dec 5, Flight AA302.",
    "Hi, just following up on last week's proposal. Let me know if you have questions.",
    "Your subscription to Netflix will renew on December 1st for $15.99.",
    "Team lunch is scheduled for Friday at noon. Please RSVP by Wednesday.",
    "Your password was successfully changed. If you did not do this, contact support.",
    "New comment on your GitHub pull request: 'Looks good, approved for merge!'",
    "Your Amazon order has been delivered. Rate your experience in the app.",
    "Heads up: the office will be closed on November 28th for Thanksgiving.",
    "Your annual performance review is scheduled for next Tuesday at 2pm.",
    "Project milestone reached! The beta version is now live for internal testing.",
    "Invoice #8821 from Vendor Corp is attached. Please process by end of month.",
    "Your Google account was signed in from Chrome on Windows. Was this you?",
    "The webinar recording from yesterday's session is now available on the portal.",
    "Hi, I wanted to share this interesting article on machine learning best practices.",
]

data = (
    [(email, 1) for email in phishing_emails] +
    [(email, 0) for email in legitimate_emails]
)

df = pd.DataFrame(data, columns=["text", "label"])
df = df.sample(frac=1, random_state=42).reset_index(drop=True)
df.to_csv("emails.csv", index=False)
print(f"Dataset saved: {len(df)} emails ({df.label.sum()} phishing, {(df.label==0).sum()} legitimate)")
